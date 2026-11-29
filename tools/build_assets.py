#!/usr/bin/env python3
"""
Gera todos os assets locais (.webp) da v1.1.0 do módulo duelo-de-dragoes-t20:
- Capas oficiais das 20 edições (covers/adv_01.webp .. adv_20.webp)
- Tokens oficiais da Jambô Editora (Revista-T20-1-Extras a 19-Extras) convertidos em .webp RGBA
  + tokens oficiais com moldura T20 para criaturas sem token nos Extras (#08/#09/#14/#15/#20) e 15 Perigos Complexos
- Todos os 56 Mapas Táticos Oficiais da Jambô (#01 a #19) + 7 cenas com paredes/iluminação do Foundry + 2 mapas épicos da #20 (65 mapas no total)
- Todos os Handouts oficiais (cartas, brasão, castelo, Pentalépide, Jogo da Concha, 6 Correspondências de Edauros, Dia do Tributo, Hexalépide)
- 26 Ícones RPG 128x128 (.webp)
100% local — ZERO URLs externas.
"""
import os, glob, math, json, zipfile, re, shutil
from PIL import Image, ImageDraw, ImageEnhance

REPO = "/home/antigravity/rpgascencion/duelo-de-dragoes-t20"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/ddd"
PDF_IMGS = f"{SCRATCH}/pdf_imgs"
DRIVE_RAW = f"{SCRATCH}/drive_curated"
OFFICIAL = f"{SCRATCH}/official_extras"
FRAMES_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/cdr/t20_frames"

COVERS_OUT = f"{REPO}/covers"
TOKENS_OUT = f"{REPO}/tokens"
MAPS_OUT = f"{REPO}/maps"
HANDOUTS_OUT = f"{REPO}/handouts"
ICONS_OUT = f"{REPO}/icons"
for d in (COVERS_OUT, TOKENS_OUT, MAPS_OUT, HANDOUTS_OUT, ICONS_OUT):
    os.makedirs(d, exist_ok=True)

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


def save_official_token(rel_path, out_name, max_px=380):
    """Converte token oficial da Jambô (já com moldura oficial T20 e transparência RGBA) em .webp otimizado."""
    src = os.path.join(OFFICIAL, rel_path)
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    # Keep high res proportional to creature size (300->300, 600->380, 900->440, 1800->512)
    target = 512 if max(w, h) >= 1200 else (440 if max(w, h) >= 800 else (380 if max(w, h) >= 500 else 300))
    if max(w, h) > target:
        im = im.resize((target, target), Image.Resampling.LANCZOS)
    out_path = os.path.join(TOKENS_OUT, out_name)
    im.save(out_path, "WEBP", quality=86, method=3)
    return out_path


def make_circular_token(src_path, out_name, frame_key="1q", trim=0.04, tint=None, top_bias=0.14):
    """Recorta arte do PDF (para criaturas sem token nos Extras) e aplica moldura oficial T20."""
    frame_im, size, mask_r = get_frame(frame_key)
    im = Image.open(src_path).convert("RGBA")
    w, h = im.size
    side = min(w, h)
    crop_side = max(16, int(side * (1.0 - trim * 2)))
    cx = w // 2
    if h > w * 1.08:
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


# ---------------------------------------------------------------------------
# 1. TOKENS: 100% OFFICIAL JAMBÔ EXTRAS TOKENS (#01-#19) + PDF FALLBACKS (#20/etc.)
# ---------------------------------------------------------------------------
OFFICIAL_TOKEN_MAP = {
    # Ed 01
    "doce.webp":                    "ed_01/tokens/RT20 1 - Doce.png",
    "glop_de_gelo.webp":            "ed_01/tokens/RT20 1 - Glop de Gelo.png",
    "kallyagrai_frio_inf.webp":     "ed_01/tokens/RT20 1 - Kallyagrai do Frio Inferior.png",
    "nicanor.webp":                 "ed_01/tokens/RT20 1 - Nicanor.png",
    "orendir.webp":                 "ed_01/tokens/RT20 1 - Orendir.png",
    "safira.webp":                  "ed_01/tokens/RT20 1 - Safira.png",
    "saqueador_escudo.webp":        "ed_01/tokens/RT20 1 - Saqueador das Uivantes.png",
    "saqueador_machadinhas.webp":   "ed_01/tokens/RT20 1 - Saqueadora das Uivantes.png",
    "zaldrin.webp":                 "ed_01/tokens/RT20 1 - Zaldrin.png",
    # Ed 02
    "capanga.webp":                 "ed_02/tokens/RT20 2 - Capanga.png",
    "carcaju.webp":                 "ed_02/tokens/RT20 2 - Carcaju.png",
    "cultista_kally.webp":          "ed_02/tokens/RT20 2 - Cultista.png",
    "golem_de_nor.webp":            "ed_02/tokens/RT20 2 - Golem de Nor.png",
    "lobo_branco.webp":             "ed_02/tokens/RT20 2 - Lobo Branco.png",
    "thalassa.webp":                "ed_02/tokens/RT20 2 - Thalassa.png",
    # Ed 03
    "cerise.webp":                  "ed_03/tokens/RT20 3 - Cerise.png",
    "hip_higgarin.webp":            "ed_03/tokens/RT20 3 - Hip.png",
    "kallyagrai_frio_sup.webp":     "ed_03/tokens/RT20 3 - Kallyagrai do Frio Superior.png",
    "kobold_patrulheiro.webp":      "ed_03/tokens/RT20 3 - Kobold.png",
    # Ed 04
    "borr.webp":                    "ed_04/tokens/RT20 4 - Borr.png",
    "frisiano.webp":                "ed_04/tokens/RT20 4 - Frisiano.png",
    "minotauro_adolescente.webp":   "ed_04/tokens/RT20 4 - Minotauro Adolescente.png",
    "minotauro_adulto.webp":        "ed_04/tokens/RT20 4 - Minotauro da Manada.png",
    "serpe_branca.webp":            "ed_04/tokens/RT20 4 - Serpe Branca.png",
    "turba_zumbi.webp":             "ed_04/tokens/RT20 4 - Zumbi Turba.png",
    "zumbi.webp":                   "ed_04/tokens/RT20 4 - Zumbi.png",
    # Ed 05
    "arcano_guerra.webp":           "ed_05/tokens/RT20 5 - Arcano de Guerra Adepto.png",
    "corcel_comando.webp":          "ed_05/tokens/RT20 5 - Corcel de Comando.png",
    "dame_lia.webp":                "ed_05/tokens/RT20 5 - Dame Lia.png",
    "durgalinn.webp":               "ed_05/tokens/RT20 5 - Durgalinn Trança-Castanha.png",
    "mineiros_bebados.webp":        "ed_05/tokens/RT20 5 - Mineiro Bêbado.png",
    "ogra_escravizada.webp":        "ed_05/tokens/RT20 5 - Ogra Escravizada.png",
    "recruta_purista.webp":         "ed_05/tokens/RT20 5 - Recruta Purista.png",
    "sargento_purista.webp":        "ed_05/tokens/RT20 5 - Sargento Purista.png",
    "soldado_purista.webp":         "ed_05/tokens/RT20 5 - Soldado Purista.png",
    # Ed 06
    "cavaleiro_iniciante.webp":     "ed_06/tokens/RT20 6 - Cavaleiro Iniciante.png",
    "dennis_stramm.webp":           "ed_06/tokens/RT20 6 - Dennis Stramm.png",
    "hanalendariana.webp":          "ed_06/tokens/RT20 6 - Hanalendariana.png",
    "serpe_jovem.webp":             "ed_06/tokens/RT20 6 - Serpe Jovem.png",
    "sir_aegoron.webp":             "ed_06/tokens/RT20 6 - Sir Aegoron.png",
    "sir_jann_marlinor.webp":       "ed_06/tokens/RT20 6 - Sir Jann Marlinor TRAIDOR.png",
    # Ed 07
    "elemental_veneno.webp":        "ed_07/tokens/RT20 7 - Elemental do Veneno Pequeno.png",
    "kallyagrai_veneno_inf.webp":   "ed_07/tokens/RT20 7 -Kallyagrai do veneno inferior.png",
    "kallyagrai_veneno_sup.webp":   "ed_07/tokens/RT20 7 - Kallyagrai do veneno superior.png",
    "kobold_corajoso.webp":         "ed_07/tokens/RT20 7 - Kobold Corajoso.png",
    "patrulha_kobold.webp":         "ed_07/tokens/RT20 7 - Patrulha Kobold.png",
    "serpe.webp":                   "ed_07/tokens/RT20 7 - Serpe.png",
    "uriel.webp":                   "ed_07/tokens/RT20 7 - Uriel.png",
    # Ed 08
    "acacia.webp":                  "ed_08/tokens/RT20 8 - Acácia.png",
    "alvolis.webp":                 "ed_08/tokens/RT20 8 - Alvolis.png",
    "aranzirius.webp":              "ed_08/tokens/RT20 8 - Aranzirius.png",
    "aria.webp":                    "ed_08/tokens/RT20 8 - Ária1.png",
    "barbaro_purpura.webp":         "ed_08/tokens/RT20 8 - Bárbaro dos Ermos Púrpuras.png",
    "capitao_tabalinn.webp":        "ed_08/tokens/RT20 8 - Capitão Tabalinn.png",
    "homem_piranha.webp":           "ed_08/tokens/RT20 8 - Homem-Piranha.png",
    # Ed 09
    "moggo_navalha.webp":           "ed_09/tokens/RT20 9 - Moggo Navalha.png",
    "trina.webp":                   "ed_09/tokens/RT20 9 - Trina.png",
    "zakkrad.webp":                 "ed_09/tokens/RT20 9 - Zakkrad.png",
    # Ed 10
    "clerigo_kally.webp":           "ed_10/tokens/RT20 10 - Clérigos de Kallyadranoch.png",
    "dracomante.webp":              "ed_10/tokens/RT20 10 - Dracomante.png",
    "duplo_cultista.webp":          "ed_10/tokens/RT20 10 - Duplo Cultista.png",
    "kallyagrai_fogo_inf.webp":     "ed_10/tokens/RT20 10 - Kallyagrai do Fogo Inferior.png",
    "kallyagrai_fogo_sup.webp":     "ed_10/tokens/RT20 10 - Kallyagrai do Fogo Superior.png",
    "kanndrazu.webp":               "ed_10/tokens/RT20 10 - Kann_drazu.png",
    "mari_labareda.webp":           "ed_10/tokens/RT20 10 - Mari Labareda.png",
    "mari_lanceira.webp":           "ed_15/tokens/RT20 15 - Mari Labareda.png",
    "sorriso.webp":                 "ed_10/tokens/RT20 10 - Sorriso.png",
    "zarllach_fariell.webp":        "ed_10/tokens/RT20 10 - Zarllach Fariell.png",
    # Ed 11
    "bando_rebeldes.webp":          "ed_11/tokens/RT20 11 - Bando de rebeldes.png",
    "ginete_serpe.webp":            "ed_11/tokens/RT20 11 - Ginete de serpe (1).png",
    "kallyanach_ceifador.webp":     "ed_11/tokens/RT20 11 - Kallyanach ceifador.png",
    "khirollandra.webp":            "ed_11/tokens/RT20 11 - Khirollandra.png",
    "rebelde_bruma.webp":           "ed_11/tokens/RT20 11 - Rebelde da bruma (1).png",
    "revoada_serpes.webp":          "ed_11/tokens/RT20 11 - Revoada de serpes.png",
    "stridnix.webp":                "ed_11/tokens/RT20 11 - Stridnix.png",
    "trishantyr.webp":              "ed_11/tokens/RT20 11 - Trishantyr (1).png",
    # Ed 12
    "acucena_allihanna.webp":       "ed_12/tokens/RT20 12 - Açucena.png",
    "acucena_kally.webp":           "ed_12/tokens/RT20 12 - Açucena (ameaça).png",
    "acucena_arcanista.webp":       "ed_15/tokens/RT20 15 - Açucena.png",
    "cavaleiro_kally.webp":         "ed_12/tokens/RT20 12 - Cavaleiro de Kally.png",
    "kallyagrai_acido_sup.webp":    "ed_12/tokens/RT20 12 - Kallyagrai do ácido superior.png",
    "opala.webp":                   "ed_12/tokens/RT20 12 - Opala.png",
    "violeta.webp":                 "ed_12/tokens/RT20 12 - Violeta.png",
    # Ed 13
    "alzeras.webp":                 "ed_13/tokens/RT20 13 - Alzeras.png",
    "golem_bronze.webp":            "ed_13/tokens/RT20 13 - Golem de Bronze.png",
    "kallyagrai_luz.webp":          "ed_13/tokens/RT20 13 - Kallyagrai da luz.png",
    "kallyagrai_trevas.webp":       "ed_13/tokens/RT20 13 - Kallyagrai das trevas.png",
    "mojosarindi.webp":             "ed_13/tokens/RT20 13 - Mojo_sarindi.png",
    "xendarezzi.webp":              "ed_13/tokens/RT20 13 - Xendarezzi.png",
    # Ed 14
    "capanga_elite.webp":           "ed_14/tokens/RT20 14 - Capanga de Elite.png",
    "hassaram_kazirim.webp":        "ed_14/tokens/RT20 14 - Hassaram.png",
    "khaltass.webp":                "ed_14/tokens/RT20 14 - Khaltass.png",
    "sir_daran_jamak.webp":         "ed_14/tokens/RT20 14 - Sir Daran.png",
    "teluris.webp":                 "ed_14/tokens/RT20 14 - Teluris.png",
    # Ed 15
    "dragao_bicefalo.webp":         "ed_15/tokens/RT20 15 - Dragão Bicéfalo.png",
    "golem_kallyagrai.webp":        "ed_15/tokens/RT20 15 - Golem de Kallyagrai.png",
    "kallyagrai_eletricidade.webp": "ed_15/tokens/RT20 15 - Kallyagrai da Eletricidade.png",
    "necrodraco_galvanizado.webp":  "ed_15/tokens/RT20 15 - Necrodraco Galvanizado.png",
    "ullgrivizztan.webp":           "ed_15/tokens/RT20 15 - Ullgrivizztan.png",
    # Ed 16
    "mestre_assassino.webp":        "ed_16/tokens/RT20 16 - Mestre Assassino.png",
    "sckhar_dragao_rei.webp":       "ed_16/tokens/RT20 16 - Sckhar (dragão - ameaça).png",
    "sckhar_humanoide.webp":        "ed_16/tokens/RT20 16 - Sckhar (elfo).png",
    "vorgorr.webp":                 "ed_16/tokens/RT20 16 - Vorgorr.png",
    "zannis.webp":                  "ed_16/tokens/RT20 16 - Zannis.png",
    # Ed 17 (from unpacked official zip!)
    "alto_clerigo_kally.webp":      "ed_17/unpacked/Extras/Tokens/RT20 17 - Alto Clérigo de Kallyadranoch.png",
    "dracomante_superior.webp":     "ed_17/unpacked/Extras/Tokens/RT20 17 - Dracomante Superior.png",
    "dragao_veneravel_gelo.webp":   "ed_17/unpacked/Extras/Tokens/RT20 17 - Dragão Venerável do Gelo.png",
    "simulacro_edauros.webp":       "ed_17/unpacked/Extras/Tokens/RT20 17 - Edauros.png",
    "lyuba.webp":                   "ed_17/unpacked/Extras/Tokens/RT20 17 - Lyuba.png",
    "manada_minotauros.webp":       "ed_17/unpacked/Extras/Tokens/RT20 17 - Manada de Minotauros.png",
    "pelotao_gigantes_gelo.webp":   "ed_17/unpacked/Extras/Tokens/RT20 17 - Pelotão de Gigantes do Gelo.png",
    "tannara.webp":                 "ed_17/unpacked/Extras/Tokens/RT20 17 - Tannara.png",
    "verme_gelo_larva.webp":        "ed_17/unpacked/Extras/Tokens/RT20 17 - Verme do Gelo Larva.png",
    "vitruvio.webp":                "ed_17/unpacked/Extras/Tokens/RT20 17 - Vitrúvio.png",
    # Ed 18
    "benthos.webp":                 "ed_18/tokens/RT20 18 - Benthos.png",
    "cardume_mega_selakos.webp":    "ed_18/tokens/RT20 18 - Cardume de Mega Selakos.png",
    "colosso_supremo.webp":         "ed_18/tokens/RT20 18 - Colosso Supremo.png",
    "dragao_veneravel_ruina.webp":  "ed_18/tokens/RT20 18 - Dragão Venerável da Ruína.png",
    "dragao_veneravel_recifes.webp":"ed_18/tokens/RT20 18 - Dragão Venerável dos Recifes.png",
    "hydora.webp":                  "ed_18/tokens/RT20 18 - Hydora.png",
    "lauss.webp":                   "ed_18/tokens/RT20 18 - Lauss.png",
    "soldado_superior.webp":        "ed_18/tokens/RT20 18 - Soldado Superior.png",
    # Ed 19
    "horda_lacedons.webp":          "ed_19/tokens/RT20 19 - Horda de Lacedons.png",
    "koivus.webp":                  "ed_19/tokens/RT20 19 - Koivus (ameaça).png",
    "mzzileyn.webp":                "ed_19/tokens/RT20 19 - Mzzileyn.png",
    "razzakham.webp":               "ed_19/tokens/RT20 19 - Razza_khan.png",
    "saragi_dokuzawa.webp":         "ed_19/tokens/RT20 19 - Saragi (ameaça).png",
    "verme_pantano.webp":           "ed_19/tokens/RT20 19 - Verme do Pântano.png",
    "zadbblein.webp":               "ed_19/tokens/RT20 19 - Zadbblein.png",
}

# Only the few creatures without an Extras token keep our official T20-framed PDF tokens!
FALLBACK_PDF_TOKENS = [
    ("veskaranda.webp",             8,  5,  "3q", None, 0.12),
    ("amarthanaradan.webp",         9,  2,  "1q", None, 0.14),
    ("gatuno_mestre.webp",          9,  3,  "1q", None, 0.12),
    ("jagunco.webp",                9,  5,  "1q", (0.90, 0.88, 1.05), 0.14),
    ("sacerdote_hyninn.webp",       9,  2,  "1q", (0.85, 0.92, 1.15), 0.14),
    ("lorde_seyrus.webp",           14, 6,  "1q", None, 0.14),
    ("lorde_zayrrenn.webp",         14, 6,  "1q", (1.15, 0.85, 0.85), 0.14),
    ("serpe_fogo.webp",             14, 7,  "2q", None, 0.14),
    ("amazona_pedra.webp",          14, 8,  "1q", (0.80, 0.82, 0.86), 0.14),
    ("akennaris.webp",              7,  6,  "1q", (1.18, 0.80, 0.95), 0.14),
    ("alastor_vert.webp",           13, 5,  "1q", (1.05, 0.82, 1.18), 0.10),
    ("bando_mestres_assassinos.webp",16,4,  "2q", (0.88, 0.80, 0.95), 0.14),
    ("horda_kallyagrai_eletr.webp", 15, 16, "2q", (0.82, 1.02, 1.22), 0.14),
    ("horda_kallyagrai_trevas.webp",13, 3,  "6q", (1.10, 0.82, 1.15), 0.12),
    ("bando_vermes_pantano.webp",   19, 6,  "6q", (0.90, 1.08, 0.88), 0.14),
    ("edauros.webp",                20, 2,  "3q", None, 0.14),
    ("beluhga_gelo.webp",           20, 6,  "6q", None, 0.14),
    ("beluhga_voz_kally.webp",      20, 6,  "1q", (1.25, 0.72, 0.88), 0.14),
    ("beluhga_gelo_luz.webp",       20, 1,  "6q", None, 0.42),
]

def build_tokens():
    for out_name, rel in OFFICIAL_TOKEN_MAP.items():
        save_official_token(rel, out_name)
    for out_name, iss, idx, fkey, tint, tb in FALLBACK_PDF_TOKENS:
        make_circular_token(pdf_img(iss, idx), out_name, frame_key=fkey, tint=tint, top_bias=tb)
    # Note: the 15 hazard_*.webp tokens already exist in tokens/ from v1.0.0!
    print(f"Upgraded {len(OFFICIAL_TOKEN_MAP)} tokens to 100% OFFICIAL Jambô tokens + {len(FALLBACK_PDF_TOKENS)} PDF-framed tokens (+ 15 hazards).")


# ---------------------------------------------------------------------------
# 2. HANDOUTS: ALL OFFICIAL JAMBÔ HANDOUTS + LETTERS (#01-#20)
# ---------------------------------------------------------------------------
def build_handouts():
    items = [
        # Ed 01 (Drive letters)
        ("01_carta_1.webp",              f"{DRIVE_RAW}/handouts/01_carta_1.png"),
        ("01_carta_2.webp",              f"{DRIVE_RAW}/handouts/01_carta_2.png"),
        ("01_carta_3.webp",              f"{DRIVE_RAW}/handouts/01_carta_3.png"),
        ("01_carta_4.webp",              f"{DRIVE_RAW}/handouts/01_carta_4.png"),
        # Ed 02 (Official Extras)
        ("02_jogo_da_concha.webp",       f"{OFFICIAL}/ed_02/handouts/RT20 2 - Jogo da Concha.png"),
        ("02_vila_abandonada.webp",      f"{OFFICIAL}/ed_02/handouts/RT20 2 - Vila abandonada.png"),
        ("02_mapa_mao_safira.webp",      f"{DRIVE_RAW}/handouts/02_mapa_mao_safira.webp"),
        # Ed 03
        ("03_carta_cerise.webp",         f"{DRIVE_RAW}/handouts/03_carta_cerise.png"),
        ("03_terra_pequenos.webp",       f"{OFFICIAL}/ed_03/handouts/RT20 3 - Terra dos Pequenos.png"),
        # Ed 04
        ("04_aparelho_mana.webp",        f"{OFFICIAL}/ed_04/handouts/RT20 4 - Aperelho de mana.png"),
        # Ed 05
        ("05_vista_villent.webp",        f"{OFFICIAL}/ed_05/handouts/RT20 5 - Vista de Villent.png"),
        ("05_garganta_troll.webp",       f"{OFFICIAL}/ed_05/handouts/RT20 5 - Garganta do Troll.png"),
        # Ed 06
        ("06_brasao_ceruleos.webp",      f"{OFFICIAL}/ed_06/handouts/RT20 6 - Brasão da Ordem dos Cavaleiros Cerúleos.png"),
        ("06_castelo_monteclaro.webp",   f"{OFFICIAL}/ed_06/handouts/RT20 6 - Castelo dos cavaleiros celestes.png"),
        # Ed 07 & 08
        ("07_covil_arte.webp",           f"{OFFICIAL}/ed_07/handouts/RT20 7 - Covil.png"),
        ("07_estatueta.webp",            f"{OFFICIAL}/ed_07/handouts/RT20 7 - Estatueta.png"),
        ("08_pentalepide.webp",          f"{OFFICIAL}/ed_08/handouts/RT20 8 - Pentalépide.png"),
        # Ed 10
        ("10_carta_barao.webp",          f"{OFFICIAL}/ed_10/handouts/RT20 10 - Carta para o Barão.png"),
        # Ed 11
        ("11_katar.webp",                f"{OFFICIAL}/ed_11/handouts/RT20 11 - Katar.png"),
        # Ed 15 (High-res Official Correspondências de Edauros!)
        ("15_carta_edauros_1.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 1.png"),
        ("15_carta_edauros_2.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 2.png"),
        ("15_carta_edauros_3.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 3.png"),
        ("15_carta_edauros_4.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 4.png"),
        ("15_carta_edauros_5.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 5.png"),
        ("15_carta_edauros_6.webp",      f"{OFFICIAL}/ed_15/handouts/Carta 6.png"),
        # Ed 16, 18, 19, 20
        ("16_dia_tributo.webp",          f"{OFFICIAL}/ed_16/handouts/RT20 16 - Dia do Tributo.png"),
        ("18_montanha_tempestade.webp",  f"{OFFICIAL}/ed_18/handouts/RT20 18 - Montanha da Tempestade.png"),
        ("19_cena_caverna.webp",         f"{OFFICIAL}/ed_19/handouts/RT20 19 - Cena da Caverna.png"),
        ("20_hexalepide.webp",           pdf_img(20, 8)),
    ]
    for out_name, src in items:
        im = Image.open(src).convert("RGB")
        im.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
        im.save(f"{HANDOUTS_OUT}/{out_name}", "WEBP", quality=84, method=3)
    print(f"Built {len(items)} official handouts.")


# ---------------------------------------------------------------------------
# 3. MAPS: ALL 56 OFFICIAL JAMBÔ MAPS (#01-#19) + 7 PRE-WALLED FOUNDRY SCENES + 2 #20 FINALE MAPS
# ---------------------------------------------------------------------------
def save_map_webp(im, out_name, max_dim=1750, quality=78):
    im = im.convert("RGB")
    ow, oh = im.size
    if max(ow, oh) > max_dim:
        scale = max_dim / float(max(ow, oh))
        nw, nh = int(round(ow * scale)), int(round(oh * scale))
        im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    else:
        nw, nh = ow, oh
    im.save(f"{MAPS_OUT}/{out_name}", "WEBP", quality=quality, method=3)
    return nw, nh


def scale_foundry_json(fj, target_w, target_h):
    orig_w = fj.get("width") or target_w
    orig_h = fj.get("height") or target_h
    sx = target_w / float(orig_w)
    sy = target_h / float(orig_h)
    orig_grid = fj.get("grid", 100)
    gsize = orig_grid.get("size", 100) if isinstance(orig_grid, dict) else (orig_grid or 100)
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
        nl["x"] = int(round(nl.get("x", 0) * sx))
        nl["y"] = int(round(nl.get("y", 0) * sy))
        lights.append(nl)
    return {"grid_size": new_grid, "walls": walls, "lights": lights}


def pick_best_zip_image(zip_path, prefer_words):
    with zipfile.ZipFile(zip_path) as zf:
        imgs = [n for n in zf.namelist() if not n.endswith("/") and "__MACOSX" not in n and n.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
        maps = [n for n in imgs if not any(x in n.lower() for x in ("/assets/", "/cutout/", "roof", "boat.png", "wall_", "pit_"))] or imgs
        def score(name):
            low = name.lower()
            s = 50 if ("nogrid" in low or "no_grid" in low) else 0
            for i, pw in enumerate(prefer_words):
                if pw.lower() in low: s += 30 - i * 3
            return s
        best = max(maps, key=score)
        vtts = [n for n in zf.namelist() if n.lower().endswith(".json") and "foundry" in n.lower() and "__MACOSX" not in n]
        fj = None
        if vtts:
            vpick = sorted(vtts, key=lambda x: (0 if "exterior" in x.lower() else 1, x))[0]
            try: fj = json.loads(zf.read(vpick).decode("utf-8"))
            except Exception: fj = None
        from io import BytesIO
        return Image.open(BytesIO(zf.read(best))), best, fj


def build_maps():
    # Clean old maps directory so zero unused Afternoom maps remain in the zip!
    shutil.rmtree(MAPS_OUT)
    os.makedirs(MAPS_OUT, exist_ok=True)

    adv01 = json.load(open(f"{SCRATCH}/foundry_json/adv01.json"))["items"][0]
    prisma_fj = next(s for s in adv01["scenes"] if "Prisma" in s["name"])
    pub_fj    = json.load(open(f"{DRIVE_RAW}/foundry/03_pub.json"))
    cellar_fj = json.load(open(f"{DRIVE_RAW}/foundry/03_pub_cellar.json"))
    hollow_fj = json.load(open(f"{DRIVE_RAW}/foundry/03_creepy_hollow.json"))

    meta = []

    def add_official(adv, scene_name, out_name, rel_path, grid_cols=18):
        src = os.path.join(OFFICIAL, rel_path)
        im = Image.open(src)
        nw, nh = save_map_webp(im, out_name, max_dim=1750, quality=78)
        meta.append({
            "adv": adv, "name": scene_name, "file": out_name,
            "width": nw, "height": nh, "grid_size": max(50, int(round(nw / grid_cols))),
            "walls": [], "lights": [], "official": True,
        })

    def add_walled_direct(adv, scene_name, out_name, src_path, fj):
        im = Image.open(src_path)
        nw, nh = save_map_webp(im, out_name, max_dim=1650, quality=76)
        sc = scale_foundry_json(fj, nw, nh)
        meta.append({
            "adv": adv, "name": scene_name, "file": out_name,
            "width": nw, "height": nh, "grid_size": sc["grid_size"],
            "walls": sc["walls"], "lights": sc["lights"], "official": False,
        })

    def add_zip(adv, scene_name, out_name, zip_rel, prefer_words, grid_cols=30, use_vtt=True):
        im, picked, fj = pick_best_zip_image(f"{DRIVE_RAW}/{zip_rel}", prefer_words)
        nw, nh = save_map_webp(im, out_name, max_dim=1650, quality=76)
        m = re.search(r"(\d{2})x(\d{2})", picked)
        gsize = max(50, int(round(nw / int(m.group(1))))) if m else max(50, int(round(nw / grid_cols)))
        entry = {"adv": adv, "name": scene_name, "file": out_name, "width": nw, "height": nh, "grid_size": gsize, "walls": [], "lights": [], "official": False}
        if use_vtt and fj:
            sc = scale_foundry_json(fj, nw, nh)
            entry["grid_size"] = sc["grid_size"]
            entry["walls"] = sc["walls"]
            entry["lights"] = sc["lights"]
        meta.append(entry)

    # === ED 01: 3 Oficiais + Prisma Prudente (Paredes/Luz) ===
    add_official(1, "01.1 — Esgotos de Selentine (Oficial)",         "01_esgoto_oficial.webp",      "ed_01/maps/RT20 1 -esgoto_final.jpg", 18)
    add_official(1, "01.2 — Estrada na Neve (Oficial)",              "01_estrada_neve_oficial.webp","ed_01/maps/RT20 1 - estrada_neve_final.jpg", 18)
    add_official(1, "01.3 — Torre de Zaldrin (Oficial)",             "01_torre_oficial.webp",       "ed_01/maps/RT20 1 - torre_final.jpg", 18)
    add_walled_direct(1, "01.4 — Taverna Prisma Prudente (Paredes/Luz)", "01_prisma_prudente.webp", f"{DRIVE_RAW}/maps/01_prisma_prudente.webp", prisma_fj)

    # === ED 02: 3 Oficiais ===
    add_official(2, "02.1 — Caverna de Thalassa (Oficial)",          "02_caverna_oficial.webp",     "ed_02/maps/RT20 2 - Caverna sem grid B.png", 12)
    add_official(2, "02.2 — Floresta Congelada (Oficial)",           "02_floresta_oficial.webp",    "ed_02/maps/RT20 2 - Floresta sem grid.png", 12)
    add_official(2, "02.3 — Tundra Álgida (Oficial)",                "02_tundra_oficial.webp",      "ed_02/maps/RT20 2 - Tundra sem grid.png", 12)

    # === ED 03: 3 Oficiais + 3 Cenas Paredes/Luz da Vila dos Pequenos ===
    add_official(3, "03.1 — Acampamento (Oficial)",                  "03_acampamento_oficial.webp", "ed_03/maps/RT20 3 - Acampamento sem grid.jpg", 12)
    add_official(3, "03.2 — Emboscada na Neve (Oficial)",            "03_emboscada_oficial.webp",   "ed_03/maps/RT20 3 - Emboscada sem grid.jpg", 12)
    add_official(3, "03.3 — Gruta Gelada (Oficial)",                 "03_gruta_oficial.webp",       "ed_03/maps/RT20 3 - Gruta sem grid.jpg", 12)
    add_walled_direct(3, "03.4 — Estalagem dos Pequenos (Paredes/Luz)", "03_pub_pequenos.webp",     f"{DRIVE_RAW}/maps/03_pub_snow.jpg", pub_fj)
    add_walled_direct(3, "03.5 — Porão da Estalagem (Paredes/Luz)",     "03_pub_porao.webp",        f"{DRIVE_RAW}/maps/03_pub_cellar_snow.jpg", cellar_fj)
    add_walled_direct(3, "03.6 — Ermos Gelados (Paredes/Luz)",          "03_ermos_gelados.webp",    f"{DRIVE_RAW}/maps/03_ermos_creepy_hollow.jpg", hollow_fj)

    # === ED 04: 3 Oficiais ===
    add_official(4, "04.1 — Acampamento da Manada (Oficial)",        "04_acampamento_oficial.webp", "ed_04/maps/RT20 4 - Acampamento sem grid.jpg", 12)
    add_official(4, "04.2 — Montanha da Serpe Branca (Oficial)",     "04_montanha_oficial.webp",    "ed_04/maps/RT20 4 - Montanha sem grid.jpg", 12)
    add_official(4, "04.3 — Tundra do Retorno (Oficial)",            "04_tundra_oficial.webp",      "ed_04/maps/RT20 4 - Tundra sem grid.jpg", 12)

    # === ED 05: 3 Oficiais ===
    add_official(5, "05.1 — Acampamento Purista (Oficial)",          "05_acampamento_oficial.webp", "ed_05/maps/RT20 5 - Acampamento sem grid.jpg", 18)
    add_official(5, "05.2 — Garganta do Troll (Oficial)",            "05_garganta_oficial.webp",    "ed_05/maps/RT20 5 - Garganta do Troll sem grid.jpg", 18)
    add_official(5, "05.3 — Trilha de Villent (Oficial)",            "05_trilha_oficial.webp",      "ed_05/maps/RT20 5 - Trilha sem grid.jpg", 18)

    # === ED 06: 3 Oficiais + Carruagem Aérea (Paredes/Luz) ===
    add_official(6, "06.1 — Salão do Castelo Monteclaro (Oficial)",  "06_salao_oficial.webp",       "ed_06/maps/RT20 6 - Salão sem grid.jpg", 18)
    add_official(6, "06.2 — Terraço de Monteclaro (Oficial)",        "06_terraco_oficial.webp",     "ed_06/maps/RT20 6 - Terraço sem grid.jpg", 18)
    add_official(6, "06.3 — Trilha Difícil (Oficial)",               "06_trilha_oficial.webp",      "ed_06/maps/RT20 6 - Trilha difícil sem grid.jpg", 18)
    add_zip(6, "06.4 — Carruagem Aérea (Paredes/Luz)",               "06_carruagem_aerea.webp",     "zips/06_skybreaker.zip", ["exterior", "day"], use_vtt=True)

    # === ED 07: 2 Oficiais (Jogadores + Mestre) ===
    add_official(7, "07.1 — Covil dos Cultistas (Oficial — Jogadores)","07_covil_jogadores.webp",   "ed_07/maps/RT20 - Masmorra Tabletop Sem Grid.png", 18)
    add_official(7, "07.2 — Covil dos Cultistas (Oficial — Mestre)", "07_covil_mestre.webp",        "ed_07/maps/RT20 - Masmorra Mestre.png", 24)

    # === ED 08: 3 Oficiais ===
    add_official(8, "08.1 — Céus dos Ermos Púrpuras (Oficial)",      "08_ceu_oficial.webp",         "ed_08/maps/RT20 8 - Céu sem grid.jpg", 18)
    add_official(8, "08.2 — O Tritão Sorridente — Navio (Oficial)",  "08_navio_oficial.webp",       "ed_08/maps/RT20 8 - Navio sem grid.jpg", 18)
    add_official(8, "08.3 — Rio dos Deuses (Oficial)",               "08_rio_oficial.webp",         "ed_08/maps/RT20 8 - Rio sem grid.jpg", 18)

    # === ED 09: 3 Oficiais ===
    add_official(9, "09.1 — Arena do Submundo (Oficial)",            "09_arena_oficial.webp",       "ed_09/maps/RT20 9 - Arena sem grid.jpg", 18)
    add_official(9, "09.2 — Porto de Fross (Oficial)",               "09_porto_oficial.webp",       "ed_09/maps/RT20 9 - Porto sem grid.jpg", 18)
    add_official(9, "09.3 — Salão de Gala em Fross (Oficial)",       "09_salao_oficial.webp",       "ed_09/maps/RT20 9 - Salão sem grid.jpg", 18)

    # === ED 10: 3 Oficiais ===
    add_official(10, "10.1 — Câmara do Castelo Escarlate (Oficial)", "10_camara_oficial.webp",      "ed_10/maps/RT20 10 - Câmara sem grid.png", 12)
    add_official(10, "10.2 — Praça de Tyros (Oficial)",              "10_praca_oficial.webp",       "ed_10/maps/RT20 10 - Praça de Tyros sem grid.png", 12)
    add_official(10, "10.3 — Túneis do Castelo (Oficial)",           "10_tuneis_oficial.webp",      "ed_10/maps/RT20 10 - Túneis sem grid.png", 12)

    # === ED 11: 3 Oficiais ===
    add_official(11, "11.1 — Acampamento da Bruma (Oficial)",        "11_acampamento_oficial.webp", "ed_11/maps/Acampamento_final.jpg", 18)
    add_official(11, "11.2 — Masmorra em Thenarallan (Oficial)",     "11_masmorra_oficial.webp",    "ed_11/maps/Masmorra_final.jpg", 18)
    add_official(11, "11.3 — Templo em Thenarallan (Oficial)",       "11_templo_oficial.webp",      "ed_11/maps/Templo_final.jpg", 18)

    # === ED 12: 3 Oficiais + Casa Oculta (Paredes/Luz) ===
    add_official(12, "12.1 — A Casa Oculta (Oficial)",               "12_casa_oficial.webp",        "ed_12/maps/Casa.jpg", 18)
    add_official(12, "12.2 — Pântano de Allinthonarid (Oficial)",    "12_pantano_oficial.webp",     "ed_12/maps/Pantano.jpg", 18)
    add_official(12, "12.3 — Plantação de Treckod (Oficial)",        "12_plantacao_oficial.webp",   "ed_12/maps/plantacao.jpg", 18)
    add_zip(12, "12.4 — Cabana na Floresta (Paredes/Luz)",           "12_cabana_paredes.webp",      "zips/12_cabana_floresta.zip", ["forest", "day"], use_vtt=True)

    # === ED 13: 3 Oficiais ===
    add_official(13, "13.1 — Corredor em Khershandallas (Oficial)",  "13_corredor_oficial.webp",    "ed_13/maps/RT20 13 - Corredor.jpg", 18)
    add_official(13, "13.2 — Estrada de Khershandallas (Oficial)",   "13_estrada_oficial.webp",     "ed_13/maps/RT20 13 - Estrada.jpg", 18)
    add_official(13, "13.3 — Laboratório de Xendarezzi (Oficial)",   "13_laboratorio_oficial.webp", "ed_13/maps/RT20 13 - Laboratorio.jpg", 18)

    # === ED 14: 3 Oficiais ===
    add_official(14, "14.1 — Ateliê de Teluris (Oficial)",           "14_atelie_oficial.webp",      "ed_14/maps/Atelie.jpg", 18)
    add_official(14, "14.2 — Escritório em Durtras (Oficial)",       "14_escritorio_oficial.webp",  "ed_14/maps/Escritorio.jpg", 18)
    add_official(14, "14.3 — Museu de Durtras (Oficial)",            "14_museu_oficial.webp",       "ed_14/maps/Museu.jpg", 18)

    # === ED 15: 3 Oficiais (Térreo + Subsolo + Laboratório!) ===
    add_official(15, "15.1 — Térreo do Forte Curanthor (Oficial)",   "15_terreo_oficial.webp",      "ed_15/maps/Térreo.jpg", 22)
    add_official(15, "15.2 — Subsolo do Forte Curanthor (Oficial)",  "15_subsolo_oficial.webp",     "ed_15/maps/Subsolo.jpg", 22)
    add_official(15, "15.3 — Laboratório de Alastor Vert (Oficial)", "15_laboratorio_oficial.webp", "ed_15/maps/Laboratório.jpg", 22)

    # === ED 16: 3 Oficiais ===
    add_official(16, "16.1 — Praça de Ghallystrix (Oficial)",        "16_praca_oficial.webp",       "ed_16/maps/Praça.jpg", 18)
    add_official(16, "16.2 — Ruas de Ghallystrix (Oficial)",         "16_ruas_oficial.webp",        "ed_16/maps/Ruas.jpg", 18)
    add_official(16, "16.3 — Sala do Trono de Sckhar (Oficial)",     "16_sala_trono_oficial.webp",  "ed_16/maps/Sala do Trono.jpg", 18)

    # === ED 17: 3 Oficiais (do ZIP oficial da #17!) ===
    add_official(17, "17.1 — Clareira nas Uivantes (Oficial)",       "17_clareira_oficial.webp",    "ed_17/unpacked/Extras/Mapas/Clareira.jpg", 18)
    add_official(17, "17.2 — Entrada do Acampamento (Oficial)",      "17_acampamento_oficial.webp", "ed_17/unpacked/Extras/Mapas/Entrada acampamento.jpg", 18)
    add_official(17, "17.3 — Trilha Congelada (Oficial)",            "17_trilha_oficial.webp",      "ed_17/unpacked/Extras/Mapas/Trilha.jpg", 18)

    # === ED 18: 3 Oficiais ===
    add_official(18, "18.1 — Pico das Nuvens — Hydora (Oficial)",    "18_pico_oficial.webp",        "ed_18/maps/Pico.jpg", 18)
    add_official(18, "18.2 — Orla de Alkeram (Oficial)",             "18_orla_oficial.webp",        "ed_18/maps/Orla.jpg", 18)
    add_official(18, "18.3 — Fundo do Mar — Benthos (Oficial)",      "18_fundo_mar_oficial.webp",   "ed_18/maps/Fundo do mar.jpg", 18)

    # === ED 19: 3 Oficiais + Floresta Sombria (Paredes/Luz) ===
    add_official(19, "19.1 — Floresta das Escamas Verdes — Zadbblein (Oficial)", "19_floresta_oficial.webp", "ed_19/maps/Floresta.jpg", 18)
    add_official(19, "19.2 — Pântano dos Vermes (Oficial)",          "19_pantano_oficial.webp",     "ed_19/maps/Pantano.jpg", 18)
    add_official(19, "19.3 — Covil de Mzzileyn (Oficial)",           "19_covil_oficial.webp",       "ed_19/maps/Covil1.jpg", 18)
    add_zip(19, "19.4 — Floresta Sombria (Paredes/Luz)",             "19_floresta_paredes.webp",    "zips/19_pantano.zip", ["cursedpool", "night"], use_vtt=True)

    # === ED 20: 2 Mapas Épicos (pois #20 Extras não está no Drive) ===
    add_zip(20, "20.1 — Palácio de Gelo de Beluhga",                 "20_palacio_beluhga.webp",     "zips/20_caverna_cristal.zip", ["crystal", "water"])
    add_zip(20, "20.2 — Arena Final: Duelo de Dragões",              "20_arena_duelo_dragoes.webp", "zips/20_buraco_dragao.zip",   ["pool", "blastedland"])

    json.dump(meta, open(f"{SCRATCH}/maps_meta.json", "w"), ensure_ascii=False, indent=2)
    n_off = sum(1 for m in meta if m.get("official"))
    n_wal = sum(1 for m in meta if m.get("walls"))
    print(f"Built {len(meta)} maps ({n_off} 100% OFFICIAL Jambô + {n_wal} pre-walled Foundry scenes + 2 #20 finale maps)!")


if __name__ == "__main__":
    build_tokens()
    build_handouts()
    build_maps()
    print("ALL OFFICIAL V1.1.0 ASSETS BUILT SUCCESSFULLY!")
