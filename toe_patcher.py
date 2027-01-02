# -*- coding: utf-8 -*-
"""toe_patcher.py - single entry point of the Tales of Eternia Remastered "Restored English Voices" patcher.
Run it with Python (python toe_patcher.py) or as the compiled ToePatcher.exe. It only uses YOUR files:
your Steam game and your own PSP disc image. Nothing is uploaded; nothing is distributed.
Command line (optional):  toe_patcher.py install [--no-mute] [--keep-rem-summon] [--mute-destiny-summon] [--keep-voices cless,arche,sekundes,valkyrie] [--opening] [--no-movies] [--disc FILE] [--ffmpeg FILE] [--game FOLDER] | restore | status | prepare "game.iso" | install-voices | logo-install | logo-restore | clean
"""
import os, sys, shutil, subprocess, hashlib, time
import toe_progress as PROG
from concurrent.futures import ThreadPoolExecutor
from toe_paths import RES, WORK
sys.path.insert(0, RES)

VGAUDIO_SHA = '0f3bda1bf2dc2421756a16c05769430e4881876deb4eab40ca47b31009173e2b'
import toe_voices090 as V090
TEMP_DIRS = ('output_movies', 'work_opening', 'psp_streams', 'wav_battle', 'wav_events', 'wav_h', 'wav_s00', 'hca_battle', 'hca_events', 'hca_h', 'hca_s00', 'output_patch', 'output_logo')

def call(fn, *args):
    """Runs a module's main() with the given command-line arguments."""
    old = sys.argv; sys.argv = ['toe'] + list(args)
    try: r = fn()
    except SystemExit as e: r = e.code
    finally: sys.argv = old
    return 0 if r in (None, 0, False) else (r if isinstance(r, int) else 1)

DISC = None
FFMPEG = None

def pick_disc():
    import toe_dialog
    try:return toe_dialog.disc()
    except OSError as e:
        print('Could not open the Windows PSP disc picker: '+str(e));return None

def get_disc(d=None):
    global DISC
    if d:DISC=d.strip().strip('"')
    if not DISC:DISC=pick_disc()
    return DISC

def vgaudio():
    p = os.environ.get('TOE_VGAUDIO') or os.path.join(RES, 'tools', 'VGAudioCli.exe')
    if not os.path.isfile(p): print('ERROR: tools\\VGAudioCli.exe not found.'); return None
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    print('VGAudioCli SHA-256: ' + h)
    if h != VGAUDIO_SHA and not os.environ.get('TOE_VGAUDIO'): print('WARNING: hash differs from the official v2.2.1 release.')
    return p

def encode_all():
    v = vgaudio()
    if not v: return False
    bad = V090.encode(v)
    if bad: print('ERROR: %d files failed to encode (VGAudioCli needs .NET Framework 4.5.1+ on Windows).' % bad); return False
    return True

def counts():
    return V090.counts()

STAMP = os.path.join(WORK, 'preparation_recipes.sha')
RECIPES = ('RECEITA_EVENTOS.csv', 'RECEITA_H.csv', 'RECEITA_BATALHA_090.csv', 'recipe_s00.csv')

def recipes_stamp():
    """SHA-256 of the recipe tables. A preparation made with other recipes (or by an older version) must not be reused."""
    h = hashlib.sha256(b'toe-1.1')
    for f in RECIPES: h.update(open(os.path.join(RES, f), 'rb').read())
    return h.hexdigest()

def stamp_ok():
    try: return open(STAMP).read().strip() == recipes_stamp()
    except OSError: return False

def prepared():
    return all(c == n for _, c, n in counts()) and stamp_ok()

def prepare(disc=None):
    import toe_psp, toe_audio
    if prepared():
        with PROG.paused():
            a = input('A previous preparation was found. Reuse it? [Y/n] ').strip().lower()
        if a in ('', 'y', 'yes'):
            print('Reusing verified preparation: decoding and encoding already complete.',flush=True);return True
    elif all(c == n for _, c, n in counts()):
        print('A previous preparation was found, but it was made with different recipes (an older version of this patcher). It will be redone.')
    with PROG.paused():disc=get_disc(disc)
    if not disc:print('Cancelled: no PSP disc image selected.');return False
    if not os.path.isfile(disc):print('ERROR: file not found: '+disc);return False
    print('\nSTEP 1/3 - extracting the voices from your disc image')
    with PROG.Activity('Extract original PSP streams'):
        if call(toe_psp.main, disc, os.path.join(WORK, 'psp_streams')): print('Stopped.'); return False
    print('\nSTEP 2/3 - decoding and applying the recipes')
    with PROG.Activity('Decode and apply voice recipes'):av=V090.prepare_wavs()
    if av: print('  note: %d decoded files differ from the reference fingerprints (different disc dump?). Continuing.' % av)
    print('\nSTEP 3/3 - encoding')
    with PROG.Activity('Encode audio banks'):
        if not encode_all():return False
    for h, c, n in counts(): print('  %-11s %4d files (expected %d)%s' % (h, c, n, '' if c == n else '  <-- MISMATCH'))
    if all(c == n for _, c, n in counts()): open(STAMP, 'w').write(recipes_stamp())
    return prepared()


def build_only(iso, orig_dir, out):
    """Test helper: prepare + build the banks into OUT without touching the game."""
    import toe_build
    if not prepare(iso): return 1
    return call(toe_build.main, orig_dir, out)

def install(*extra):
    import toe_install
    o, rest = parse_opts(list(extra)); game,rest=resolve_game(rest)
    V090.MUTE_REM = o['mute_rem']; V090.MUTE_DESTINY = o['mute_destiny']; V090.UNMUTE = set(o['keep']); toe_install.MUTE = o['mute']
    if not game:PROG.banner('INSTALLATION CANCELLED','No game folder selected. Nothing installed.');return 1
    with PROG.Plan(['Prepare PSP audio','Build and install voice banks']) as plan:
        if not plan.run('Prepare PSP audio',prepare,bool):return 1
        return plan.run('Build and install voice banks',lambda:call(toe_install.main,'install',*rest))

def simple(modname, *args):
    mod = __import__(modname)
    return call(mod.main, *args)

def stub_audio_libs():
    """UnityPy imports an audio library (fmod) and an ASTC texture encoder only for formats this tool never uses (the logo is RGBA32).
    In the packed .exe its DLL may be missing, so if it cannot be imported we replace it with an inert stub."""
    import types
    class Stub(types.ModuleType):
        def __getattr__(self, n):
            if n.startswith('__'): raise AttributeError(n)
            def f(*a, **k): raise RuntimeError('audio support is not available in this build')
            return f
    for n in ('fmod_toolkit', 'pyfmodex', 'astc_encoder'):
        try: __import__(n)
        except Exception:
            for k in [k for k in sys.modules if k == n or k.startswith(n + '.')]: del sys.modules[k]
            sys.modules[n] = Stub(n)

def logo(cmd, *extra):
    stub_audio_libs()
    try: import toe_logo
    except ImportError as e:
        print('The logo option is not available in this build (%s).\nUse the Python version: pip install numpy UnityPy pillow' % e); return 1
    return call(toe_logo.main, cmd, *extra)

def clean():
    print('This deletes ONLY the temporary folders created by this tool next to it (extracted PSP audio, WAV/HCA files, build output):')
    found = [d for d in TEMP_DIRS if os.path.isdir(os.path.join(WORK, d))]
    for d in found: print('  ' + os.path.join(WORK, d))
    if not found: print('  (nothing to delete)'); return 0
    print('Your game files, the backups (*.PRE_PATCH_TEST, backup_logo) and your disc image are NOT touched.')
    if input('Delete them? [y/N] ').strip().lower() not in ('y', 'yes'): return 0
    for d in found: shutil.rmtree(os.path.join(WORK, d), ignore_errors=True)
    try: os.remove(STAMP)
    except OSError: pass
    print('Done.'); return 0

def logo_safe(cmd, *extra):
    try: return logo(cmd, *extra)
    except Exception as e: print('Logo step failed: %s' % e); return 1

def parse_opts(args):
    o = {'mute': True, 'mute_rem': True, 'mute_destiny': False, 'keep': [], 'opening': False, 'movies': True, 'disc': None, 'ffmpeg': None}; rest = []; it = iter(args)
    for x in it:
        if x == '--no-mute': o['mute'] = False
        elif x == '--keep-rem-summon': o['mute_rem'] = False
        elif x == '--mute-destiny-summon': o['mute_destiny'] = True
        elif x == '--keep-voices': o['keep'] = [g for g in next(it).lower().split(',') if g in V090.GRUPOS]
        elif x == '--opening': o['opening'] = True
        elif x == '--no-movies': o['movies'] = False
        elif x == '--disc': o['disc'] = next(it)
        elif x == '--ffmpeg': o['ffmpeg'] = next(it)
        else: rest.append(x)
    return o, rest

def resolve_game(rest):
    import toe_install
    if '--game' in rest:
        game=rest[rest.index('--game')+1].strip().strip('"')
        return game,rest
    g=(None if '--choose-game' in rest else toe_install.achar_jogo()) or toe_install.pick_game()
    if not g:
        print('Cancelled: game folder not selected.');return None,rest
    return g,[x for x in rest if x!='--choose-game']+['--game',g]

def install_all(*args):
    import toe_install, toe_extras
    o, rest = parse_opts(list(args)); game, rest = resolve_game(rest)
    if not game:PROG.banner('INSTALLATION CANCELLED','No game folder selected. Nothing installed.');return 1
    v = vgaudio()
    if not v:PROG.banner('INSTALLATION NOT COMPLETED','VGAudio tool unavailable. Nothing installed.');return 1
    if o['disc']: get_disc(o['disc'])
    ff = None
    if o['movies'] or o['opening']:
        ff = o['ffmpeg'] or toe_extras.find_ffmpeg()
        if not ff:
            print('\nffmpeg was not provided. Run again or choose INSTALL without videos.');PROG.banner('INSTALLATION CANCELLED','FFmpeg not selected. Nothing installed.');return 1
        if not get_disc():PROG.banner('INSTALLATION CANCELLED','No PSP disc image selected. Nothing installed.');return 1
    toe_install.MUTE = o['mute']; toe_install.VGAUDIO = v; V090.UNMUTE = set(o['keep']); V090.MUTE_REM = o['mute_rem']; V090.MUTE_DESTINY = o['mute_destiny']
    print('\nOptions: mute remaster-only skits = %s | cutscene movie audio = %s | restored opening = %s | title-logo change = always' % tuple('ON' if x else 'off' for x in (o['mute'], o['movies'], o['opening'])))
    print('Cless / Arche / Sekundes / Valkyrie voices + hit/damage sounds: ' + (', '.join('%s=%s' % (g.capitalize(), 'remaster (not muted)' if g in o['keep'] else 'muted (as in the PSP)') for g in V090.GRUPOS)))
    print('Summoned voices: Rem = %s | Destiny heroes = %s (caster voices unchanged)' % ('muted' if o['mute_rem'] else 'remaster', 'muted' if o['mute_destiny'] else 'remaster'))
    labels=['Prepare PSP audio','Build and install voice banks','Title logo']
    if ff and o['movies']:labels.append('Cutscene movies')
    if ff and o['opening']:labels.append('Restored opening')
    with PROG.Plan(labels) as plan:
        if not plan.run('Prepare PSP audio',prepare,bool):
            print('Preparation did not complete; nothing installed.');return 1
        rv=plan.run('Build and install voice banks',lambda:call(toe_install.main,'install',*rest))
        if rv:print('Voices not installed; remaining phases were skipped.');return rv
        rl=plan.run('Title logo',lambda:logo_safe('install',*rest))
        rm=ro=None
        def movies():
            try:return toe_extras.install_movies(game,get_disc(),ff,v)
            except Exception as e:print('Movie step failed: %s'%e);return 1
        def opening():
            try:return toe_extras.install_opening(game,get_disc(),ff,v)
            except Exception as e:print('Opening step failed: %s'%e);return 1
        if ff and o['movies']:rm=plan.run('Cutscene movies',movies)
        if ff and o['opening']:ro=plan.run('Restored opening',opening)
        st = lambda r, name: '%s %s' % (name, 'skipped' if r is None else ('OK' if r == 0 else 'FAILED (see above)'))
        print('\nSUMMARY:  voices OK | %s | %s | %s | %s' % ('skits muted' if o['mute'] else 'skits kept', st(rl, 'logo'), st(rm, 'movies'), st(ro, 'opening')))
        return 0 if rl==0 and rm in (None,0) and ro in (None,0) else 1


def restore_all(*args):
    t0=time.monotonic()
    import toe_install, toe_extras
    o, rest = parse_opts(list(args)); game, rest = resolve_game(rest)
    if not game:PROG.banner('RESTORE CANCELLED','No game folder selected.');return 1
    rv = call(toe_install.main, 'restore', *rest)
    print('\n--- Title logo ---')
    logo_available=os.path.isdir(os.path.join(WORK,'backup_logo'))
    if logo_available: rl = logo_safe('restore', *rest)
    else: print('No logo backup found next to this program; the logo was left as it is.'); rl = 0
    print('\n--- Cutscene movies and opening ---')
    rm = toe_extras.restore_movies(game); ro = toe_extras.restore_opening(game)
    print('\nSUMMARY:  voices %s | logo %s | movies %s | opening %s' % tuple('RESTORED' if r == 0 else 'NOT restored (see above)' for r in (rv, rl, rm, ro)))
    result=rv or rl or rm or ro
    if result:PROG.banner('RESTORE FINISHED WITH ERRORS','Read the summary above; use Steam integrity verification if needed.',time.monotonic()-t0)
    elif not logo_available:PROG.banner('RESTORE FINISHED','Available steps completed; logo left unchanged (no backup).',time.monotonic()-t0)
    else:PROG.banner('RESTORE COMPLETE','All requested restore steps completed.',time.monotonic()-t0)
    return result

def status(*extra):
    t0=time.monotonic()
    import toe_install, toe_extras
    game,rest=resolve_game(list(extra))
    if not game:PROG.banner('STATUS CANCELLED','No game folder selected.');return 1
    rv = call(toe_install.main,'status',*rest)
    print('  title logo backup: ' + ('exists (logo was installed by this tool)' if os.path.isdir(os.path.join(WORK, 'backup_logo')) else 'none'))
    try:
        md = toe_extras.movie_dir(game); fl = os.listdir(md)
        print('  movie backups: ' + (', '.join(sorted(f.split(toe_extras.SUF_VID+'.')[0] for f in fl if toe_extras.SUF_VID+'.' in f)) or 'none') + ' | opening backup: ' + ('exists' if any(f.startswith('op.pmf.dat'+toe_extras.SUF_OP+'.') for f in fl) else 'none'))
    except Exception: pass
    PROG.banner('STATUS CHECK COMPLETE' if rv==0 else 'STATUS CHECK FAILED','See the bank and backup results above.',time.monotonic()-t0)
    return rv

MENU = '''
 TALES OF ETERNIA REMASTERED - RESTORED ENGLISH VOICES v1.1.2
 -----------------------------------------------------
  1  INSTALL - complete: voices + title logo + cutscene movies + original opening
            (needs ffmpeg and takes several minutes)
  2  INSTALL - without videos: voices + title logo only (no ffmpeg needed)
  3  RESTORE everything to the originals
  4  Status
  5  Delete temporary files (extracted PSP audio, WAV/HCA)
  0  Exit
'''

def ask_yn(q, default):
    r = input('%s [%s] ' % (q, 'Y/n' if default else 'y/N')).strip().lower()
    return default if not r else r in ('y', 'yes', 's', 'sim')

def main():
    a = sys.argv[1:]
    if a:
        c, rest = a[0], a[1:]
        if c == 'select-path' and len(rest)==1:
            import toe_install,toe_extras
            pick={'game':toe_install.pick_game,'disc':pick_disc,'ffmpeg':lambda:toe_extras.find_ffmpeg(force=True)}
            if rest[0] not in pick:return 2
            selected=pick[rest[0]]()
            print('Selected: '+selected if selected else 'Cancelled: no path selected.')
            return 0 if selected else 1
        if c == 'prepare': return 0 if prepare(rest[0] if rest else None) else 1
        if c == 'build': return build_only(*rest)
        if c == 'install': return install_all(*rest)
        if c == 'install-voices': return install(*rest)
        if c == 'restore': return restore_all(*rest)
        if c == 'status': return status(*rest)
        if c == 'logo-install': return logo('install', *rest)
        if c == 'logo-restore': return logo('restore', *rest)
        if c == 'clean': return clean()
        print(__doc__); return 2
    while True:
        print(MENU)
        k = input('Choose: ').strip()
        if k in ('1', '2'):
            extra = []
            if not ask_yn('Mute the new skits that only exist in the remaster (they have no English PSP voice)?', True): extra.append('--no-mute')
            print('\nCless, Arche, Sekundes and Valkyrie have no English voice in the PSP: they are silent there (voices and hit/damage sounds).')
            print('Muting them is faithful to the original; keeping them leaves the remaster sounds, which some people prefer.')
            keep = [g for g in V090.GRUPOS if not ask_yn('Mute %s?' % g.capitalize(), True)]
            if keep: extra += ['--keep-voices', ','.join(keep)]
            if not ask_yn('Mute Rem during the summon (keep the caster voice)?', True): extra.append('--keep-rem-summon')
            if ask_yn('Mute the four heroes during Destiny (keep the caster voice)?', False): extra.append('--mute-destiny-summon')
            extra += ['--opening'] if k == '1' else ['--no-movies']
            install_all(*extra)
        elif k == '3': restore_all()
        elif k == '4': status()
        elif k == '5': clean()
        elif k == '0': return 0
        input('\nPress Enter to continue...')

if __name__ == '__main__':
    try: rc = main()
    except KeyboardInterrupt: rc = 130
    except Exception as e:
        import traceback; traceback.print_exc(); print('\nUnexpected error: %s\nPlease send the text above to the author.' % e); rc = 1
    if getattr(sys, 'frozen', False) and len(sys.argv) == 1: input('\nPress Enter to close...')
    sys.exit(rc)
