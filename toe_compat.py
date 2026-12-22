"""Verified bank compatibility and per-install provenance; no game assets included."""
import csv, hashlib, json, os, re, sys
from toe_paths import RES
sys.path.insert(0, os.path.join(RES, 'lib'))
import utf, afs2, afs2b

S00 = 'toe_psp_se_bank_S00.acb'
FILES = ('Vo.acb','Vo.awb',S00)
OLD = dict(zip(FILES, ['7c9b0d532912b31701b7a79c7e1ce25e23754120ad16d0d2b99f2b5ff5efffff','ae7d6d7c021362b3cb4825d7bc5cb688ee0cd2ce3879762e43504b6aa3e59de7','4076f691fd3a565e1a4760383751b413eca08b583f98bf52519835d0cfc54c9d']))
NEW = dict(OLD, **{S00:'ecf36161d11ff307f12f01fe7ce9cc93bb616efbf34f32d24250463707570225'})
KNOWN = {'26274855':OLD, '27064864':NEW}
APPROVED = None
EXPECTED_STRUCTURE = {'Vo.acb':'ecf2440f0ce870fe23b9fb6dd807584f0308a5db7bfe8f1c47d6ed8a51b914b6','toe_psp_se_bank_S00.acb':'86e224c58385c01d73c77f3bf0145fe85b221e8211005a18234575c2b264ac76'}

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<22),b''): h.update(b)
    return h.hexdigest()

def hashes(folder):
    return {x:sha(os.path.join(folder,x)) for x in FILES}

def steam_build(game):
    p=os.path.join(os.path.dirname(os.path.dirname(game)),'appmanifest_3470960.acf')
    try:
        with open(p,encoding='utf-8') as f: data=f.read()
        if re.search(r'"installdir"\s+"Tales of Eternia Remastered"',data):
            m=re.search(r'"buildid"\s+"(\d+)"',data)
            if m:return m.group(1)
    except OSError:pass
    return None

def fingerprint(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def layout(folder):
    result={}
    for name in ('Vo.acb',S00):
        with open(os.path.join(folder,name),'rb') as f: acb=f.read()
        t=utf.parse(acb); R=t.rows[0]; assert len(t.rows)==1
        schema=lambda t:[t.name,t.ver,t.rsz,[(f['name'],f['st'],f['ty']) for f in t.fields]]
        wt,ct,cn=[utf.parse(R[k][1]) for k in ('WaveformTable','CueTable','CueNameTable')]
        # Exclude duration/sample counts so upstream audio replacements are allowed.
        # Preserve mappings, frequencies, channel formats and codec metadata.
        waves=[{k:v for k,v in r.items() if k!='NumSamples'} for r in wt.rows]
        cues=[{k:v for k,v in r.items() if k!='Length'} for r in ct.rows]
        names=[(utf.sget(cn,r['CueName']),r['CueIndex']) for r in cn.rows]
        def awb_layout(data, require_roundtrip=True):
            a=afs2.parse_afs2(data); assert len(set(a['ids']))==a['cnt'] and a['al']>0 and all(0<=s<e<=len(data) for s,e in a['ents'])
            payloads=[data[s:e] for s,e in a['ents']]
            if require_roundtrip: assert afs2b.build_afs2(a,payloads)==data
            return [a[k] for k in ('ver','osz','idsz','cnt','al','sub','ids')]
        ml=awb_layout(R['AwbFile'][1]); assert ml[-1]==list(range(len(ml[-1])))
        stream=None
        if name=='Vo.acb':
            with open(os.path.join(folder,'Vo.awb'),'rb') as f: data=f.read()
            stream=awb_layout(data)
            assert utf.parse(R['StreamAwbHash'][1]).rows[0]['Hash'][1]==hashlib.md5(data).digest()
            assert data.startswith(utf.parse(R['StreamAwbAfs2Header'][1]).rows[0]['Header'][1])
        # Some fields store table offsets as tuples; serialized byte blobs are represented by hash.
        def safe(o):
            if isinstance(o,bytes):return {'bytes':hashlib.sha256(o).hexdigest()}
            if isinstance(o,dict):return {k:safe(v) for k,v in o.items()}
            if isinstance(o,(list,tuple)):return [safe(v) for v in o]
            return o
        result[name]=fingerprint(safe([schema(t),schema(wt),schema(ct),schema(cn),waves,cues,names,ml,stream]))
    return result

def approve(game,folder):
    global APPROVED
    APPROVED=None
    h=hashes(folder); build=steam_build(game)
    known=next((k for k,v in KNOWN.items() if h==v),None)
    if build in KNOWN and known!=build:
        raise ValueError('Steam build and known original hashes disagree. Verify integrity in Steam.')
    if not known and not build:
        raise ValueError('Unknown files without a readable Steam build manifest.')
    future=not known or (build and build not in KNOWN)
    if future:
        print('WARNING: this game build has not been tested. Even compatible file structure does not guarantee correct gameplay. Unknown layouts will be rejected.')
    ans=input('Are these original game files from Steam (fresh installation or verified integrity, no existing patch)? Type YES to continue: ').strip().lower()
    if ans not in ('yes','y','sim','s'):
        raise ValueError('Cancelled. Verify game files in Steam first.')
    if future:
        got=layout(folder)
        if got!=EXPECTED_STRUCTURE:
            raise ValueError('Unsupported bank structure. Please report the build and hashes to the author.')
    APPROVED=h
    return h, build or known, future

def accepted(name,digest):
    return digest in {OLD[name],NEW[name]} or (APPROVED is not None and APPROVED.get(name)==digest)

