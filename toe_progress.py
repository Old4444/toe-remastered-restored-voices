"""Honest, line-based progress for console and redirected logs.

Bars count actual completed/processed items, not estimated time or bytes.
Unknown-duration operations display elapsed time/heartbeat, never percentages.
Nested activities share a stack so only the current operation emits heartbeats.
"""
from contextlib import contextmanager
import threading
import time
from concurrent.futures import as_completed

_lock=threading.RLock()
_active=[]
_paused=0

@contextmanager
def paused():
    global _paused
    with _lock:_paused+=1
    try:yield
    finally:
        with _lock:_paused-=1


def _say(line):
    with _lock:print(line,flush=True)

def _clock(seconds):
    n=max(0,int(seconds));m,s=divmod(n,60);h,m=divmod(m,60)
    return ('%02d:%02d:%02d'%(h,m,s)) if h else '%02d:%02d'%(m,s)

def _bar(done,total,width=24):
    if total==0:return '[no work]'
    filled=min(width,done*width//total)
    return '['+'#'*filled+'-'*(width-filled)+']'

class Activity:
    def __init__(self,label,total=None,unit='items',heartbeat=8.0):
        if total is not None and total<0:raise ValueError('negative progress total')
        self.label=label;self.total=total;self.unit=unit;self.done=0
        self.heartbeat=heartbeat;self._end=threading.Event()
        self.start=0;self.last=0;self.last_done=0;self.thread=None

    def _line(self,extra=''):
        elapsed=_clock(time.monotonic()-self.start)
        if self.total is None:
            return '%s | elapsed %s%s'%(self.label,elapsed,(' | '+extra) if extra else '')
        return '%s %s %d/%d %s processed | elapsed %s%s'%(
            self.label,_bar(self.done,self.total),self.done,self.total,self.unit,elapsed,
            (' | '+extra) if extra else '')

    def _report(self,extra=''):
        _say(self._line(extra));self.last=time.monotonic();self.last_done=self.done

    def _pulse(self):
        while not self._end.wait(self.heartbeat):
            with _lock:
                if not _paused and _active and _active[-1] is self and time.monotonic()-self.last>=self.heartbeat:
                    self._report('still working')

    def __enter__(self):
        self.start=time.monotonic()
        with _lock:
            _active.append(self);self._report('starting')
        self.thread=threading.Thread(target=self._pulse,name='ToeProgressHeartbeat',daemon=True)
        self.thread.start()
        return self

    def advance(self,n=1):
        with _lock:
            if n<0 or self.total is None or self.done+n>self.total:raise ValueError('invalid progress advance')
            self.done+=n
            now=time.monotonic()
            if self.done==self.total or now-self.last>=5 or (now-self.last>=1 and self.done-self.last_done>=max(1,self.total//20)):
                self._report()

    def __exit__(self,kind,value,tb):
        self._end.set()
        if self.thread:self.thread.join()
        with _lock:
            if self in _active:_active.remove(self)
            if kind:self._report('stopped before completion')
            elif self.total is None:self._report('operation returned; see result')
            elif self.done==self.total:self._report('all items processed; see verification')
            else:self._report('stopped after partial work')
        return False

def track(items,label,unit='items'):
    """Count items only after the caller finishes processing each item."""
    if not hasattr(items,'__len__'):items=list(items)
    with Activity(label,len(items),unit) as p:
        for item in items:
            yield item
            p.advance()

def completed(futures,label,unit='jobs'):
    """Report parallel tasks as they actually finish, rather than submit order."""
    with Activity(label,len(futures),unit) as p:
        for future in as_completed(futures):
            result=future.result()
            p.advance()
            yield result

def banner(title,detail='',elapsed=None):
    _say('\n'+'='*70)
    _say(title)
    if elapsed is not None:_say('Elapsed: '+_clock(elapsed))
    if detail:_say(detail)
    _say('='*70+'\n')

class Plan:
    """Overall phase count, explicitly *not* an estimate of elapsed runtime."""
    def __init__(self,labels):
        self.labels=tuple(labels);self.attempted=0;self.ok=0;self.start=time.monotonic();self.finished=False
        _say('Installation plan: '+str(len(labels))+' phases (counts, not time estimates).')
    def run(self,label,fn,is_ok=lambda r:r==0):
        number=self.attempted+1
        if number>len(self.labels) or self.labels[number-1]!=label:raise ValueError('phase order mismatch')
        _say('\nPhase %d/%d: %s'%(number,len(self.labels),label))
        try:
            with Activity(label):
                result=fn()
        except BaseException:
            self.attempted+=1
            self._summary(label,False)
            raise
        successful=bool(is_ok(result))
        self.attempted+=1;self.ok+=int(successful)
        self._summary(label,successful)
        return result
    def _summary(self,label,success):
        _say('Overall phase count %s %d/%d attempted | %d successful | %s: %s'%(
             _bar(self.attempted,len(self.labels)),self.attempted,len(self.labels),self.ok,label,'OK' if success else 'FAILED/CANCELLED'))

    def finish(self):
        if self.finished:return
        self.finished=True
        elapsed=time.monotonic()-self.start
        if self.attempted==len(self.labels) and self.ok==len(self.labels):
            banner('INSTALLATION COMPLETE - ALL SELECTED PHASES SUCCEEDED',
                   'You can close this window or launch the game.',elapsed)
        elif self.attempted==len(self.labels) and self.ok:
            banner('INSTALLATION FINISHED WITH ERRORS - PARTIAL RESULT',
                   'Some selected phases failed. Read the summary; do not assume the full patch was installed.',elapsed)
        else:
            banner('INSTALLATION NOT COMPLETED - STOPPED OR CANCELLED',
                   'Read the phase report above. Remaining phases were not run; use Restore or Steam verification if needed.',elapsed)

    def __enter__(self):return self
    def __exit__(self,kind,value,tb):
        self.finish()
        return False
