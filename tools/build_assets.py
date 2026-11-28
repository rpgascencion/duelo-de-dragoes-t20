#!/usr/bin/env python3
"""
Gera todos os assets locais (.webp) do módulo duelo-de-dragoes-t20:
- Capas oficiais das 20 edições (covers/adv_01.webp .. adv_20.webp)
- Tokens circulares com as molduras oficiais do Tormenta20 por tamanho (1q/2q/3q/6q/pj)
- Mapas táticos otimizados (.webp) das Edições #01 a #20, incluindo paredes/luzes escaladas de 7 cenas JSON do Foundry
- Handouts oficiais das cartas, Jogo da Concha e Correspondências de Edauros
- Ícones RPG 128x128 (.webp) para todos os itens, armas, artefatos, pratos, venenos, materiais e poderes
100% local — ZERO URLs externas.
"""
import os, glob, math, json, zipfile, re
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

REPO = "/home/antigravity/rpgascencion/duelo-de-dragoes-t20"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/ddd"
PDF_IMGS = f"{SCRATCH}/pdf_imgs"
DRIVE_RAW = f"{SCRATCH}/drive_curated"
FRAMES_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/cdr/t20_frames"

COVERS_OUT = f"{REPO}/covers"
TOKENS_OUT = f"{REPO}/tokens"
MAPS_OUT = f"{REPO}/maps"
HANDOUTS_OUT = f"{REPO}/handouts"
ICONS_OUT = f"{REPO}/icons"
for d in (COVERS_OUT, TOKENS_OUT, MAPS_OUT, HANDOUTS_OUT, ICONS_OUT):
    os.makedirs(d, exist_ok=True)

# ---------------------------------------------------------------------------
# Official Tormenta20 token frames (by creature size)
# ---------------------------------------------------------------------------
FRAME_SPECS = {
    "1q": ("ameaca_1q.png", 300, 0.89),
    "2q": ("ameaca_2q.png", 360, 0.92),
    "3q": ("ameaca_3q.png", 420, 0.925),
    "6q": ("ameaca_6q.png", 512, 0.958),
    "pj": ("pj_1q.png",     300, 0.885),
}
_FRAME_CACHE = {}

def get_frame(frame_key):
    if frame_key not in _FRAME_CACHE:
        fname, sz, mask_r = FRAME_SPECS.get(frame_key, FRAME_SPECS["1q"])
        fim = Image.open(os.path.join(FRAMES_DIR, fname)).convert("RGBA")
        if fim.size != (sz, sz):
            fim = fim.resize((sz, sz), Image.Resampling.LANCZOS)
        _FRAME_CACHE[frame_key] = (fim, sz, mask_r)
    return _FRAME_CACHE[frame_key]


def pdf_img(issue, idx):
    pat = f"{PDF_IMGS}/rt20_{issue:02d}/img_{idx:02d}_*.jpg"
    hits = sorted(glob.glob(pat))
    if not hits:
        raise FileNotFoundError(f"Missing PDF image: {pat}")
    return hits[0]


def make_circular_token(src_path, out_name, frame_key="1q", trim=0.04, tint=None, top_bias=0.14):
    """Recorta com foco na cabeça (se retrato vertical) e aplica moldura oficial T20."""
    out_path = os.path.join(TOKENS_OUT, out_name)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500: return out_path
    frame_im, size, mask_r = get_frame(frame_key)
    im = Image.open(src_path).convert("RGBA")
    w, h = im.size
    side = min(w, h)
    crop_side = max(16, int(side * (1.0 - trim * 2)))
    cx = w // 2
    if h > w * 1.08:
        # Head-biased crop so vertical portraits never slice off heads
        top = int((h - crop_side) * top_bias)
        cy = top + crop_side // 2
    else:
        cy = h // 2
    x0 = max(0, min(w - crop_side, cx - crop_side // 2))
    y0 = max(0, min(h - crop_side, cy - crop_side // 2))
    sq = im.crop((x0, y0, x0 + crop_side, y0 + crop_side)).resize((size, size), Image.Resampling.LANCZOS)

    if tint:
        r_m, g_m, b_m = tint
        r, g, b, a = sq.split()
        r = r.point(lambda x: min(255, int(x * r_m)))
        g = g.point(lambda x: min(255, int(x * g_m)))
        b = b.point(lambda x: min(255, int(x * b_m)))
        sq = Image.merge("RGBA", (r, g, b, a))

    rgb = sq.convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.06)
    rgb = ImageEnhance.Sharpness(rgb).enhance(1.08)
    sq = rgb.convert("RGBA")

    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    rad = int((size / 2.0) * mask_r)
    c = size // 2
    md.ellipse((c - rad, c - rad, c + rad, c + rad), fill=255)

    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(sq, (0, 0), mask)
    canvas = Image.alpha_composite(canvas, frame_im)
    out_path = os.path.join(TOKENS_OUT, out_name)
    canvas.save(out_path, "WEBP", quality=85, method=3)
    return out_path


def make_emblem_token(out_name, bg1, bg2, accent, shape="hazard", frame_key="1q"):
    out_path = os.path.join(TOKENS_OUT, out_name)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500: return out_path
    frame_im, size, mask_r = get_frame(frame_key)
    bg = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    cx = cy = size / 2.0
    px = bg.load()
    for y in range(size):
        for x in range(size):
            t = min(1.0, math.hypot(x - cx, y - cy) / (size * 0.5))
            px[x, y] = (
                int(bg1[0] * (1 - t) + bg2[0] * t),
                int(bg1[1] * (1 - t) + bg2[1] * t),
                int(bg1[2] * (1 - t) + bg2[2] * t),
                255,
            )
    d = ImageDraw.Draw(bg)
    sc = size / 360.0
    d.ellipse((int(48*sc), int(48*sc), int(312*sc), int(312*sc)), outline=(*accent, 110), width=max(2, int(3*sc)))
    c = size // 2
    if shape == "hazard":
        pts = [(c, int(92*sc)), (int(268*sc), int(252*sc)), (int(92*sc), int(252*sc))]
        d.polygon(pts, fill=(*accent, 42), outline=(*accent, 235))
        d.line(pts + [pts[0]], fill=(*accent, 245), width=max(3, int(6*sc)))
        d.rectangle((c - int(7*sc), int(144*sc), c + int(7*sc), int(206*sc)), fill=(255, 245, 220, 245))
        d.ellipse((c - int(9*sc), int(218*sc), c + int(9*sc), int(236*sc)), fill=(255, 245, 220, 245))
    elif shape == "ice":
        for ang in range(0, 180, 30):
            rad = math.radians(ang)
            r = int(85*sc)
            d.line((c - math.cos(rad)*r, c - math.sin(rad)*r, c + math.cos(rad)*r, c + math.sin(rad)*r), fill=(*accent, 235), width=max(3, int(5*sc)))
        d.ellipse((c - int(22*sc), c - int(22*sc), c + int(22*sc), c + int(22*sc)), fill=(225, 248, 255, 240))
    elif shape == "fire":
        pts = [(c, int(84*sc)), (int(238*sc), int(204*sc)), (int(210*sc), int(260*sc)), (int(150*sc), int(260*sc)), (int(122*sc), int(204*sc))]
        d.polygon(pts, fill=(*accent, 200), outline=(255, 240, 180, 245))
        pts2 = [(c, int(134*sc)), (int(208*sc), int(220*sc)), (int(152*sc), int(220*sc))]
        d.polygon(pts2, fill=(255, 240, 170, 235))
    elif shape == "wave":
        for dy in (-35, 0, 35):
            pts = []
            for x in range(int(95*sc), int(266*sc), 8):
                y = c + int(dy*sc) + int(math.sin((x - 95*sc) * 0.08) * 14 * sc)
                pts.append((x, y))
            d.line(pts, fill=(*accent, 235), width=max(4, int(7*sc)))
    elif shape == "crown":
        pts = [(int(104*sc), int(235*sc)), (int(104*sc), int(145*sc)), (int(142*sc), int(185*sc)),
               (c, int(118*sc)), (int(218*sc), int(185*sc)), (int(256*sc), int(145*sc)), (int(256*sc), int(235*sc))]
        d.polygon(pts, fill=(*accent, 215), outline=(255, 245, 200, 245))
    elif shape == "skull":
        d.ellipse((int(120*sc), int(104*sc), int(240*sc), int(218*sc)), fill=(*accent, 225))
        d.rectangle((int(148*sc), int(200*sc), int(212*sc), int(248*sc)), fill=(*accent, 225))
        d.ellipse((int(144*sc), int(148*sc), int(170*sc), int(174*sc)), fill=(*bg2, 255))
        d.ellipse((int(190*sc), int(148*sc), int(216*sc), int(174*sc)), fill=(*bg2, 255))
    else:
        # Dragon claw / shield emblem
        pts = [(c, int(92*sc)), (int(252*sc), int(140*sc)), (int(232*sc), int(226*sc)), (c, int(268*sc)), (int(128*sc), int(226*sc)), (int(108*sc), int(140*sc))]
        d.polygon(pts, fill=(*accent, 195), outline=(255, 240, 200, 245))

    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    rad = int((size / 2.0) * mask_r)
    md.ellipse((c - rad, c - rad, c + rad, c + rad), fill=255)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(bg, (0, 0), mask)
    canvas = Image.alpha_composite(canvas, frame_im)
    out_path = os.path.join(TOKENS_OUT, out_name)
    canvas.save(out_path, "WEBP", quality=85, method=3)
    return out_path


# ---------------------------------------------------------------------------
# 1. ALL 20 OFFICIAL COVERS (from RT20_01..20 PDFs)
# ---------------------------------------------------------------------------
COVER_MAP = {
    1: (1, 16), 2: (2, 1), 3: (3, 1), 4: (4, 1), 5: (5, 14),
    6: (6, 1), 7: (7, 17), 8: (8, 1), 9: (9, 1), 10: (10, 1),
    11: (11, 1), 12: (12, 1), 13: (13, 1), 14: (14, 1), 15: (15, 1),
    16: (16, 1), 17: (17, 1), 18: (18, 1), 19: (19, 1), 20: (20, 1),
}

def build_covers():
    for adv_num, (iss, img_idx) in COVER_MAP.items():
        src = pdf_img(iss, img_idx)
        im = Image.open(src).convert("RGB")
        im.thumbnail((560, 760), Image.Resampling.LANCZOS)
        if os.path.exists(f"{COVERS_OUT}/adv_{adv_num:02d}.webp"): continue
        im.save(f"{COVERS_OUT}/adv_{adv_num:02d}.webp", "WEBP", quality=84, method=3)
    print(f"Built {len(COVER_MAP)} official covers.")


# ---------------------------------------------------------------------------
# 2. ALL OFFICIAL TOKENS WITH OFFICIAL T20 FRAMES (1q/2q/3q/6q/pj)
# ---------------------------------------------------------------------------
# (out_filename, source_spec, frame_key, tint, top_bias)
# source_spec: ("pdf", issue, idx) OR ("drive", rel_path)
TOKEN_SPECS = [
    # === ED 01 ===
    ("doce.webp",                   ("pdf", 1, 2),  "pj", None, 0.14),
    ("glop_de_gelo.webp",           ("pdf", 1, 3),  "1q", None, 0.14),
    ("saqueador_escudo.webp",       ("pdf", 1, 4),  "1q", None, 0.10),
    ("saqueador_machadinhas.webp",  ("pdf", 1, 4),  "1q", (0.88, 0.96, 1.12), 0.10),
    ("kallyagrai_frio_inf.webp",    ("pdf", 1, 6),  "1q", None, 0.12),
    ("nicanor.webp",                ("pdf", 1, 7),  "pj", None, 0.14),
    ("safira.webp",                 ("pdf", 1, 8),  "pj", None, 0.14),
    ("orendir.webp",                ("pdf", 1, 9),  "pj", None, 0.14),
    ("zaldrin.webp",                ("pdf", 1, 10), "pj", None, 0.14),

    # === ED 02 ===
    ("thalassa.webp",               ("pdf", 2, 4),  "pj", None, 0.14),
    ("lobo_branco.webp",            ("pdf", 2, 5),  "1q", None, 0.18),
    ("cultista_kally.webp",         ("pdf", 2, 8),  "1q", None, 0.14),
    ("capanga.webp",                ("drive", "tokens_extra/capanga.png"), "1q", (0.95, 0.85, 0.85), 0.14),
    ("golem_de_nor.webp",           ("pdf", 4, 4),  "1q", None, 0.14),
    ("carcaju.webp",                ("pdf", 2, 5),  "1q", (1.10, 0.85, 0.72), 0.18),

    # === ED 03 ===
    ("hip_higgarin.webp",           ("pdf", 3, 2),  "pj", None, 0.14),
    ("cerise.webp",                 ("pdf", 3, 4),  "1q", None, 0.14),
    ("kobold_patrulheiro.webp",     ("pdf", 3, 6),  "1q", None, 0.14),
    ("kallyagrai_frio_sup.webp",    ("pdf", 3, 7),  "2q", None, 0.12),

    # === ED 04 ===
    ("minotauro_adulto.webp",       ("pdf", 4, 2),  "1q", None, 0.10),
    ("minotauro_adolescente.webp",  ("pdf", 4, 3),  "1q", None, 0.14),
    ("serpe_branca.webp",           ("pdf", 4, 5),  "2q", None, 0.14),
    ("frisiano.webp",               ("pdf", 4, 6),  "1q", None, 0.14),
    ("borr.webp",                   ("pdf", 4, 7),  "pj", None, 0.14),
    ("zumbi.webp",                  ("pdf", 13, 5), "1q", (0.80, 1.05, 0.90), 0.12),
    ("turba_zumbi.webp",            ("pdf", 13, 5), "2q", (0.75, 0.95, 1.05), 0.12),

    # === ED 05 ===
    ("durgalinn.webp",              ("pdf", 5, 1),  "pj", None, 0.14),
    ("ogra_escravizada.webp",       ("pdf", 5, 2),  "2q", None, 0.10),
    ("arcano_guerra.webp",          ("pdf", 5, 3),  "1q", None, 0.10),
    ("dame_lia.webp",               ("pdf", 5, 7),  "pj", None, 0.14),
    ("recruta_purista.webp",        ("pdf", 5, 6),  "1q", None, 0.08),
    ("sargento_purista.webp",       ("pdf", 5, 6),  "1q", (1.15, 0.90, 0.85), 0.08),
    ("soldado_purista.webp",        ("pdf", 5, 6),  "1q", (0.92, 0.95, 1.08), 0.08),
    ("corcel_comando.webp",         ("pdf", 6, 2),  "2q", None, 0.14),
    ("mineiros_bebados.webp",       ("pdf", 5, 1),  "2q", (0.95, 0.88, 0.80), 0.14),

    # === ED 06 ===
    ("sir_aegoron.webp",            ("pdf", 6, 3),  "pj", None, 0.14),
    ("sir_jann_marlinor.webp",      ("pdf", 6, 4),  "1q", None, 0.14),
    ("hanalendariana.webp",         ("pdf", 6, 6),  "pj", None, 0.14),
    ("dennis_stramm.webp",          ("pdf", 6, 7),  "1q", None, 0.14),
    ("cavaleiro_iniciante.webp",    ("pdf", 6, 7),  "1q", (0.85, 0.98, 1.15), 0.14),
    ("serpe_jovem.webp",            ("pdf", 4, 5),  "1q", (0.85, 1.05, 0.82), 0.14),

    # === ED 07 ===
    ("uriel.webp",                  ("pdf", 7, 4),  "1q", None, 0.14),
    ("elemental_veneno.webp",       ("pdf", 7, 5),  "1q", None, 0.14),
    ("kallyagrai_veneno_inf.webp",  ("pdf", 7, 10), "1q", None, 0.14),
    ("kallyagrai_veneno_sup.webp",  ("pdf", 7, 11), "1q", None, 0.12),
    ("kobold_corajoso.webp",        ("pdf", 3, 6),  "1q", (1.15, 0.95, 0.80), 0.14),
    ("patrulha_kobold.webp",        ("pdf", 3, 6),  "2q", (0.90, 1.12, 0.85), 0.14),
    ("serpe.webp",                  ("pdf", 7, 11), "2q", (0.88, 1.10, 0.80), 0.14),

    # === ED 08 ===
    ("capitao_tabalinn.webp",       ("pdf", 8, 2),  "pj", None, 0.14),
    ("alvolis.webp",                ("pdf", 8, 3),  "pj", None, 0.14),
    ("aria.webp",                   ("pdf", 8, 4),  "1q", None, 0.14),
    ("veskaranda.webp",             ("pdf", 8, 5),  "3q", None, 0.12),
    ("aranzirius.webp",             ("pdf", 8, 6),  "1q", None, 0.10),
    ("acacia.webp",                 ("pdf", 8, 7),  "pj", None, 0.14),
    ("homem_piranha.webp",          ("pdf", 8, 9),  "1q", None, 0.14),
    ("barbaro_purpura.webp",        ("pdf", 8, 9),  "1q", (1.12, 0.86, 1.12), 0.14),

    # === ED 09 ===
    ("amarthanaradan.webp",         ("pdf", 9, 2),  "1q", None, 0.14),
    ("gatuno_mestre.webp",          ("pdf", 9, 3),  "1q", None, 0.12),
    ("trina.webp",                  ("pdf", 9, 4),  "1q", None, 0.14),
    ("zakkrad.webp",                ("pdf", 9, 5),  "1q", None, 0.14),
    ("jagunco.webp",                ("pdf", 9, 5),  "1q", (0.90, 0.88, 1.05), 0.14),
    ("moggo_navalha.webp",          ("pdf", 9, 3),  "1q", (1.15, 0.90, 0.85), 0.12),
    ("sacerdote_hyninn.webp",       ("pdf", 9, 2),  "1q", (0.85, 0.92, 1.15), 0.14),

    # === ED 10 ===
    ("mari_labareda.webp",          ("pdf", 10, 4), "pj", None, 0.14),
    ("mari_lanceira.webp",          ("pdf", 10, 4), "pj", (1.15, 1.02, 0.88), 0.14),
    ("sorriso.webp",                ("pdf", 10, 6), "1q", None, 0.14),
    ("zarllach_fariell.webp",       ("pdf", 10, 6), "pj", (0.92, 0.95, 1.08), 0.14),
    ("kanndrazu.webp",              ("pdf", 10, 8), "3q", None, 0.14),
    ("kallyagrai_fogo_sup.webp",    ("pdf", 10, 9), "2q", None, 0.14),
    ("kallyagrai_fogo_inf.webp",    ("pdf", 10, 9), "1q", (1.08, 0.92, 0.85), 0.14),
    ("clerigo_kally.webp",          ("pdf", 7, 6),  "1q", (1.15, 0.85, 0.85), 0.14),
    ("dracomante.webp",             ("pdf", 7, 4),  "1q", (1.12, 0.88, 0.95), 0.14),
    ("duplo_cultista.webp",         ("pdf", 16, 4), "1q", (0.95, 0.85, 1.05), 0.14),

    # === ED 11 ===
    ("stridnix.webp",               ("pdf", 11, 5), "1q", None, 0.14),
    ("khirollandra.webp",           ("pdf", 11, 6), "1q", None, 0.14),
    ("trishantyr.webp",             ("pdf", 11, 7), "1q", None, 0.14),
    ("rebelde_bruma.webp",          ("pdf", 11, 8), "1q", None, 0.14),
    ("bando_rebeldes.webp",         ("pdf", 11, 8), "2q", (1.08, 0.92, 0.92), 0.14),
    ("ginete_serpe.webp",           ("pdf", 11, 9), "1q", None, 0.14),
    ("revoada_serpes.webp",         ("pdf", 14, 7), "3q", None, 0.14),
    ("kallyanach_ceifador.webp",    ("pdf", 11, 9), "1q", (1.15, 0.82, 0.82), 0.14),

    # === ED 12 ===
    ("acucena_kally.webp",          ("pdf", 12, 4), "1q", None, 0.12),
    ("acucena_arcanista.webp",      ("pdf", 12, 4), "1q", (1.05, 0.88, 1.18), 0.12),
    ("kallyagrai_acido_sup.webp",   ("pdf", 12, 5), "1q", None, 0.12),
    ("opala.webp",                  ("pdf", 12, 6), "2q", None, 0.14),
    ("violeta.webp",                ("pdf", 12, 7), "pj", None, 0.14),
    ("acucena_allihanna.webp",      ("pdf", 12, 8), "pj", None, 0.14),
    ("cavaleiro_kally.webp",        ("pdf", 20, 2), "1q", (0.90, 0.85, 0.95), 0.14),

    # === ED 13 ===
    ("kallyagrai_luz.webp",         ("pdf", 13, 2), "1q", None, 0.12),
    ("kallyagrai_trevas.webp",      ("pdf", 13, 3), "1q", None, 0.12),
    ("horda_kallyagrai_trevas.webp",("pdf", 13, 3), "6q", (1.10, 0.82, 1.15), 0.12),
    ("xendarezzi.webp",             ("pdf", 13, 4), "1q", None, 0.14),
    ("alzeras.webp",                ("pdf", 13, 5), "1q", None, 0.10),
    ("mojosarindi.webp",            ("pdf", 13, 6), "3q", None, 0.14),
    ("golem_bronze.webp",           ("pdf", 15, 17),"2q", (1.18, 0.96, 0.72), 0.14),

    # === ED 14 ===
    ("hassaram_kazirim.webp",       ("pdf", 14, 4), "1q", None, 0.14),
    ("capanga_elite.webp",          ("pdf", 14, 5), "1q", (0.92, 0.90, 1.05), 0.14),
    ("lorde_seyrus.webp",           ("pdf", 14, 6), "1q", None, 0.14),
    ("khaltass.webp",               ("pdf", 16, 6), "1q", None, 0.14),
    ("lorde_zayrrenn.webp",         ("pdf", 14, 6), "1q", (1.15, 0.85, 0.85), 0.14),
    ("serpe_fogo.webp",             ("pdf", 14, 7), "2q", None, 0.14),
    ("teluris.webp",                ("pdf", 14, 8), "1q", None, 0.14),
    ("amazona_pedra.webp",          ("pdf", 14, 8), "1q", (0.80, 0.82, 0.86), 0.14),
    ("sir_daran_jamak.webp",        ("pdf", 15, 17),"1q", None, 0.14),

    # === ED 15 ===
    ("dragao_bicefalo.webp",        ("pdf", 15, 7), "3q", None, 0.10),
    ("necrodraco_galvanizado.webp", ("pdf", 15, 8), "2q", None, 0.14),
    ("ullgrivizztan.webp",          ("pdf", 15, 16),"3q", None, 0.14),
    ("golem_kallyagrai.webp",       ("pdf", 15, 7), "2q", (0.82, 0.95, 1.18), 0.10),
    ("kallyagrai_eletricidade.webp",("pdf", 15, 16),"1q", (0.85, 1.05, 1.20), 0.14),
    ("horda_kallyagrai_eletr.webp", ("pdf", 15, 16),"2q", (0.80, 1.00, 1.25), 0.14),
    ("akennaris.webp",              ("pdf", 7, 6),  "1q", (1.20, 0.78, 0.95), 0.14),
    ("alastor_vert.webp",           ("pdf", 13, 5), "1q", (1.05, 0.82, 1.18), 0.10),

    # === ED 16 ===
    ("sckhar_dragao_rei.webp",      ("pdf", 16, 1), "6q", None, 0.12),
    ("sckhar_humanoide.webp",       ("pdf", 16, 7), "1q", None, 0.14),
    ("zannis.webp",                 ("pdf", 16, 4), "1q", None, 0.14),
    ("vorgorr.webp",                ("pdf", 16, 8), "1q", None, 0.14),
    ("mestre_assassino.webp",       ("pdf", 16, 4), "1q", (0.82, 0.85, 0.95), 0.14),
    ("bando_mestres_assassinos.webp",("pdf", 16, 4),"2q", (0.88, 0.80, 0.95), 0.14),

    # === ED 17 ===
    ("pelotao_gigantes_gelo.webp",  ("pdf", 17, 2), "6q", None, 0.14),
    ("simulacro_edauros.webp",      ("pdf", 17, 4), "1q", None, 0.10),
    ("vitruvio.webp",               ("pdf", 17, 5), "pj", None, 0.14),
    ("verme_gelo_larva.webp",       ("pdf", 17, 7), "3q", None, 0.12),
    ("dragao_veneravel_gelo.webp",  ("pdf", 17, 8), "3q", None, 0.14),
    ("lyuba.webp",                  ("pdf", 17, 9), "3q", None, 0.14),
    ("manada_minotauros.webp",      ("pdf", 4, 2),  "6q", (0.95, 1.02, 1.12), 0.10),
    ("tannara.webp",                ("pdf", 3, 5),  "pj", None, 0.14),
    ("alto_clerigo_kally.webp",     ("pdf", 7, 6),  "1q", (1.22, 0.82, 0.78), 0.14),
    ("dracomante_superior.webp",    ("pdf", 13, 4), "1q", (1.15, 0.82, 0.95), 0.14),

    # === ED 18 ===
    ("benthos.webp",                ("pdf", 18, 10),"6q", None, 0.14),
    ("hydora.webp",                 ("pdf", 18, 9), "6q", None, 0.14),
    ("dragao_veneravel_ruina.webp", ("pdf", 18, 5), "3q", None, 0.14),
    ("dragao_veneravel_recifes.webp",("pdf", 18, 10),"3q",(0.85, 1.12, 1.05), 0.14),
    ("cardume_mega_selakos.webp",   ("pdf", 18, 8), "6q", None, 0.14),
    ("lauss.webp",                  ("pdf", 14, 5), "pj", (0.85, 1.02, 1.12), 0.14),
    ("colosso_supremo.webp",        ("pdf", 5, 6),  "6q", (1.10, 0.86, 0.82), 0.08),
    ("soldado_superior.webp",       ("pdf", 5, 3),  "1q", (1.12, 0.88, 0.88), 0.10),

    # === ED 19 ===
    ("koivus.webp",                 ("pdf", 19, 4), "1q", None, 0.14),
    ("zadbblein.webp",              ("pdf", 19, 5), "6q", None, 0.14),
    ("verme_pantano.webp",          ("pdf", 19, 6), "3q", None, 0.14),
    ("bando_vermes_pantano.webp",   ("pdf", 19, 6), "6q", (0.90, 1.08, 0.88), 0.14),
    ("razzakham.webp",              ("pdf", 19, 6), "3q", (1.15, 0.85, 0.85), 0.14),
    ("saragi_dokuzawa.webp",        ("pdf", 19, 7), "1q", None, 0.14),
    ("mzzileyn.webp",               ("pdf", 19, 9), "6q", None, 0.14),
    ("horda_lacedons.webp",         ("pdf", 19, 10),"6q", (0.85, 1.05, 0.92), 0.14),

    # === ED 20 ===
    ("edauros.webp",                ("pdf", 20, 2), "3q", None, 0.14),
    ("beluhga_gelo.webp",           ("pdf", 20, 6), "6q", None, 0.14),
    ("beluhga_voz_kally.webp",      ("pdf", 20, 6), "1q", (1.25, 0.72, 0.88), 0.14),
    ("beluhga_gelo_luz.webp",       ("pdf", 20, 1), "6q", None, 0.12),
]

HAZARD_TOKENS = [
    ("hazard_esgotos.webp",     (24, 52, 34),  (10, 24, 14),  (140, 225, 110), "hazard"),
    ("hazard_torre.webp",       (68, 32, 24),  (28, 12, 10),  (245, 175, 85),  "hazard"),
    ("hazard_recursos.webp",    (28, 56, 78),  (12, 24, 38),  (155, 225, 255), "ice"),
    ("hazard_avalanche.webp",   (36, 70, 96),  (14, 28, 44),  (210, 242, 255), "ice"),
    ("hazard_ermos.webp",       (26, 48, 72),  (10, 22, 34),  (165, 215, 250), "ice"),
    ("hazard_ceus.webp",        (38, 60, 98),  (16, 26, 48),  (240, 215, 140), "hazard"),
    ("hazard_deslizamento.webp",(72, 52, 36),  (32, 22, 14),  (220, 175, 120), "hazard"),
    ("hazard_tempestade.webp",  (20, 48, 78),  (8, 20, 36),   (125, 215, 255), "wave"),
    ("hazard_tyros.webp",       (86, 30, 26),  (38, 12, 10),  (255, 155, 85),  "fire"),
    ("hazard_thenarallan.webp", (94, 42, 20),  (42, 16, 8),   (255, 185, 90),  "fire"),
    ("hazard_incendio.webp",    (112, 34, 18), (48, 12, 6),   (255, 175, 60),  "fire"),
    ("hazard_museu.webp",       (76, 48, 86),  (32, 18, 38),  (245, 205, 115), "crown"),
    ("hazard_presentes.webp",   (96, 62, 22),  (42, 24, 8),   (255, 220, 115), "crown"),
    ("hazard_subaquatica.webp", (14, 46, 72),  (6, 18, 34),   (95, 220, 245),  "wave"),
    ("hazard_vagalhao.webp",    (58, 30, 68),  (24, 10, 30),  (235, 130, 220), "skull"),
]

def build_tokens():
    count = 0
    for out_name, spec, fkey, tint, tb in TOKEN_SPECS:
        src = pdf_img(spec[1], spec[2]) if spec[0] == "pdf" else os.path.join(DRIVE_RAW, spec[1])
        make_circular_token(src, out_name, frame_key=fkey, tint=tint, top_bias=tb)
        count += 1
    for out_name, bg1, bg2, acc, shp in HAZARD_TOKENS:
        make_emblem_token(out_name, bg1, bg2, acc, shape=shp, frame_key="1q")
        count += 1
    print(f"Built {count} tokens stamped with official T20 frames.")


# ---------------------------------------------------------------------------
# 3. HANDOUTS (.webp)
# ---------------------------------------------------------------------------
def build_handouts():
    items = [
        ("01_carta_1.webp",          f"{DRIVE_RAW}/handouts/01_carta_1.png"),
        ("01_carta_2.webp",          f"{DRIVE_RAW}/handouts/01_carta_2.png"),
        ("01_carta_3.webp",          f"{DRIVE_RAW}/handouts/01_carta_3.png"),
        ("01_carta_4.webp",          f"{DRIVE_RAW}/handouts/01_carta_4.png"),
        ("02_jogo_da_concha.webp",   pdf_img(2, 3)),
        ("02_vila_abandonada.webp",  f"{DRIVE_RAW}/handouts/02_vila_abandonada.png"),
        ("02_mapa_mao_safira.webp",  f"{DRIVE_RAW}/handouts/02_mapa_mao_safira.webp"),
        ("03_carta_cerise.webp",     f"{DRIVE_RAW}/handouts/03_carta_cerise.png"),
        ("15_carta_edauros_1.webp",  pdf_img(15, 10)),
        ("15_carta_edauros_2.webp",  pdf_img(15, 11)),
        ("15_carta_edauros_3.webp",  pdf_img(15, 12)),
        ("15_carta_edauros_4.webp",  pdf_img(15, 13)),
        ("15_carta_edauros_5.webp",  pdf_img(15, 14)),
        ("15_carta_edauros_6.webp",  pdf_img(15, 15)),
        ("20_hexalepide.webp",       pdf_img(20, 8)),
    ]
    for out_name, src in items:
        im = Image.open(src).convert("RGB")
        im.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
        im.save(f"{HANDOUTS_OUT}/{out_name}", "WEBP", quality=84, method=3)
    print(f"Built {len(items)} handouts.")


# ---------------------------------------------------------------------------
# 4. MAPS (.webp) + SCALED FOUNDRY WALLS & LIGHTS
# ---------------------------------------------------------------------------
def save_map_webp(im, out_name, max_dim=1800, quality=78):
    im = im.convert("RGB")
    ow, oh = im.size
    scale = 1.0
    if max(ow, oh) > max_dim:
        scale = max_dim / float(max(ow, oh))
        nw, nh = int(round(ow * scale)), int(round(oh * scale))
        im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    else:
        nw, nh = ow, oh
    im.save(f"{MAPS_OUT}/{out_name}", "WEBP", quality=quality, method=3)
    return nw, nh, ow, oh, scale


def scale_foundry_json(fj, target_w, target_h):
    """Escala walls, lights e grid de um Scene JSON do Foundry para a nova resolução .webp."""
    orig_w = fj.get("width") or target_w
    orig_h = fj.get("height") or target_h
    sx = target_w / float(orig_w)
    sy = target_h / float(orig_h)
    orig_grid = fj.get("grid", 100)
    if isinstance(orig_grid, dict):
        gsize = orig_grid.get("size", 100)
    else:
        gsize = orig_grid or 100
    new_grid = max(50, int(round(gsize * sx)))

    walls = []
    for w in fj.get("walls", []):
        nw = dict(w)
        c = nw.get("c", [0, 0, 0, 0])
        nw["c"] = [int(round(c[0]*sx)), int(round(c[1]*sy)), int(round(c[2]*sx)), int(round(c[3]*sy))]
        walls.append(nw)

    lights = []
    for l in fj.get("lights", []):
        nl = dict(l)
        nl["x"] = int(round((nl.get("x", 0)) * sx))
        nl["y"] = int(round((nl.get("y", 0)) * sy))
        lights.append(nl)

    return {"grid_size": new_grid, "walls": walls, "lights": lights}


def pick_best_zip_image(zip_path, prefer_words):
    with zipfile.ZipFile(zip_path) as zf:
        imgs = [n for n in zf.namelist() if not n.endswith("/") and "__MACOSX" not in n and n.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
        # Exclude tiny assets/cutouts/roofs
        maps = [n for n in imgs if not any(x in n.lower() for x in ("/assets/", "/cutout/", "roof", "boat.png", "wall_", "pit_"))]
        if not maps:
            maps = imgs
        def score(name):
            low = name.lower()
            s = 0
            if "nogrid" in low or "no_grid" in low: s += 50
            for i, pw in enumerate(prefer_words):
                if pw.lower() in low:
                    s += 30 - i * 3
            if "day" in low or "lit" in low or "base" in low: s += 5
            return s
        best = max(maps, key=score)
        # Also check if a FoundryVTT JSON exists in the zip
        vtts = [n for n in zf.namelist() if n.lower().endswith(".json") and "foundry" in n.lower() and "__MACOSX" not in n]
        fj = None
        if vtts:
            # Prefer exterior if multiple
            vpick = sorted(vtts, key=lambda x: (0 if "exterior" in x.lower() else 1, x))[0]
            try:
                fj = json.loads(zf.read(vpick).decode("utf-8"))
            except Exception:
                fj = None
        from io import BytesIO
        im = Image.open(BytesIO(zf.read(best)))
        return im, best, fj


def build_maps():
    adv01 = json.load(open(f"{SCRATCH}/foundry_json/adv01.json"))["items"][0]
    adv02 = json.load(open(f"{SCRATCH}/foundry_json/adv02.json"))["items"][0]
    prisma_fj = next(s for s in adv01["scenes"] if "Prisma" in s["name"])
    pub_fj = json.load(open(f"{DRIVE_RAW}/foundry/03_pub.json"))
    cellar_fj = json.load(open(f"{DRIVE_RAW}/foundry/03_pub_cellar.json"))
    hollow_fj = json.load(open(f"{DRIVE_RAW}/foundry/03_creepy_hollow.json"))

    meta = []

    def add_direct(adv, scene_name, out_name, src_path, grid_cols=None, fj=None, max_dim=1800):
        im = Image.open(src_path)
        nw, nh, ow, oh, sc = save_map_webp(im, out_name, max_dim=max_dim)
        entry = {
            "adv": adv, "name": scene_name, "file": out_name,
            "width": nw, "height": nh, "grid_size": max(50, int(round(nw / grid_cols))) if grid_cols else 100,
            "walls": [], "lights": [],
        }
        if fj:
            scaled = scale_foundry_json(fj, nw, nh)
            entry["grid_size"] = scaled["grid_size"]
            entry["walls"] = scaled["walls"]
            entry["lights"] = scaled["lights"]
        meta.append(entry)

    def add_zip(adv, scene_name, out_name, zip_rel, prefer_words, grid_cols=30, use_vtt=True, max_dim=1800):
        zp = f"{DRIVE_RAW}/{zip_rel}"
        im, picked, fj = pick_best_zip_image(zp, prefer_words)
        nw, nh, ow, oh, sc = save_map_webp(im, out_name, max_dim=max_dim)
        # Detect WxH grid from filename e.g. _30x45
        m = re.search(r"(\d{2})x(\d{2})", picked)
        gsize = max(50, int(round(nw / int(m.group(1))))) if m else max(50, int(round(nw / grid_cols)))
        entry = {
            "adv": adv, "name": scene_name, "file": out_name,
            "width": nw, "height": nh, "grid_size": gsize,
            "walls": [], "lights": [], "source": picked,
        }
        if use_vtt and fj:
            scaled = scale_foundry_json(fj, nw, nh)
            entry["grid_size"] = scaled["grid_size"]
            entry["walls"] = scaled["walls"]
            entry["lights"] = scaled["lights"]
        meta.append(entry)

    # --- ADV 01: Inverno Inesperado ---
    add_direct(1, "01.1 — Selentine: Galpão de Orendir",         "01_selentine_galpao.webp",   f"{DRIVE_RAW}/maps/01_selentine_galpao_terreo.webp", grid_cols=24)
    add_direct(1, "01.2 — Taverna Prisma Prudente (Paredes/Luz)", "01_prisma_prudente.webp",    f"{DRIVE_RAW}/maps/01_prisma_prudente.webp",         fj=prisma_fj)
    add_direct(1, "01.3 — P1C3 Perigo Pegajoso (Esgotos)",        "01_esgoto_oficial.webp",     f"{DRIVE_RAW}/maps/01_esgoto_oficial.webp",          grid_cols=24)
    add_direct(1, "01.4 — P2C3 Emboscada na Neve",                "01_estrada_neve.webp",       f"{DRIVE_RAW}/maps/01_estrada_neve_oficial.webp",    grid_cols=24)
    add_direct(1, "01.5 — P4C1 Torre de Zaldrin",                 "01_torre_zaldrin.webp",      f"{DRIVE_RAW}/maps/01_torre_oficial.webp",           grid_cols=24)

    # --- ADV 02: Uma Chama na Escarcha ---
    add_direct(2, "02.1 — P1C3 Floresta Gelada",                  "02_floresta_gelada.webp",    f"{DRIVE_RAW}/maps/02_p1c3_floresta.webp",           grid_cols=22)
    add_direct(2, "02.2 — P2C2 Tundra Álgida",                    "02_tundra_algida.webp",      f"{DRIVE_RAW}/maps/02_p2c2_tundra.webp",             grid_cols=22)
    add_direct(2, "02.3 — Caverna de Thalassa (Oficial)",         "02_caverna_oficial.webp",    f"{DRIVE_RAW}/maps/02_caverna_oficial.webp",         grid_cols=16)
    add_direct(2, "02.4 — Aldeia Congelada",                      "02_aldeia_congelada.webp",   f"{DRIVE_RAW}/maps/02_vila_congelada.jpg",           grid_cols=24)

    # --- ADV 03: Maldição Álgida ---
    add_direct(3, "03.1 — Vila dos Pequenos (Visão Geral)",       "03_vila_pequenos.webp",      f"{DRIVE_RAW}/maps/03_vila_pequenos.png",            grid_cols=30)
    add_direct(3, "03.2 — Estalagem dos Pequenos (Paredes/Luz)",  "03_pub_pequenos.webp",       f"{DRIVE_RAW}/maps/03_pub_snow.jpg",                 fj=pub_fj)
    add_direct(3, "03.3 — Porão da Estalagem (Paredes/Luz)",      "03_pub_porao.webp",          f"{DRIVE_RAW}/maps/03_pub_cellar_snow.jpg",          fj=cellar_fj)
    add_direct(3, "03.4 — Ermos Gelados (Paredes/Luz)",           "03_ermos_gelados.webp",      f"{DRIVE_RAW}/maps/03_ermos_creepy_hollow.jpg",      fj=hollow_fj)
    add_direct(3, "03.5 — Covil Congelado dos Kobolds",           "03_covil_kobolds.webp",      f"{DRIVE_RAW}/maps/03_covil_kobolds_frozen.jpg",     grid_cols=30)

    # --- ADV 04: Resposta Fria ---
    add_direct(4, "04.1 — Vila de Vardugg",                       "04_vardugg.webp",            f"{DRIVE_RAW}/maps/04_vardugg.jpg",                  grid_cols=22)
    add_direct(4, "04.2 — Acampamento da Manada (Oficial)",       "04_acampamento_oficial.webp",f"{DRIVE_RAW}/maps/04_acampamento_oficial.jpg",      grid_cols=22)
    add_direct(4, "04.3 — Clareira dos Zumbis",                   "04_clareira_zumbis.webp",    f"{DRIVE_RAW}/maps/04_clareira_zumbis.jpg",          grid_cols=22)
    add_direct(4, "04.4 — Montanha da Serpe Branca (Oficial)",    "04_montanha_oficial.webp",   f"{DRIVE_RAW}/maps/04_montanha_oficial.jpg",         grid_cols=22)
    add_direct(4, "04.5 — Tundra do Retorno (Oficial)",           "04_tundra_oficial.webp",     f"{DRIVE_RAW}/maps/04_tundra_oficial.jpg",           grid_cols=22)

    # --- ADV 05: Víbora Enjaulada ---
    add_zip(5, "05.1 — Túneis e Mina de Villent",                 "05_mina_villent.webp",       "zips/05_mina.zip",             ["base", "lit"])
    add_zip(5, "05.2 — Fortaleza Purista em Ruínas",              "05_fortaleza_purista.webp",  "zips/05_fortaleza_ruinas.zip", ["forest", "day"])

    # --- ADV 06: Promessas Sopradas na Brisa ---
    add_zip(6, "06.1 — Carruagem Aérea (Paredes/Luz)",            "06_carruagem_aerea.webp",    "zips/06_skybreaker.zip",       ["exterior", "day"], use_vtt=True)
    add_zip(6, "06.2 — Pátio do Castelo Monteclaro",              "06_castelo_monteclaro.webp", "zips/06_patio_castelo_01.zip", ["day"])
    add_zip(6, "06.3 — Garganta do Troll",                        "06_garganta_troll.webp",     "zips/06_ponte_montanha.zip",   ["mists", "snow", "day"])

    # --- ADV 07: Sombra do Deus Dragão (OFFICIAL PDF MAP!) ---
    add_direct(7, "07.1 — Covil dos Cultistas (Oficial — Jogadores)","07_covil_cultistas_jog.webp", pdf_img(7, 8),  grid_cols=24)
    add_direct(7, "07.2 — Covil dos Cultistas (Oficial — Mestre)",   "07_covil_cultistas_gm.webp",  pdf_img(7, 9),  grid_cols=24)
    add_zip(7, "07.3 — Câmara Profunda do Covil",                 "07_camara_covil.webp",       "zips/07_covil_dragao.zip",     ["hoard", "frost"])

    # --- ADV 08: Águas Turvas ---
    add_zip(8, "08.1 — O Tritão Sorridente (Navio Fluvial)",      "08_tritao_sorridente.webp",  "zips/08_barco.zip",            ["lvl1", "deck", "water", "day"])

    # --- ADV 09: O Último Sorriso ---
    add_zip(9, "09.1 — Porto de Fross",                           "09_porto_fross.webp",        "zips/09_porto.zip",            ["day", "breakwater"])
    add_zip(9, "09.2 — Taverna e Submundo de Fross",              "09_taverna_fross.webp",      "zips/09_taverna.zip",          ["night", "day"])

    # --- ADV 10: Castelo Escarlate ---
    add_zip(10, "10.1 — Pátio do Castelo Escarlate (Tyros)",      "10_castelo_escarlate.webp",  "zips/10_patio_castelo_02.zip", ["day", "snow"])
    add_zip(10, "10.2 — Interior e Estúdio do Castelo",           "10_estudio_castelo.webp",    "zips/10_masmorra_castelo.zip", ["base", "lit"])

    # --- ADV 11: Bruma Ardente ---
    add_zip(11, "11.1 — Ruas de Thenarallan",                     "11_thenarallan.webp",        "zips/11_cidade.zip",           ["raid", "day"])
    add_zip(11, "11.2 — Templo e Altar em Thenarallan",           "11_templo_thenarallan.webp", "zips/11_templo_altar.zip",     ["blastedlands", "desert"])

    # --- ADV 12: A Casa Oculta ---
    add_zip(12, "12.1 — A Casa Oculta (Paredes/Luz)",             "12_casa_oculta.webp",        "zips/12_cabana_floresta.zip",  ["forest", "day"], use_vtt=True)
    add_zip(12, "12.2 — Plantações de Treckod em Chamas",         "12_pomar_treckod.webp",      "zips/12_estrada_fazenda.zip",  ["day", "caravans"])

    # --- ADV 13: Ninho Cálido ---
    add_zip(13, "13.1 — Covil de Mojo'sarindi",                   "13_covil_mojosarindi.webp",  "zips/13_caverna_ninho.zip",    ["devilscave", "desert"])
    add_zip(13, "13.2 — Torre Estelar de Xendarezzi",             "13_torre_xendarezzi.webp",   "zips/13_torre_estrela.zip",    ["starlit", "desert"])

    # --- ADV 14: Contos de Durtras ---
    add_zip(14, "14.1 — Shizarad e Museu de Durtras",             "14_museu_durtras.webp",      "zips/14_palacio.zip",          ["day", "plaza"])
    add_zip(14, "14.2 — Arena de Durtras",                        "14_arena_durtras.webp",      "zips/14_arena.zip",            ["magefight", "day"])

    # --- ADV 15: Fortaleza Sanguinária (OFFICIAL PDF MAPS!) ---
    add_direct(15, "15.1 — Subsolo do Forte Curanthor (Oficial)",     "15_subsolo_curanthor.webp",  pdf_img(15, 5), grid_cols=16)
    add_direct(15, "15.2 — Laboratório de Alastor Vert (Oficial)",    "15_laboratorio_alastor.webp",pdf_img(15, 9), grid_cols=16)
    add_zip(15, "15.3 — Túneis Vulcânicos das Sanguinárias",          "15_tuneis_sanguinarias.webp","zips/15_tunnel_lava.zip",      ["lava", "energy"])

    # --- ADV 16: Coroa de Fogo ---
    add_zip(16, "16.1 — Covil e Trono de Sckhar (Ghallystrix)",   "16_trono_sckhar.webp",       "zips/16_covil_lava.zip",       ["horde", "magicglow"])
    add_zip(16, "16.2 — Grande Templo de Sckhar",                 "16_templo_sckhar.webp",      "zips/16_templo.zip",           ["blastedlands", "desert"])

    # --- ADV 17: O Rei, A Rainha e O Intruso ---
    add_zip(17, "17.1 — Cavernas de Thalassa nas Uivantes",       "17_cavernas_uivantes.webp",  "zips/17_caverna_gelo.zip",     ["crystal", "day"])

    # --- ADV 18: Das Nuvens Para o Mar ---
    add_zip(18, "18.1 — Templo nas Nuvens (Hydora)",              "18_templo_nuvens.webp",      "zips/18_templo_nuvens.zip",    ["day", "city"])
    add_zip(18, "18.2 — Embarcação Subaquática (Alkeram)",        "18_jornada_subaquatica.webp","zips/18_barco_mergulho.zip",   ["oceandepths", "inside"])
    add_zip(18, "18.3 — Santuário dos Mares (Benthos)",           "18_santuario_benthos.webp",  "zips/18_templo_aguas.zip",     ["darkwater", "stormy"])

    # --- ADV 19: As Trevas Jazem Além da Floresta ---
    add_zip(19, "19.1 — Santuário da Floresta (Zadbblein)",       "19_santuario_zadbblein.webp","zips/19_santuario_floresta.zip",["lit", "30x35"])
    add_zip(19, "19.2 — Floresta Sombria e Pântano (Paredes/Luz)","19_pantano_mzzileyn.webp",   "zips/19_pantano.zip",          ["cursedpool", "night"], use_vtt=True)

    # --- ADV 20: Duelo de Dragões ---
    add_zip(20, "20.1 — Palácio de Gelo de Beluhga",              "20_palacio_beluhga.webp",    "zips/20_caverna_cristal.zip",  ["crystal", "water"])
    add_zip(20, "20.2 — Arena Final: Duelo de Dragões",           "20_arena_duelo_dragoes.webp","zips/20_buraco_dragao.zip",    ["pool", "blastedland"])

    json.dump(meta, open(f"{SCRATCH}/maps_meta.json", "w"), ensure_ascii=False, indent=2)
    walled = sum(1 for m in meta if m["walls"])
    print(f"Built {len(meta)} tactical maps ({walled} with Foundry walls & lights!).")


# ---------------------------------------------------------------------------
# 5. CRISP 128x128 RPG ICONS FOR ALL ITEMS, WEAPONS, DISHES, POISONS, POWERS
# ---------------------------------------------------------------------------
def make_icon(out_name, bg1, bg2, accent, kind="sword"):
    sz = 128
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 255))
    px = im.load()
    for y in range(sz):
        for x in range(sz):
            t = min(1.0, math.hypot(x - 64, y - 64) / 86.0)
            px[x, y] = (
                int(bg1[0] * (1 - t) + bg2[0] * t),
                int(bg1[1] * (1 - t) + bg2[1] * t),
                int(bg1[2] * (1 - t) + bg2[2] * t),
                255,
            )
    d = ImageDraw.Draw(im)
    d.rectangle((2, 2, sz-3, sz-3), outline=(*accent, 220), width=3)
    d.rectangle((7, 7, sz-8, sz-8), outline=(*accent, 90), width=1)
    c = 64
    hi = (min(255, accent[0]+55), min(255, accent[1]+55), min(255, accent[2]+55), 255)
    if kind == "sword":
        d.line((28, 100, 98, 30), fill=hi, width=8)
        d.line((32, 96, 94, 34), fill=(255, 252, 240, 255), width=3)
        d.line((36, 72, 56, 92), fill=(*accent, 255), width=7)
        d.ellipse((20, 96, 36, 112), fill=(*accent, 255))
    elif kind == "spear":
        d.line((22, 106, 96, 32), fill=(180, 140, 90, 255), width=6)
        d.polygon([(104, 24), (82, 34), (94, 46)], fill=hi, outline=(255, 250, 235, 255))
    elif kind == "gun":
        d.polygon([(26, 76), (86, 48), (102, 54), (44, 86)], fill=hi, outline=(255, 245, 220, 255))
        d.line((26, 78, 38, 102), fill=(165, 110, 65, 255), width=9)
        d.line((88, 50, 108, 40), fill=(255, 235, 160, 255), width=4)
    elif kind == "katar":
        d.polygon([(104, 24), (54, 58), (70, 74)], fill=hi, outline=(255, 250, 235, 255))
        d.line((46, 62, 66, 82), fill=(*accent, 255), width=6)
        d.line((30, 82, 50, 102), fill=(*accent, 255), width=5)
        d.line((32, 82, 52, 62), fill=(*accent, 255), width=4)
        d.line((48, 98, 68, 78), fill=(*accent, 255), width=4)
    elif kind == "cloak":
        d.polygon([(64, 22), (96, 46), (104, 104), (24, 104), (32, 46)], fill=(*accent, 215), outline=hi)
        d.arc((44, 22, 84, 52), 0, 180, fill=(255, 235, 180, 255), width=4)
    elif kind == "crown":
        pts = [(24, 90), (24, 46), (44, 66), (64, 34), (84, 66), (104, 46), (104, 90)]
        d.polygon(pts, fill=(*accent, 230), outline=hi)
        d.ellipse((59, 68, 69, 78), fill=(255, 90, 90, 255))
    elif kind == "scepter":
        d.line((30, 104, 84, 48), fill=(*accent, 255), width=7)
        d.ellipse((72, 24, 106, 58), fill=hi, outline=(255, 255, 255, 255), width=2)
    elif kind == "artifact":
        pts = [(64, 18), (104, 50), (90, 102), (38, 102), (24, 50)]
        d.polygon(pts, fill=(*accent, 210), outline=(255, 250, 220, 255))
        d.polygon([(64, 34), (86, 56), (76, 88), (52, 88), (42, 56)], fill=hi)
    elif kind == "potion":
        d.rectangle((54, 22, 74, 44), fill=(215, 215, 225, 255))
        d.ellipse((32, 42, 96, 106), fill=(*accent, 230), outline=hi, width=3)
        d.arc((42, 52, 78, 88), 200, 300, fill=(255, 255, 255, 210), width=3)
    elif kind == "bomb":
        d.ellipse((32, 44, 96, 108), fill=(48, 52, 60, 255), outline=(*accent, 235), width=3)
        d.line((68, 44, 88, 22), fill=(220, 185, 110, 255), width=4)
        d.ellipse((84, 16, 98, 30), fill=(255, 220, 110, 255))
    elif kind == "food":
        d.ellipse((22, 52, 106, 98), fill=(*accent, 230), outline=hi, width=3)
        d.arc((36, 36, 92, 74), 180, 360, fill=(255, 240, 200, 255), width=4)
    elif kind == "material":
        pts = [(64, 22), (102, 46), (92, 96), (36, 96), (26, 46)]
        d.polygon(pts, fill=(*accent, 220), outline=hi)
        d.line((64, 22, 64, 96), fill=(255, 255, 255, 180), width=2)
        d.line((26, 46, 102, 46), fill=(255, 255, 255, 160), width=2)
    elif kind == "power":
        for i in range(8):
            ang = math.radians(i * 45)
            r = 44 if i % 2 == 0 else 22
            x, y = c + math.cos(ang)*r, c + math.sin(ang)*r
            if i == 0: pts = [(x, y)]
            else: pts.append((x, y))
        d.polygon(pts, fill=(*accent, 230), outline=(255, 252, 230, 255))
    elif kind == "ally":
        d.ellipse((44, 24, 84, 64), fill=hi, outline=(255, 250, 230, 255), width=2)
        d.chord((24, 62, 104, 124), 180, 360, fill=(*accent, 230), outline=hi, width=2)
    else:
        d.ellipse((28, 28, 100, 100), fill=(*accent, 220), outline=hi, width=3)
    im.save(f"{ICONS_OUT}/{out_name}", "WEBP", quality=86, method=3)

ICON_SPECS = [
    ("casaco_braseiro.webp",      (92, 34, 20),  (34, 12, 8),   (245, 145, 70),  "cloak"),
    ("vidro_selentino.webp",      (28, 72, 104), (10, 28, 46),  (165, 232, 255), "material"),
    ("bolo_linhaca.webp",         (92, 62, 28),  (38, 24, 10),  (245, 195, 110), "food"),
    ("espada_enigma.webp",        (28, 56, 98),  (10, 20, 42),  (135, 205, 255), "sword"),
    ("cetro_poder_usurpado.webp", (82, 24, 52),  (32, 8, 22),   (235, 125, 215), "scepter"),
    ("pentalepide.webp",          (88, 36, 96),  (32, 12, 42),  (255, 195, 105), "artifact"),
    ("lanca_guerreiro_dragao.webp",(96, 26, 24), (36, 10, 10),  (255, 130, 85),  "spear"),
    ("pistola_punhal.webp",       (76, 52, 32),  (28, 18, 12),  (230, 185, 120), "gun"),
    ("katar.webp",                (68, 36, 36),  (24, 12, 14),  (225, 165, 140), "katar"),
    ("cozido_serpe.webp",         (56, 76, 30),  (22, 32, 12),  (185, 225, 110), "food"),
    ("licor_lagrimas.webp",       (86, 28, 46),  (34, 10, 18),  (235, 115, 155), "potion"),
    ("treckodimm.webp",           (104, 62, 24), (42, 24, 8),   (255, 195, 90),  "food"),
    ("melhoria_guarda.webp",      (48, 66, 92),  (18, 26, 38),  (175, 210, 245), "power"),
    ("melhoria_tesoura.webp",     (96, 26, 28),  (38, 10, 12),  (250, 120, 120), "power"),
    ("bomba_fumaca.webp",         (52, 54, 64),  (20, 22, 28),  (195, 200, 215), "bomb"),
    ("pedaco_lingua.webp",        (44, 78, 42),  (16, 32, 16),  (145, 230, 135), "material"),
    ("veneno_batraquio.webp",     (36, 82, 44),  (12, 34, 16),  (125, 240, 125), "potion"),
    ("peconha_flamejante.webp",   (108, 38, 16), (44, 14, 6),   (255, 150, 65),  "potion"),
    ("coroa_serpes.webp",         (96, 68, 22),  (40, 26, 8),   (255, 215, 95),  "crown"),
    ("metodo_zaratt.webp",        (104, 34, 24), (42, 12, 10),  (255, 180, 95),  "power"),
    ("arpao.webp",                (24, 66, 94),  (10, 26, 40),  (145, 220, 250), "spear"),
    ("soro_supremo.webp",         (92, 22, 48),  (36, 8, 20),   (255, 110, 175), "potion"),
    ("quitina_razza.webp",        (68, 34, 72),  (26, 12, 30),  (210, 145, 235), "material"),
    ("hexalepide.webp",           (24, 68, 112), (10, 24, 52),  (255, 225, 125), "artifact"),
    ("parceiro_aliado.webp",      (32, 68, 96),  (12, 26, 42),  (170, 220, 255), "ally"),
    ("habilidade_hibrida.webp",   (64, 52, 88),  (24, 18, 38),  (210, 185, 255), "power"),
]

def build_icons():
    for args in ICON_SPECS:
        make_icon(*args)
    print(f"Built {len(ICON_SPECS)} item/power icons.")


if __name__ == "__main__":
    build_covers()
    build_tokens()
    build_handouts()
    build_maps()
    build_icons()
    print("ALL ASSETS BUILT SUCCESSFULLY!")
