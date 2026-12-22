# -*- coding: utf-8 -*-
"""toe_logo.py - title-screen logo: RESTORED + "v1.1.1" instead of the version text, compass ball at 75 percent.
Usage: python toe_logo.py generate|install|restore [--game "folder"]
Needs: pip install numpy UnityPy pillow (on your computer only; nothing is distributed).
Reads the ORIGINAL textures from your own game bundles; no game image is included in this package.
"""
import toe_progress as P
import os, sys, glob, hashlib, shutil, json, toe_compat as C
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from toe_paths import RES, WORK
sys.path.insert(0, os.path.join(RES, 'lib'))
from seyfert import transform as bola
TEXTO = 'v1.1.1'
O_DO_OF = False   # True = the "O" of RESTORED is built from the "o" of "of" (left half mirrored) instead of the mirrored D
IDS = ['0x0801004f', '0x08010050', '0x08010051', '0x08010052', '0x08010053', '0x08010054', '0x08010057']
ID_BOLA = '0x08010058'
# hashes dos pacotes ORIGINAIS: (jogo 2.0.0, jogo 2.1.0). O de 2.1.0 foi tirado dos arquivos atualizados pela Steam em 2026-11-02 (nao verificado por 'Verificar integridade').
ORIG = {'0x0801004f': ('eda769d6ba278fe54a6e90893b2f07f39035536643dfdc053981ce67f02670b3', '946307a5770724adecf8a4ae51f21ef02dad677757cb8fce798f4118ee7afb98'), '0x08010050': ('132beafa709464b8baae69001f77fb1095f2b7bda2e5f44501ca21e94a6131ed', 'ff19273f5f9cbce8dd6c183ff62c8251f58853d7f66ee0988aaac0647a433862'), '0x08010051': ('3afcc5967b20c83bbe42843eda7ab6ef6b2297ba6b77076844072fc817e7fbed', '7dfd2574305885985b8695dd48737ffd3395abd908ff4ba00c7f856426d533e2'), '0x08010052': ('d02a439dca3adde0680deaa50eec9abdf38f57f5629b02b0dad0da61744527db', 'f14acd6f124a783179ba9b362d64349ff53cd76ee1336a0110997f93cd8e6d74'), '0x08010053': ('cfac4216d180098d3868ae04c38552cd1cfbdbb3f3308ab8c4768730cff6613f', '71f6ed6c70f78f98fd7fb29ffbdbe463edebe979e01de80c6e87d7767b164ff8'), '0x08010054': ('3c8bfd9719e9a0bb4456a8981ed0d90b8f3737df16fe5440089639af628daa48', '7dfb8e1afdaf65e810ed1551349070784c27819492c4a43f21170d73526f0de7'), '0x08010057': ('dcb19384e146d3a7a8a9cb8e84ded345d0ce7dd89aab96a1b9fabd71d6f4aceb', '9856e2f8948d99abb36e45bb3e7fa90bf540bf95f4bb3bac63077bec2425f4f6'), '0x08010058': ('91a4facf91da583b83a1b492e4d9eb3d991b01be50aa2e09724e2ce271bb53ac', 'ea3ada894856eaa137acf7927e7695084fcfa978a5745092f1e542195a94e1c4')}
NEW_STOCK = dict(zip(IDS+[ID_BOLA],['0b2c3a0d3fd757561e6f6a262be92dced78120d5b9ed7deb4252f46b0bc98c5e', 'a8313692236ea14b2f752556d6c1f3efebcc8c346c9c5acb20263ff53d7bcd2f', 'a44c9919c93ae4e639bfeaf272ca7a3914feaafa076b6b2b2e1033cd588dcac6', 'd93faed323dc960c9e0d8f84011ac23080a59b25ffae60471b50d059fbbb6c03', 'ddf997b6791139a9c8052df6c1cd7c63d2d34085967f8274c52a607a477a007f', '711a5821818c57e5fb577b485332cc6939a6ab58e3f6970146155cb6bdd97bf2', 'b6a4d3ed00714be2f8d6e5d935bb2c533a61893cd3609c39dd591ac8f0259dd5', 'd0afbdd3d8d0951922126e696b18a5e6cafa6a20c44f0cff0a7fbdb93afeaab4']))
PROFILES = [{k:v[0] for k,v in ORIG.items()},{k:v[1] for k,v in ORIG.items()},NEW_STOCK]
AA = os.path.join('Tales of Eternia Remastered_Data', 'StreamingAssets', 'aa', 'StandaloneWindows64')
BK = os.path.join(WORK, 'backup_logo'); OUT = os.path.join(WORK, 'output_logo')

def sha_arq(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def prem_resize(img, size):
    a = np.array(img).astype(np.float32); al = a[..., 3:4] / 255; a[..., :3] *= al
    r = np.stack([np.array(Image.fromarray(a[..., i]).resize(size, Image.LANCZOS)) for i in range(4)], -1).astype(np.float32)
    al2 = np.clip(r[..., 3:4] / 255, 1e-4, 1); r[..., :3] = np.clip(r[..., :3] / al2, 0, 255)
    return Image.fromarray(r.astype(np.uint8), 'RGBA')

def compor(im, texto=TEXTO):
    """Builds the RESTORED logo from the letters of the REMASTERED word in your own original logo (2048x512)."""
    im = im.convert('RGBA')
    crop = lambda x0, x1, y0=399, y1=512: im.crop((x0, y0, x1, y1))
    RE = crop(1215, 1310); ST = crop(1431, 1529); RED = crop(1573, 1716); D = crop(1670, 1716)
    w = D.size[0]; half = w // 2; Dm = D.transpose(Image.FLIP_LEFT_RIGHT)
    O = Image.new('RGBA', (half * 2 - 2, D.size[1]), (0, 0, 0, 0))
    O.alpha_composite(Dm.crop((0, 0, half, D.size[1])), (0, 0)); O.alpha_composite(D.crop((half, 0, w, D.size[1])), (half - 2, 0))
    if O_DO_OF:
        lh = im.crop((788, 118, 848, 362)); hw = lh.size[0]; ot = Image.new('RGBA', (hw * 2 - 2, lh.size[1]), (0, 0, 0, 0))
        ot.alpha_composite(lh, (0, 0)); ot.alpha_composite(lh.transpose(Image.FLIP_LEFT_RIGHT), (hw - 2, 0))
        f = 86 / 236.0   # glyph height of the "o" (236 px) -> glyph height of the REMASTERED capitals (86 px, rows 8-93 of the crop)
        sm = prem_resize(ot, (int(round(ot.size[0] * f)), int(round(ot.size[1] * f))))
        O = Image.new('RGBA', (sm.size[0], RE.size[1]), (0, 0, 0, 0)); O.alpha_composite(sm, (0, int(round(8 - 4 * f))))
    gap = -3; parts = [RE, ST, O, RED]
    W = sum(p.size[0] for p in parts) + gap * 3; H = RE.size[1]
    RS = Image.new('RGBA', (W, H), (0, 0, 0, 0)); x = 0
    for p in parts: RS.alpha_composite(p, (x, 0)); x += p.size[0] + gap
    s = 0.76; bb = im.getbbox(); core = im.crop(bb)
    sc = prem_resize(core, (int(core.size[0] * s), int(core.size[1] * s))); rs = prem_resize(RS, (int(W * s), int(H * s)))
    canvas = Image.new('RGBA', (2048, 512), (0, 0, 0, 0)); cx = 1037; x0 = cx - sc.size[0] // 2; y0 = 6
    canvas.alpha_composite(sc, (x0, y0))
    rem_bottom = y0 + int((475 - bb[1]) * s); rem_cx = int((1215 + 1716) / 2 - bb[0]) * s + x0
    rx = int(rem_cx - rs.size[0] / 2); ry = rem_bottom - 1
    canvas.alpha_composite(rs, (rx, ry))
    font = ImageFont.truetype(os.path.join(RES, 'fonts', 'DejaVuSans-Bold.ttf'), 26)
    tw = int(font.getlength(texto)) + 16; th = 48
    L = Image.new('RGBA', (tw + 20, th + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((10, 10), texto, font=font, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(20, 12, 8, 255))
    mask = Image.new('L', L.size, 0); ImageDraw.Draw(mask).text((10, 10), texto, font=font, fill=255)
    g = Image.new('RGBA', L.size, (0, 0, 0, 0)); gp = g.load()
    for yy in range(L.size[1]):
        t = min(1, max(0, (yy - 10) / th)); col = (245, int(150 + 90 * t), int(70 + 150 * t), 255)
        for xx in range(L.size[0]): gp[xx, yy] = col
    L2 = L.copy(); L2.paste(Image.composite(g, L, mask), (0, 0), mask)
    glow = Image.new('RGBA', L.size, (40, 200, 110, 0)); glow.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(4)))
    V = Image.new('RGBA', L.size, (0, 0, 0, 0)); V.alpha_composite(glow); V.alpha_composite(L2)
    vx = int(rx + rs.size[0] / 2 - V.size[0] / 2); vy = ry + rs.size[1] - 18
    canvas.alpha_composite(V, (vx, vy))
    return canvas

def achar_pacote(aa, i):
    fs = glob.glob(os.path.join(aa, 'group_residenttexture_texture_assets_%s_*.bundle' % i))
    return fs[0] if len(fs) == 1 else None

def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('generate', 'install', 'restore', 'preview'): print(__doc__); return 2
    cmd = args[0]
    if cmd == 'preview':   # only to check the artwork: needs the original logo PNG (2048x512)
        compor(Image.open(args[1])).save(args[2]); print('preview written'); return 0
    import toe_install as I
    game = args[args.index('--game') + 1].strip().strip('"') if '--game' in args else I.achar_jogo()
    if not game:game=I.pick_game()
    if not game:print('Cancelled: game folder not selected.');return 1
    aa = os.path.join(game, AA)
    if not os.path.isdir(aa): print('ERROR: not found: ' + aa); return 1
    print('Game: ' + game)
    steam=C.steam_build(game)
    fontes={i:achar_pacote(aa,i) for i in IDS+[ID_BOLA]}
    if not all(fontes.values()):print('STOPPED: ambiguous or missing logo bundles.');return 1
    hs={i:sha_arq(p) for i,p in fontes.items()}
    meta=os.path.join(aa,'ToePatcher.logo.json')
    if cmd=='restore':
        if hs in PROFILES:print('Logo already stock.');return 0
        try:
            with open(meta,encoding='utf-8') as f:state=json.load(f)
        except (OSError,ValueError):print('No verified logo backup record; use Steam verify.');return 1
        orig=state.get('original',{}); installed=state.get('installed',{})
        if orig not in PROFILES or state.get('build')!=steam or any(hs[i] not in (orig.get(i),installed.get(i)) for i in fontes):
            print('STOPPED: logo changed or Steam build changed.');return 1
        bk_dir=os.path.join(BK,(steam or 'stock')+'.'+C.fingerprint(orig)[:16])
        for i,p in fontes.items():
            b=os.path.join(bk_dir,os.path.basename(p))
            if not os.path.isfile(b) or sha_arq(b)!=orig[i]:print('Invalid logo backup.');return 1
        for i,p in fontes.items():I.copy_verified(os.path.join(bk_dir,os.path.basename(p)),p,orig[i])
        return 0
    if hs not in PROFILES:
        print('STOPPED: unknown original logo bundle set. This optional step is skipped.');return 1
    import UnityPy
    from UnityPy.enums import TextureFormat
    os.makedirs(OUT, exist_ok=True)
    def textura(env, nome):
        for o in env.objects:
            if o.type.name == 'Texture2D':
                d = o.read()
                if d.m_Name == nome: return d
    def load_bytes(path):
        with open(path,'rb') as f: return UnityPy.load(f.read())
    envs = {i: load_bytes(fontes[i]) for i in IDS}
    NEW = compor(textura(envs[IDS[0]], 'ToE_logo').image)
    ok = 0
    for i in P.track(IDS,'Generate title logo textures','bundles'):
        d = textura(envs[i], 'ToE_logo'); assert (d.m_Width, d.m_Height) == NEW.size
        d.set_image(NEW, target_format=TextureFormat.RGBA32, mipmap_count=1); d.save()
        dados = envs[i].file.save(packer='lz4'); p = os.path.join(OUT, os.path.basename(fontes[i])); open(p, 'wb').write(dados)
        for o in load_bytes(p).objects:
            if o.type.name == 'Texture2D': ok += int(np.abs(np.array(o.read().image.convert('RGBA')).astype(int) - np.array(NEW).astype(int)).max() <= 2)
    print('Generate compass texture (bundle 8 of 8)',flush=True)
    e = load_bytes(fontes[ID_BOLA]); d = textura(e, 'ToE_logo_seyfert'); nova = bola(d.image, 0.75, -50)
    d.set_image(nova, target_format=TextureFormat.RGBA32, mipmap_count=1); d.save()
    dados = e.file.save(packer='lz4'); p = os.path.join(OUT, os.path.basename(fontes[ID_BOLA])); open(p, 'wb').write(dados)
    for o in load_bytes(p).objects:
        if o.type.name == 'Texture2D': ok += int(np.abs(np.array(o.read().image.convert('RGBA')).astype(int) - np.array(nova).astype(int)).max() <= 2)
    print('Bundles generated and verified: %d of 8.' % ok)
    if ok != 8: print('Verification FAILED. Nothing was installed.'); return 1
    if cmd == 'generate': print('Generated in ' + OUT + ' (game not changed).'); return 0
    bk_dir=os.path.join(BK,(steam or 'stock')+'.'+C.fingerprint(hs)[:16])
    os.makedirs(bk_dir,exist_ok=True)
    for i,p in P.track(list(fontes.items()),'Verify original logo backups','bundles'):
        b=os.path.join(bk_dir,os.path.basename(p))
        if not os.path.isfile(b): I.copy_verified(p,b,hs[i])
        if sha_arq(b)!=hs[i]:print('Invalid backup.');return 1
    if {i:sha_arq(p) for i,p in fontes.items()}!=hs or C.steam_build(game)!=steam:print('Game changed during build.');return 1
    installed={i:sha_arq(os.path.join(OUT,os.path.basename(p))) for i,p in fontes.items()}
    with open(meta+'.tmp','w',encoding='utf-8') as f:json.dump({'build':steam,'original':hs,'installed':installed},f,indent=2)
    os.replace(meta+'.tmp',meta)
    for i,p in P.track(list(fontes.items()),'Install logo textures','bundles'):I.copy_verified(os.path.join(OUT,os.path.basename(p)),p,installed[i])
    return 0 if {i:sha_arq(p) for i,p in fontes.items()}==installed else 1

if __name__ == '__main__': sys.exit(main())
