# -*- coding: utf-8 -*-
"""toe_install.py - step 4: installs/restores the test patch in the Steam game, with backup.
Usage: python toe_install.py install|restore|status [--game "game folder"] [--orig "folder with original Vo files (testing only)"]
Rules: only installs if Vo.acb, Vo.awb and the S00 bank are the ORIGINALS; never deletes an existing backup;
verifies hashes after copying.
"""
import sys, os, re, shutil, hashlib, subprocess, datetime, json, toe_compat as C
from toe_paths import RES, WORK
import toe_build as B
ORIG = B.ORIG
SUF = '.PRE_PATCH_TEST'
MUTE = False      # set by the patcher: silence the remaster-only skits
VGAUDIO = None
ARQS = ('Vo.acb', 'Vo.awb', 'toe_psp_se_bank_S00.acb')
GAME = 'Tales of Eternia Remastered'
REL = os.path.join(GAME + '_Data', 'StreamingAssets', 'Sound', 'en')

def sha_arq(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()

def achar_jogo():
    cands = []
    for r in (os.environ.get('ProgramFiles(x86)'), os.environ.get('ProgramFiles'), 'C:\\Program Files (x86)', 'C:\\Program Files'):
        if r: cands.append(os.path.join(r, 'Steam'))
    try:
        import winreg
        for hive, key in ((winreg.HKEY_CURRENT_USER, r'Software\Valve\Steam'), (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\WOW6432Node\Valve\Steam')):
            try:
                with winreg.OpenKey(hive, key) as k:
                    for nome in ('SteamPath', 'InstallPath'):
                        try: cands.append(winreg.QueryValueEx(k, nome)[0])
                        except OSError: pass
            except OSError: pass
    except ImportError: pass
    libs = []
    for c in list(cands):
        v = os.path.join(c, 'steamapps', 'libraryfolders.vdf')
        if os.path.isfile(v):
            for m in re.findall(r'"path"\s+"([^"]+)"', open(v, encoding='utf-8', errors='ignore').read()):
                cands.append(m.replace('\\\\', '\\'))
    for c in cands:
        g = os.path.join(c, 'steamapps', 'common', GAME)
        if os.path.isdir(os.path.join(g, REL)): return g
    return None

def state_path(snd): return os.path.join(snd, 'ToePatcher.install.json')

def load_state(snd):
    try:
        with open(state_path(snd),encoding='utf-8') as f:return json.load(f)
    except (OSError,ValueError):return {}

def identity(build, hs):
    return (build or 'stock') + '.' + C.fingerprint(hs)[:16]

def backup(snd, x, build, hs):
    return os.path.join(snd, x + SUF + '.' + identity(build, hs))

def copy_verified(src, dst, digest):
    if sha_arq(src)!=digest: raise ValueError('Source changed: '+src)
    tmp=dst+'.tmp'; shutil.copy2(src,tmp)
    if sha_arq(tmp)!=digest: raise ValueError('Copy verification failed: '+dst)
    os.replace(tmp,dst)

def estado(snd):
    h=C.hashes(snd)
    return ('ORIGINAL' if h in C.KNOWN.values() else 'MODIFIED/UNKNOWN'),h

def restore_banks(game,snd,hs):
    steam=C.steam_build(game)
    if hs in C.KNOWN.values() and (steam not in C.KNOWN or hs==C.KNOWN[steam]):
        print('Known stock banks already present. Nothing restored.'); return 0
    state=load_state(snd); original=state.get('original',{}); installed=state.get('installed',{}); build=state.get('build')
    if not build or (steam and steam!=build) or set(original)!=set(ARQS) or set(installed)!=set(ARQS):
        print('STOPPED: no same-build verified backup record. Verify integrity in Steam.'); return 1
    if any(hs[x] not in (original[x],installed[x]) for x in ARQS):
        print('STOPPED: banks changed since installation. Verify integrity in Steam.'); return 1
    paths={x:backup(snd,x,build,original) for x in ARQS}
    if any(not os.path.isfile(p) or sha_arq(p)!=original[x] for x,p in paths.items()):
        print('STOPPED: incomplete or invalid backups. Verify integrity in Steam.'); return 1
    for x,p in paths.items(): copy_verified(p,os.path.join(snd,x),original[x])
    return 0 if C.hashes(snd)==original else 1

def main():
    args=sys.argv[1:]
    if not args or args[0] not in ('install','restore','status'): print(__doc__); return 2
    cmd=args[0]; game=None; orig_dir=None
    if '--game' in args: game=args[args.index('--game')+1].strip().strip('"')
    if '--orig' in args: orig_dir=args[args.index('--orig')+1].strip().strip('"')
    game=game or achar_jogo() or input('Paste the game folder: ').strip().strip('"')
    snd=os.path.join(game,REL)
    if any(not os.path.isfile(os.path.join(snd,x)) for x in ARQS):
        print('ERROR: missing game banks.'); return 1
    est,hs=estado(snd); steam=C.steam_build(game)
    print('Game: '+game); print('Steam build: '+str(steam or 'unavailable')); print('Bank state: '+est)
    if cmd=='status':
        for x,h in hs.items(): print(x+': '+h)
        record=load_state(snd)
        if record:print('  recorded backup build: '+str(record.get('build')))
        return 0
    if cmd=='restore': return restore_banks(game,snd,hs)
    state=load_state(snd)
    if any(state.get('installed',{}).get(x)==hs[x] and state.get('original',{}).get(x)!=hs[x] for x in ARQS):
        print('STOPPED: already patched or partly patched. Restore or verify integrity first.'); return 1
    try: hs,build,future=C.approve(game,snd)
    except (ValueError,AssertionError,OSError,KeyError) as e:
        print('STOPPED: '+str(e)); return 1
    if orig_dir and C.hashes(orig_dir)!=hs: print('Test source differs from originals.');return 1
    if shutil.disk_usage(snd).free < 1<<30: print('Not enough free space.');return 1
    saida=os.path.join(WORK,'output_patch')
    sys.argv=['toe_build.py',orig_dir or snd,saida]
    if B.main()!=0: print('Build failed; no change made.');return 1
    if MUTE:
        import toe_extras
        try: toe_extras.mute_skits(saida,VGAUDIO)
        except Exception as e: print('Muting failed (%s); no change made.'%e);return 1
    if C.hashes(snd)!=hs or C.steam_build(game)!=steam: print('Game changed during build.');return 1
    new=C.hashes(saida)
    for x in ARQS:
        bk=backup(snd,x,build,hs)
        if not os.path.exists(bk):copy_verified(os.path.join(snd,x),bk,hs[x])
        if sha_arq(bk)!=hs[x]:print('Invalid backup: '+x);return 1
    m=state_path(snd)
    with open(m+'.tmp','w',encoding='utf-8') as f:json.dump({'build':build,'original':hs,'installed':new},f,indent=2)
    os.replace(m+'.tmp',m)
    for x in ARQS:copy_verified(os.path.join(saida,x),os.path.join(snd,x),new[x])
    if C.hashes(snd)!=new: print('Copy verification failed. Use restore.');return 1
    print('Installed and verified; backups for build '+build+' retained.')
    return 0

if __name__=='__main__':sys.exit(main())
