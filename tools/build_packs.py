#!/usr/bin/env python3
"""
Compila todos os 5 compêndios LevelDB de Revista Tormenta20: Duelo de Dragões (#01–#20):
  1. packs/aventuras (Adventure)    — 20 Aventuras (#01 a #20) com importação nativa 1-clique
  2. packs/ameacas   (Actor)        — Todas as ameaças, NPCs, os 6 Dragões-Reis, Edauros + 15 Perigos Complexos
  3. packs/itens     (Item)         — 31 armas, equipamentos, artefatos, pratos, venenos, materiais, melhorias, poderes e parceiros
  4. packs/cenas     (Scene)        — 53 mapas táticos (#01 a #20), incluindo 7 cenas com paredes e iluminação do Foundry
  5. packs/diarios   (JournalEntry) — Diários importados + handouts ilustrados das cartas, Jogo da Concha e Correspondências de Edauros

Valida 100% dos caminhos locais (ZERO URLs externas, ZERO arquivos faltando).
"""
import os, sys, re, json, copy, hashlib, shutil, math, unicodedata

REPO = "/home/antigravity/rpgascencion/duelo-de-dragoes-t20"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/ddd"
MOD_PREFIX = "modules/duelo-de-dragoes-t20"

sys.path.insert(0, os.path.join(REPO, "tools"))
import ldb
from data_itens import ARMAS, EQUIPAMENTOS, ARTEFATOS, CONSUMIVEIS, PODERES_E_REGRAS
from data_hazards import HAZARDS
from data_ed11_overrides import ED11_UNIQUE_NPCS, STAT_OVERRIDES

ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

# Exact official titles & Patamar metadata for all 20 issues
ADVENTURES_INFO = [
    (1,  "Inverno Inesperado",              "Nível 1 · 1º Patamar · Selentine & Montanhas Uivantes", "#2c679c",
         "O início de <strong>Duelo de Dragões</strong>: a escolta de uma caravana de vidreiros em Selentine revela um inverno sobrenatural, ataques de kallyagrai do frio e a pesquisa de Zaldrin Grymnix."),
    (2,  "Uma Chama na Escarcha",           "Nível 2 · 1º Patamar · Ermos Congelados",               "#2f6fa3",
         "Os heróis enfrentam a nevasca para recolher recursos, encontram a sereia Thalassa, desvendam o Jogo da Concha e combatem os primeiros cultistas de Kallyadranoch e o Golem de Nor."),
    (3,  "Maldição Álgida",                 "Nível 3 · 1º Patamar · Terra dos Pequenos",             "#3477ab",
         "Na acolhedora Terra dos Pequenos, os aventureiros conhecem Hip Higgarin, experimentam o Bolo de Linhaça e enfrentam a acólita Cerise e seus kobolds nos ermos gelados."),
    (4,  "Resposta Fria",                   "Nível 4 · 1º Patamar · Vardugg & A Manada",             "#387eb2",
         "De volta às encostas gélidas em Vardugg, o grupo encontra o vigia Borr, enfrenta a Manada de Minotauros de Frisiano, zumbis e a temível Serpe Branca."),
    (5,  "Víbora Enjaulada",                "Nível 5 · 2º Patamar · Villent & Território Purista",   "#3c6a6d",
         "Na Cidade-Muralha de Villent, os heróis conhecem o Coronel Durgalinn Trança-Castanha e lançam a Operação Víbora contra tropas puristas e um Arcano de Guerra para resgatar Dame Lia."),
    (6,  "Promessas Sopradas na Brisa",     "Nível 6 · 2º Patamar · Castelo Monteclaro",             "#3f618a",
         "Cruzando céus hostis numa carruagem aérea até o Castelo Monteclaro, o grupo encontra Sir Aegoron, Hanalendariana e descobre a traição de Sir Jann Marlinor na Garganta do Troll."),
    (7,  "Sombra do Deus Dragão",           "Nível 7 · 2º Patamar · Covil dos Cultistas",            "#5d3678",
         "Os aventureiros invadem o covil de Uriel D'ohr Vousharr e seus kallyagrai do veneno, descobrindo o lendário artefato <strong>Pentalépide de Kryzzaorin</strong>."),
    (8,  "Águas Turvas",                    "Nível 8 · 2º Patamar · Rio dos Deuses & Tritão Sorridente", "#236c7e",
         "A bordo do <em>Tritão Sorridente</em> com o Capitão Tabalinn, os heróis enfrentam homens-piranha, bárbaros púrpuras, uma tempestade fluvial e o segredo dracônico de Veskaranda, Ária e Aranzirius."),
    (9,  "O Último Sorriso",                "Nível 9 · 2º Patamar · Fross, Cidade dos Dois Portos",  "#4e3d75",
         "Nas sombras do submundo portuário de Fross, o grupo se envolve na guerra de gangues entre Amarthanaradan, Trina e Zakkrad, o mestre da Pistola-Punhal."),
    (10, "Castelo Escarlate",               "Nível 10 · 2º Patamar · Tyros, Fronteira de Sckharshantallas", "#8c2b2b",
         "Na fronteira escaldante de Tyros, os heróis conhecem Mari Labareda e investigam o Castelo Escarlate, enfrentando cultistas do fogo e o dragão fantasma Kann’drazu."),
    (11, "Bruma Ardente",                   "Nível 11 · 3º Patamar · Thenarallan, Sckharshantallas", "#a13b24",
         "Início do 3º Patamar! No Reino do Dragão, os heróis caem no fogo cruzado entre as princesas Stridnix e Khirollandra enquanto enfrentam Trishantyr e os rebeldes da Bruma."),
    (12, "A Casa Oculta",                   "Nível 12 · 3º Patamar · Lago Allinthonarid",            "#3d7540",
         "Nas plantações de treckod de Allinthonarid, os aventureiros combatem um incêndio alquímico e descobrem a duplicidade entre Açucena, Violeta e o sapo gigante Opala."),
    (13, "Ninho Cálido",                    "Nível 13 · 3º Patamar · Khershandallas",                "#753a6e",
         "Sob as ordens conflitantes de Khirollandra e Stridnix, o grupo enfrenta o mago Xendarezzi, Alzeras e localiza <strong>Mojo’sarindi, a Dragoa Adulta das Estrelas</strong>."),
    (14, "Contos de Durtras",               "Nível 14 · 3º Patamar · Durtras & Museu Shizarad",      "#9c5c26",
         "Em meio ao luxo de Durtras, os heróis lidam com Khaltass, Lorde Seyrus, Lorde Zayrrenn, os gêmeos Hassaram/Kazirim, a escultora Teluris e o bravo Sir Daran Jamak."),
    (15, "Fortaleza Sanguinária",           "Nível 15 · 3º Patamar · Forte Curanthor",               "#8a1f28",
         "Nas Montanhas Sanguinárias, o grupo invade o Forte Curanthor e o laboratório de Alastor Vert, enfrentando Açucena Arcanista, Akennaris, o Dragão Bicéfalo, Necrodraco Galvanizado, Golem de Kallyagrai e Ullgrivizztan."),
    (16, "Coroa de Fogo",                   "Nível 16 · 4º Patamar · Ghallystrix, Capital do Dragão-Rei", "#b53618",
         "Início do 4º Patamar! Na capital de Sckharshantallas, os heróis participam do Dia do Tributo, enfrentam Vorgorr e Zannis e ficam cara a cara com <strong>Sckhar, o Dragão-Rei do Fogo</strong>!"),
    (17, "O Rei, A Rainha e O Intruso",     "Nível 17 · 4º Patamar · Retorno às Montanhas Uivantes", "#24598c",
         "Com Sckhar voando rumo a Beluhga, os heróis retornam às Uivantes, reúnem velhos aliados (Vitrúvio, Tannara, Hip, Thalassa) e encaram Lyuba, o Pelotão de Gigantes do Gelo e o Simulacro de Edauros."),
    (18, "Das Nuvens Para o Mar",           "Nível 18 · 4º Patamar · Hydora & Benthos",              "#1c6b8c",
         "Para carregar o Pentalépide com o sopro dos Dragões-Reis, os heróis enfrentam o Colosso Supremo e Soldados Superiores puristas e negociam com <strong>Hydora, Dragão-Rei das Nuvens</strong> e <strong>Benthos, Dragão-Rei dos Mares</strong>!"),
    (19, "As Trevas Jazem Além da Floresta","Nível 19 · 4º Patamar · Zadbblein & Mzzileyn",          "#3a2d5c",
         "Sobrevivendo ao Vagalhão Kobold e ao Razza’kham, o grupo encontra <strong>Zadbblein, Dragoa-Rainha das Florestas</strong>, alia-se a Saragi Dokuzawa e invade o covil de Koivus e <strong>Mzzileyn, Dragão-Rei das Trevas</strong>!"),
    (20, "Duelo de Dragões",                "Nível 20 · 4º Patamar · O Clímax Épico nas Uivantes",   "#8f1622",
         "A batalha final pelo destino de Arton! Armados com o <strong>Hexalépide Draco-Real</strong> e ao lado de Sckhar, os heróis desafiam <strong>Edauros, Sumo-Sacerdote de Kallyadranoch</strong>, e <strong>Beluhga, a Dragoa-Rainha do Gelo</strong>!"),
]

# Mobguilherme adventure name -> issue number
MOB_ADV_TO_NUM = {
    "Inverno Inesperado": 1,
    "Uma Chama na Escarcha": 2,
    "Maldição Álgida": 3,
    "Resposta Fria": 4,
    "Víbora Enjaulada": 5,
    "Promessas Sopradas na Brisa": 6,
    "Sombra do Deus Dragão": 7,
    "Águas Turvas": 8,
    "O Último Sorriso": 9,
    "Castelo Escarlate": 10,
}

# Normalized creature name -> local token filename (without .webp)
TOKEN_LOOKUP = {
    "doce": "doce",
    "glop de gelo": "glop_de_gelo",
    "glop": "glop_de_gelo",
    "kallyagrai do frio inferior": "kallyagrai_frio_inf",
    "kallyagrai do frio superior": "kallyagrai_frio_sup",
    "nicanor": "nicanor",
    "orendir": "orendir",
    "orendir nomarion": "orendir",
    "safira": "safira",
    "saqueador das uivantes (escudo)": "saqueador_escudo",
    "saqueador das uivantes (machadinhas)": "saqueador_machadinhas",
    "zaldrin": "zaldrin",
    "zaldrin grymnix": "zaldrin",
    "capanga": "capanga",
    "carcaju": "carcaju",
    "golem de nor": "golem_de_nor",
    "lobo branco": "lobo_branco",
    "thalassa": "thalassa",
    "cerise": "cerise",
    "hip higgarin": "hip_higgarin",
    "kobold patrulheiro": "kobold_patrulheiro",
    "borr": "borr",
    "frisiano": "frisiano",
    "minotauro da manada adolescente": "minotauro_adolescente",
    "minotauro da manada adulto": "minotauro_adulto",
    "serpe branca": "serpe_branca",
    "turba zumbi": "turba_zumbi",
    "zumbi": "zumbi",
    "arcano de guerra adepto": "arcano_guerra",
    "corcel de comando": "corcel_comando",
    "dame lia": "dame_lia",
    "durgalinn tranca-castanha": "durgalinn",
    "mineiros bebados": "mineiros_bebados",
    "ogra escravizada": "ogra_escravizada",
    "recruta purista": "recruta_purista",
    "sargento-mor": "sargento_purista",
    "cavaleiro iniciante": "cavaleiro_iniciante",
    "dennis stramm": "dennis_stramm",
    "hanalendariana": "hanalendariana",
    "serpe jovem": "serpe_jovem",
    "sir jann marlinor": "sir_jann_marlinor",
    "soldado purista": "soldado_purista",
    "cultista de kallyadranoch": "cultista_kally",
    "elemental do veneno pequeno": "elemental_veneno",
    "kallyagrai do veneno inferior": "kallyagrai_veneno_inf",
    "kallyagrai do veneno superior": "kallyagrai_veneno_sup",
    "kobold corajoso": "kobold_corajoso",
    "patrulha kobold": "patrulha_kobold",
    "sir aegoron": "sir_aegoron",
    "uriel d'ohr vousharr": "uriel",
    "acacia": "acacia",
    "alvolis": "alvolis",
    "aranzirius": "aranzirius",
    "barbaro purpura": "barbaro_purpura",
    "capitao tabalinn": "capitao_tabalinn",
    "homem-piranha": "homem_piranha",
    "serpe": "serpe",
    "veskaranda": "veskaranda",
    "aria": "aria",
    "amarthanaradan": "amarthanaradan",
    "gatuno mestre": "gatuno_mestre",
    "jagunco": "jagunco",
    "moggo navalha": "moggo_navalha",
    "sacerdote de hyninn": "sacerdote_hyninn",
    "trina": "trina",
    "zakkrad": "zakkrad",
    "clerigo de kally": "clerigo_kally",
    "dracomante": "dracomante",
    "duplo": "duplo_cultista",
    "kallyagrai do fogo inferior": "kallyagrai_fogo_inf",
    "kallyagrai do fogo superior": "kallyagrai_fogo_sup",
    "kann'drazu": "kanndrazu",
    "mari labareda": "mari_labareda",
    "mari lanceira": "mari_lanceira",
    "sorriso": "sorriso",
    "zarllach fariell": "zarllach_fariell",
    # Ed 11-20
    "ginete de serpe": "ginete_serpe",
    "revoada de serpes": "revoada_serpes",
    "bando de rebeldes": "bando_rebeldes",
    "rebelde da bruma": "rebelde_bruma",
    "kallyanach ceifador": "kallyanach_ceifador",
    "trishantyr": "trishantyr",
    "acucena de allihanna": "acucena_allihanna",
    "acucena de kallyadranoch": "acucena_kally",
    "acucena arcanista": "acucena_arcanista",
    "cavaleiro de kally": "cavaleiro_kally",
    "cavaleiro de kallyadranoch": "cavaleiro_kally",
    "kallyagrai do acido superior": "kallyagrai_acido_sup",
    "violeta": "violeta",
    "opala": "opala",
    "alzeras": "alzeras",
    "golem de bronze": "golem_bronze",
    "kallyagrai da luz": "kallyagrai_luz",
    "kallyagrai das trevas": "kallyagrai_trevas",
    "khirollandra": "khirollandra",
    "stridnix": "stridnix",
    "mojo'sarindi, dragoa adulta das estrelas": "mojosarindi",
    "xendarezzi": "xendarezzi",
    "capanga de elite": "capanga_elite",
    "hassaram / kazirim": "hassaram_kazirim",
    "khaltass": "khaltass",
    "lorde seyrus": "lorde_seyrus",
    "lorde zayrrenn": "lorde_zayrrenn",
    "serpe de fogo": "serpe_fogo",
    "sir daran jamak": "sir_daran_jamak",
    "teluris": "teluris",
    "amazona de pedra": "amazona_pedra",
    "akennaris": "akennaris",
    "alastor vert": "alastor_vert",
    "dragao bicefalo": "dragao_bicefalo",
    "necrodraco galvanizado": "necrodraco_galvanizado",
    "ullgrivizztan": "ullgrivizztan",
    "golem de kallyagrai": "golem_kallyagrai",
    "kallyagrai da eletricidade": "kallyagrai_eletricidade",
    "sckhar, dragao-rei do fogo": "sckhar_dragao_rei",
    "sckhar, o dragao-rei do fogo": "sckhar_dragao_rei",
    "vorgorr": "vorgorr",
    "mestre assassino": "mestre_assassino",
    "bando de mestres assassinos": "bando_mestres_assassinos",
    "zannis": "zannis",
    "alto clerigo de kallyadranoch": "alto_clerigo_kally",
    "dracomante superior": "dracomante_superior",
    "dragao veneravel do gelo": "dragao_veneravel_gelo",
    "simulacro de edauros": "simulacro_edauros",
    "pelotao de gigantes do gelo": "pelotao_gigantes_gelo",
    "lyuba": "lyuba",
    "manada de minotauros": "manada_minotauros",
    "vitruvio": "vitruvio",
    "tannara": "tannara",
    "verme do gelo larva": "verme_gelo_larva",
    "benthos, dragao-rei dos mares": "benthos",
    "dragao veneravel da ruina": "dragao_veneravel_ruina",
    "dragao veneravel dos recifes": "dragao_veneravel_recifes",
    "horda de kallyagrai da eletricidade": "horda_kallyagrai_eletr",
    "hydora, dragao-rei das nuvens": "hydora",
    "lauss": "lauss",
    "colosso supremo": "colosso_supremo",
    "soldado superior": "soldado_superior",
    "cardume de mega-selakos": "cardume_mega_selakos",
    "koivus": "koivus",
    "horda de lacedons": "horda_lacedons",
    "horda de kallyagrai das trevas": "horda_kallyagrai_trevas",
    "mzzileyn, dragao-rei das trevas": "mzzileyn",
    "razza'kham": "razzakham",
    "saragi dokuzawa": "saragi_dokuzawa",
    "verme do pantano": "verme_pantano",
    "bando de vermes do pantano": "bando_vermes_pantano",
    "zadbblein, dragoa-rainha das florestas": "zadbblein",
    "beluhga, a dragoa-rainha do gelo": "beluhga_gelo",
    "beluhga, a voz de kallyadranoch": "beluhga_voz_kally",
    "beluhga, a dragoa-rainha do gelo e da luz": "beluhga_gelo_luz",
    "edauros, sumo-sacerdote de kallyadranoch": "edauros",
}


def norm_key(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("–", "-").replace("—", "-")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.lower()).strip()


def det_id(seed: str) -> str:
    h = hashlib.sha256(seed.encode("utf-8")).digest()
    return "".join(ALNUM[b % len(ALNUM)] for b in h[:16])


def write_leveldb_pack(folder_path: str, kv_pairs: list):
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
    os.makedirs(folder_path, exist_ok=True)
    kv_sorted = sorted(kv_pairs, key=lambda x: x[0])
    ldb.write_log(os.path.join(folder_path, "000003.log"), kv_sorted, seq=1)
    ref_manifest = "/home/antigravity/rpgascencion/Reliquias-do-Apocalipse/packs/reliquias/MANIFEST-000002"
    if os.path.exists(ref_manifest):
        shutil.copyfile(ref_manifest, os.path.join(folder_path, "MANIFEST-000002"))
    else:
        open(os.path.join(folder_path, "MANIFEST-000002"), "wb").write(b"")
    open(os.path.join(folder_path, "CURRENT"), "w").write("MANIFEST-000002\n")
    open(os.path.join(folder_path, "LOCK"), "wb").write(b"")


def make_folder_doc(seed: str, name: str, doc_type: str, sort: int, color: str):
    return {
        "_id": det_id("folder:" + seed),
        "name": name,
        "type": doc_type,
        "folder": None,
        "sorting": "a",
        "sort": sort,
        "color": color,
        "description": "",
        "flags": {},
        "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
    }


def nd_to_num(nd_str):
    s = str(nd_str).strip().upper()
    if s == "S+": return 25.0
    if s == "S": return 20.0
    if "/" in s:
        a, b = s.split("/", 1)
        return float(a) / float(b)
    try:
        return float(s)
    except ValueError:
        return 1.0


def parse_type_and_size(ts_str):
    low = norm_key(ts_str)
    tam = "med"
    if "colossal" in low: tam = "col"
    elif "enorme" in low: tam = "eno"
    elif "grande" in low: tam = "gra"
    elif "pequen" in low: tam = "peq"
    elif "minuscul" in low: tam = "min"

    tipo = "mon"
    if "humanoide" in low: tipo = "hum"
    elif "espirito" in low: tipo = "esp"
    elif "construto" in low: tipo = "con"
    elif "morto-vivo" in low: tipo = "mor"
    elif "animal" in low: tipo = "ani"

    sub = ""
    m = re.search(r"\(([^)]+)\)", ts_str)
    if m: sub = m.group(1).strip()
    return tipo, sub, tam


def size_to_grid(tam):
    return {"min": 1, "peq": 1, "med": 1, "gra": 2, "eno": 3, "col": 6}.get(tam, 1)


def default_pericias_template(nd_num, atrib_map):
    half_nd = int(math.floor(nd_num / 2.0)) if nd_num >= 1 else 0
    treino = 6 if nd_num >= 15 else (4 if nd_num >= 7 else 2)
    DEFS = [
        ("acro", "des"), ("ades", "car"), ("atle", "for"), ("atua", "car"),
        ("cava", "des"), ("conh", "int"), ("cura", "sab"), ("dipl", "car"),
        ("enga", "car"), ("fort", "con"), ("furt", "des"), ("guer", "int"),
        ("inic", "des"), ("inti", "car"), ("intu", "sab"), ("inve", "int"),
        ("joga", "car"), ("ladi", "des"), ("luta", "for"), ("mist", "int"),
        ("nobr", "int"), ("perc", "sab"), ("pilo", "des"), ("pont", "des"),
        ("refl", "des"), ("reli", "sab"), ("sobr", "sab"), ("vont", "sab"),
    ]
    out = {}
    for code, attr in DEFS:
        av = atrib_map.get(attr, 0) or 0
        out[code] = {
            "atributo": attr, "treinado": False, "st": False, "pda": False,
            "size": False, "value": half_nd + av, "outros": 0, "condi": 0,
            "bonus": [], "custom": False, "label": ""
        }
    return out, half_nd, treino


def set_skill_total(pericias, code, target_val, half_nd, treino, atrib_map):
    if code not in pericias:
        return
    p = pericias[code]
    av = atrib_map.get(p["atributo"], 0) or 0
    p["treinado"] = True
    p["value"] = target_val
    p["outros"] = target_val - (half_nd + treino + av)


SKILL_NAME_MAP = {
    "acrobacia": "acro", "adestramento": "ades", "atletismo": "atle", "atuacao": "atua",
    "cavalgar": "cava", "conhecimento": "conh", "cura": "cura", "diplomacia": "dipl",
    "enganacao": "enga", "fortitude": "fort", "furtividade": "furt", "guerra": "guer",
    "iniciativa": "inic", "intimidacao": "inti", "intuicao": "intu", "investigacao": "inve",
    "jogatina": "joga", "ladinagem": "ladi", "luta": "luta", "misticismo": "mist",
    "nobreza": "nobr", "percepcao": "perc", "pilotagem": "pilo", "pontaria": "pont",
    "reflexos": "refl", "religiao": "reli", "sobrevivencia": "sobr", "vontade": "vont",
}

DMG_TYPE_MAP = {
    "acido": "acido", "corte": "corte", "eletricidade": "eletricidade", "essencia": "essencia",
    "fogo": "fogo", "frio": "frio", "impacto": "impacto", "luz": "luz",
    "psiquico": "psiquico", "perfuracao": "perfuracao", "perfurante": "perfuracao", "trevas": "trevas",
}


def parse_attacks_from_text(abilities_raw):
    """Extrai ataques de linhas Corpo a Corpo e À Distância de um statblock T20."""
    attacks = []
    # Find Corpo a Corpo and À Distância lines
    for kind, alcance in [("Corpo a Corpo", "melee"), ("À Distância", "curto")]:
        m = re.search(rf"{kind}\s+([^\n]+(?:\n(?![A-ZÁÉÍÓÚ][a-zçãõéêíóú]+(?:\s+[A-ZÁÉÍÓÚ][a-zçãõéêíóú]+)?\s*\(|Magias\b|À Distância|For\s)[^\n]{{1,70}})?)", abilities_raw)
        if not m:
            continue
        line = re.sub(r"-\s*\n\s*", "", m.group(1))
        line = re.sub(r"\s+", " ", line).strip()
        # Match individual attacks: Name +Bonus (Damage...)
        for am in re.finditer(r"([A-Za-zÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç'\[\]\-\s]{2,42}?)\s*\+(\d+)\s*\(([^)]+)\)", line):
            aname = am.group(1).strip(" ,.;e")
            aname = re.sub(r"^(?:e|ou)\s+", "", aname, flags=re.I).strip()
            if not aname or len(aname) < 2:
                continue
            abonus = int(am.group(2))
            inside = am.group(3).strip()
            # Main dice
            dm = re.search(r"(\d+d\d+(?:[+-]\d+)?)", inside)
            admg = dm.group(1) if dm else "1d6"
            # Damage type
            atype = "impacto"
            low_in = norm_key(inside)
            for k, v in DMG_TYPE_MAP.items():
                if k in low_in:
                    atype = v
                    break
            else:
                low_n = norm_key(aname)
                if any(w in low_n for w in ("espada", "garra", "foice", "gadanho", "machad", "cimitarra", "katana", "lamina")):
                    atype = "corte"
                elif any(w in low_n for w in ("mordida", "lanca", "flecha", "arco", "besta", "katar", "adaga", "ferrao", "arpao", "pistola", "shuriken")):
                    atype = "perfuracao"
            # Crit
            crit_m, crit_x = 20, 2
            cm = re.search(r"(\d{2})/x(\d)", inside)
            if cm:
                crit_m, crit_x = int(cm.group(1)), int(cm.group(2))
            else:
                cm2 = re.search(r"\bx(\d)\b", inside)
                if cm2: crit_x = int(cm2.group(1))
                cm3 = re.search(r",\s*(1\d)\b", inside)
                if cm3: crit_m = int(cm3.group(1))
            # Extra damage ("mais XdY tipo")
            extras = []
            for exm in re.finditer(r"mais\s+(\d+d\d+(?:[+-]\d+)?|\d+)\s+([a-záéíóúâêôãõç]+)", inside, re.I):
                et = DMG_TYPE_MAP.get(norm_key(exm.group(2)), "essencia")
                extras.append((exm.group(1), et))
            attacks.append((aname, abonus, admg, atype, crit_m, crit_x, extras, alcance, f"{aname} +{abonus} ({inside})."))
    return attacks


def parse_abilities_from_text(abilities_raw):
    """Divide o bloco de habilidades/magias de um statblock em itens de poder legíveis."""
    # Remove leading Corpo a Corpo / À Distância lines
    lines = abilities_raw.splitlines()
    clean_lines = []
    skip_atk = False
    for l in lines:
        st = l.strip()
        if not st:
            skip_atk = False
            clean_lines.append("")
            continue
        if st.startswith(("Corpo a Corpo", "À Distância")):
            skip_atk = True
            continue
        if skip_atk and not re.match(r"^[A-ZÁÉÍÓÚ•]", st):
            continue
        skip_atk = False
        clean_lines.append(st)

    text = "\n".join(clean_lines).strip()
    if not text:
        return []

    # Group into paragraphs separated by blank lines or bullet •
    chunks = []
    cur = []
    for l in text.splitlines():
        if not l.strip():
            if cur:
                chunks.append(" ".join(cur))
                cur = []
        elif l.startswith("•"):
            if cur:
                chunks.append(" ".join(cur))
                cur = []
            cur.append(l)
        else:
            cur.append(l)
    if cur:
        chunks.append(" ".join(cur))

    habs = []
    for ch in chunks:
        ch = re.sub(r"-\s+", "", ch).strip()
        if len(ch) < 6:
            continue
        # Extract title + execution/cost if present
        m = re.match(r"^[•\s]*([A-ZÁÉÍÓÚÂÊÔÃÕÇ][^\n(.:]{2,45}?)\s*\(([^)]{2,30})\)\s*(.+)$", ch)
        if m:
            hname = m.group(1).strip()
            meta = m.group(2).strip()
            hdesc = f"<strong>({meta})</strong> {m.group(3).strip()}"
            low_m = norm_key(meta)
            hexec = "passive"
            if "padrao" in low_m: hexec = "action"
            elif "movimento" in low_m: hexec = "move"
            elif "reacao" in low_m: hexec = "reaction"
            elif "livre" in low_m: hexec = "free"
            elif "completa" in low_m: hexec = "full"
            cm = re.search(r"(\d+)\s*PM", meta, re.I)
            hcusto = int(cm.group(1)) if cm else 0
            habs.append((hname, hexec, hcusto, hdesc))
        else:
            # Take first 2-4 capitalized words as title
            m2 = re.match(r"^[•\s]*([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç'\-]+(?:\s+(?:de|do|da|dos|das|e|a|o|[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç'\-]+)){0,4})\s+(.+)$", ch)
            if m2 and len(m2.group(1)) <= 45:
                habs.append((m2.group(1).strip(), "passive", 0, m2.group(2).strip()))
            else:
                if habs:
                    # Append continuation to previous ability
                    pn, pe, pc, pd = habs[-1]
                    habs[-1] = (pn, pe, pc, pd + " " + ch)
                else:
                    habs.append(("Habilidade Especial", "passive", 0, ch))
    return habs[:25]


def parse_resistances(def_extra):
    rd_geral = 0
    rd_espec = {}
    imunidades = []
    vulnerabilidades = []
    low = norm_key(def_extra)

    m = re.search(r"reducao de dano\s+(\d+)", low)
    if m: rd_geral = int(m.group(1))

    for k, code in DMG_TYPE_MAP.items():
        m2 = re.search(rf"reducao de {k}\s+(\d+)", low)
        if m2: rd_espec[code] = int(m2.group(1))
        if re.search(rf"imunidade a (?:dano de )?{k}", low):
            imunidades.append(code)
        if re.search(rf"vulnerabilidade a (?:dano de )?{k}", low):
            vulnerabilidades.append(code)
    # Multi-element immunities: "imunidade a acido, eletricidade, fogo..."
    im_m = re.search(r"imunidade a ([^.;]+)", low)
    if im_m:
        seg = im_m.group(1)
        for k, code in DMG_TYPE_MAP.items():
            if re.search(rf"\b{k}\b", seg) and code not in imunidades:
                imunidades.append(code)
    return rd_geral, rd_espec, imunidades, vulnerabilidades


def parse_movement(desl_str):
    low = norm_key(desl_str)
    out = {"walk": 9, "burrow": 0, "climb": 0, "fly": 0, "swim": 0, "hover": False}
    m = re.match(r"(\d+)\s*m", low)
    if m: out["walk"] = int(m.group(1))
    for k, field in [("voo", "fly"), ("natacao", "swim"), ("escalada", "climb"), ("escavacao", "burrow")]:
        mk = re.search(rf"{k}\s+(\d+)\s*m", low)
        if mk: out[field] = int(mk.group(1))
    return out


def build_npc_from_parsed(b, folder_id, adv_num):
    name = b["name"]
    nd_str = str(b["nd"])
    nd_num = nd_to_num(nd_str)
    tipo, subtipo, tam = parse_type_and_size(b["type_size"])
    a = b["attrs"]
    atrib_map = {k: (a.get(k) if a.get(k) is not None else 0) for k in ("for", "des", "con", "int", "sab", "car")}

    def attr_obj(val):
        v = 0 if val is None else val
        return {"value": v, "base": v, "racial": 0, "bonus": 0}

    pericias, half_nd, treino = default_pericias_template(nd_num, atrib_map)
    set_skill_total(pericias, "inic", b["ini"], half_nd, treino, atrib_map)
    set_skill_total(pericias, "perc", b["perc"], half_nd, treino, atrib_map)
    set_skill_total(pericias, "fort", b["fort"], half_nd, treino, atrib_map)
    set_skill_total(pericias, "refl", b["ref"], half_nd, treino, atrib_map)
    set_skill_total(pericias, "vont", b["von"], half_nd, treino, atrib_map)

    # Parse extra skills
    if b.get("pericias"):
        for pm in re.finditer(r"([A-Za-zÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç]+)\s*\+(\d+)", b["pericias"]):
            sk = SKILL_NAME_MAP.get(norm_key(pm.group(1)))
            if sk:
                set_skill_total(pericias, sk, int(pm.group(2)), half_nd, treino, atrib_map)

    attacks = parse_attacks_from_text(b.get("abilities_raw", ""))
    melee = [x for x in attacks if x[7] == "melee"]
    ranged = [x for x in attacks if x[7] != "melee"]
    if melee: set_skill_total(pericias, "luta", melee[0][1], half_nd, treino, atrib_map)
    if ranged: set_skill_total(pericias, "pont", ranged[0][1], half_nd, treino, atrib_map)

    rd_geral, rd_espec, imunidades, vulnerabilidades = parse_resistances(b.get("def_extra", ""))
    res_types = ["dano", "perda", "acido", "corte", "eletricidade", "essencia", "fogo", "frio", "impacto", "luz", "psiquico", "perfuracao", "trevas"]
    resistencias = {}
    for rt in res_types:
        val = rd_geral if rt == "dano" else rd_espec.get(rt, 0)
        resistencias[rt] = {
            "value": val, "base": val, "bonus": [], "excecao": 0,
            "imunidade": rt in imunidades,
            "vulnerabilidade": rt in vulnerabilidades,
            "danoPorDado": False,
        }

    actor_id = det_id(f"ddd:actor:{adv_num:02d}:{norm_key(name)}")
    source = f"Revista Tormenta20 #{adv_num:02d} — {ADVENTURES_INFO[adv_num-1][1]}"

    embedded_items = []
    for idx, atk in enumerate(attacks):
        aname, abonus, admg, atype, crit_m, crit_x, extras, alcance, adesc = atk
        skill_key = "luta" if alcance == "melee" else "pont"
        atk_diff = abonus - pericias[skill_key]["value"]
        dmg_parts = [[admg, atype, ""]] + [[ex_d, ex_t, ""] for ex_d, ex_t in extras]
        embedded_items.append({
            "_id": det_id(f"ddd:actitem:{actor_id}:atk:{idx}:{aname}"),
            "name": aname,
            "type": "arma",
            "img": f"{MOD_PREFIX}/icons/lanca_guerreiro_dragao.webp" if alcance == "melee" else f"{MOD_PREFIX}/icons/pistola_punhal.webp",
            "effects": [], "folder": None, "sort": (idx + 1) * 100000, "flags": {},
            "system": {
                "description": {"value": f"<p>{adesc}</p>", "unidentified": ""},
                "source": source,
                "equipado": 1, "equipado2": {"slot": 1, "type": "hand"},
                "carregado": True, "peso": 0, "espacos": 0, "qtd": 1, "preco": 0,
                "pv": {"value": 0, "max": 0}, "rd": 0,
                "rolls": [
                    {"name": "Ataque", "key": "ataque0", "type": "ataque", "parts": [["1d20", "", ""], [skill_key, "", ""], [str(atk_diff), "", ""]], "adaptavel": "", "versatil": ""},
                    {"name": "Dano", "key": "dano1", "type": "dano", "parts": dmg_parts, "adaptavel": "", "versatil": ""},
                ],
                "criticoM": crit_m, "criticoX": crit_x,
                "alcance": "" if alcance == "melee" else alcance,
                "tipoUso": "sim", "proficiencia": "simples",
                "proposito": "corpo-a-corpo" if alcance == "melee" else "disparo",
                "empunhadura": "uma", "ataques": 1,
            },
        })

    habs = parse_abilities_from_text(b.get("abilities_raw", ""))
    for idx, (hname, hexec, hcusto, hdesc) in enumerate(habs):
        embedded_items.append({
            "_id": det_id(f"ddd:actitem:{actor_id}:hab:{idx}:{hname}"),
            "name": hname,
            "type": "poder",
            "img": f"{MOD_PREFIX}/icons/metodo_zaratt.webp",
            "effects": [], "folder": None, "sort": (idx + 20) * 100000, "flags": {},
            "system": {
                "description": {"value": f"<p>{hdesc}</p>", "unidentified": ""},
                "source": source,
                "ativacao": {"execucao": hexec, "custo": hcusto, "qtd": "", "condicao": "", "special": ""},
                "duracao": {"value": 0, "units": "inst", "special": ""},
                "range": {"value": None, "units": ""},
                "efeito": "", "alcance": "none", "area": "",
                "resistencia": {"pericia": "", "atributo": "", "bonus": 0, "txt": ""},
                "rolls": [], "tipo": "ability", "subtipo": "", "origin": "", "tags": [], "chatFlavor": "",
            },
        })

    extras_html = []
    if b.get("senses"): extras_html.append(f"<li><strong>Sentidos:</strong> {b['senses']}</li>")
    if b.get("def_extra"): extras_html.append(f"<li><strong>Defesas e Imunidades:</strong> {b['def_extra']}</li>")
    if b.get("equip"): extras_html.append(f"<li><strong>Equipamento:</strong> {b['equip']}</li>")
    if b.get("tesouro"): extras_html.append(f"<li><strong>Tesouro:</strong> {b['tesouro']}</li>")
    bio_html = f"<p><strong>{name}</strong> — {b['type_size']} (ND {nd_str}).</p>"
    if extras_html:
        bio_html += "<ul>" + "".join(extras_html) + "</ul>"
    bio_html += f"<p><em>Fonte: {source}.</em></p>"

    tok_slug = TOKEN_LOOKUP.get(norm_key(name), "cultista_kally")
    tok_path = f"{MOD_PREFIX}/tokens/{tok_slug}.webp"
    grid_sz = size_to_grid(tam)
    def_base = b["def"] - atrib_map["des"]
    mov = parse_movement(b.get("desl", "9m"))

    return {
        "_id": actor_id,
        "name": name,
        "type": "npc",
        "img": tok_path,
        "folder": folder_id,
        "sort": 100000,
        "flags": {"duelo-de-dragoes-t20": {"adv": adv_num}},
        "effects": [],
        "items": embedded_items,
        "system": {
            "atributos": {k: attr_obj(a.get(k)) for k in ("for", "des", "con", "int", "sab", "car")},
            "attributes": {
                "pv": {"value": b["pv"], "min": -500, "max": b["pv"], "temp": 0, "base": b["pv"], "bonus": []},
                "pm": {"value": b["pm"], "min": 0, "max": b["pm"], "temp": 0, "base": b["pm"], "bonus": []},
                "defesa": {"base": def_base, "value": b["def"], "outros": 0, "atributo": "des", "pda": 0, "bonus": [], "condi": 0},
                "nd": nd_str,
                "movement": {
                    "walk": mov["walk"], "burrow": mov["burrow"], "climb": mov["climb"],
                    "fly": mov["fly"], "swim": mov["swim"], "unit": "m", "hover": False,
                },
                "sentidos": {"value": [], "custom": b.get("senses", "")},
                "cd": 10 + half_nd,
            },
            "detalhes": {
                "biography": {"value": bio_html, "public": ""},
                "raca": subtipo, "tipo": tipo, "role": "solo",
                "equipamento": b.get("equip", ""),
                "tesouro": b.get("tesouro", ""),
                "source": source,
            },
            "tracos": {
                "tamanho": tam,
                "resistencias": resistencias,
                "ic": {"value": [], "custom": b.get("def_extra", "")},
            },
            "pericias": pericias,
            "modificadores": {"atributos": {"geral": []}, "dano": {"geral": []}, "pericias": {"geral": []}},
        },
        "prototypeToken": {
            "name": name,
            "displayName": 20,
            "actorLink": False,
            "width": grid_sz,
            "height": grid_sz,
            "texture": {"src": tok_path, "scaleX": 1, "scaleY": 1},
            "disposition": -1,
            "displayBars": 40,
            "bar1": {"attribute": "attributes.pv"},
            "bar2": {"attribute": "attributes.pm"},
        },
        "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
    }


def build_hazard_doc(h, folder_id):
    hid = det_id("ddd:hazard:" + h["name"])
    tok_path = f"{MOD_PREFIX}/tokens/{h['token']}.webp"
    return {
        "_id": hid,
        "name": h["name"],
        "type": "hazard",
        "img": tok_path,
        "folder": folder_id,
        "sort": h["adv"] * 100000,
        "flags": {"duelo-de-dragoes-t20": {"adv": h["adv"]}},
        "effects": [],
        "items": [],
        "system": {
            "attributes": {"nd": str(h["nd"])},
            "detalhes": {
                "goal": h["goal"],
                "effects": h["effects"],
                "actions": h["actions"],
                "source": h["source"],
            },
        },
        "prototypeToken": {
            "name": h["name"],
            "displayName": 20,
            "actorLink": False,
            "width": 1,
            "height": 1,
            "texture": {"src": tok_path, "scaleX": 1, "scaleY": 1},
            "disposition": 0,
            "displayBars": 0,
        },
        "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
    }


def clean_mob_actor(a, adv_num, folder_id):
    """Limpa ator do mobguilherme (#01–#10), substituindo URLs externas por tokens locais com moldura oficial T20."""
    ac = copy.deepcopy(a)
    name = ac.get("name", "Criatura").strip()
    nk = norm_key(name)
    tok_slug = TOKEN_LOOKUP.get(nk, "cultista_kally")
    tok_path = f"{MOD_PREFIX}/tokens/{tok_slug}.webp"
    aid = det_id(f"ddd:mob:{adv_num:02d}:{nk}")

    ac["_id"] = aid
    ac["folder"] = folder_id
    ac["img"] = tok_path
    ac.setdefault("flags", {})["duelo-de-dragoes-t20"] = {"adv": adv_num}

    # Fix prototypeToken texture & size
    tam = ac.get("system", {}).get("tracos", {}).get("tamanho", "med")
    gsz = size_to_grid(tam)
    pt = ac.setdefault("prototypeToken", {})
    pt["name"] = name
    pt["width"] = gsz
    pt["height"] = gsz
    pt.setdefault("texture", {})["src"] = tok_path

    # Sanitize ANY external image URL inside embedded items or HTML descriptions
    for it in ac.get("items", []):
        img = str(it.get("img", ""))
        if img.startswith(("http://", "https://", "Arton/", "modules/Revista")):
            it["img"] = f"{MOD_PREFIX}/icons/lanca_guerreiro_dragao.webp" if it.get("type") == "arma" else f"{MOD_PREFIX}/icons/metodo_zaratt.webp"
        desc = it.get("system", {}).get("description", {})
        if isinstance(desc, dict) and isinstance(desc.get("value"), str):
            desc["value"] = re.sub(r"https?://[^\s\"'<>]+", "", desc["value"])

    # Clean biography HTML external URLs if any
    bio = ac.get("system", {}).get("detalhes", {}).get("biography", {})
    if isinstance(bio, dict) and isinstance(bio.get("value"), str):
        bio["value"] = re.sub(r"<img[^>]+https?://[^>]+>", "", bio["value"])
        bio["value"] = re.sub(r"https?://[^\s\"'<>]+", "", bio["value"])

    return ac


# ---------------------------------------------------------------------------
# PACK 1: AMEACAS (Actors + Perigos Complexos)
# ---------------------------------------------------------------------------
def build_ameacas_pack():
    kv = []
    actors_out = []
    # 20 Adventure folders + 1 Perigos Complexos folder
    folders = {}
    for adv_num, title, _, color, _ in ADVENTURES_INFO:
        fdoc = make_folder_doc(f"ameacas:ed{adv_num:02d}", f"Edição {adv_num:02d} — {title}", "Actor", adv_num * 100000, color)
        folders[adv_num] = fdoc["_id"]
        kv.append((f"!folders!{fdoc['_id']}", json.dumps(fdoc, ensure_ascii=False)))

    f_haz = make_folder_doc("ameacas:hazards", "Perigos Complexos (#01–#20)", "Actor", 2100000, "#8f3224")
    kv.append((f"!folders!{f_haz['_id']}", json.dumps(f_haz, ensure_ascii=False)))

    # 1. Load #01–#10 from mob_ddd.json (skip its single hazard because we have all 15 complete hazards!)
    mob = json.load(open(f"{SCRATCH}/mob_ddd.json"))
    seen_adv_actor = set()
    for entry in mob:
        if "actors" not in entry:
            continue
        adv_num = MOB_ADV_TO_NUM.get(entry.get("name"))
        if not adv_num:
            continue
        for a in entry["actors"]:
            if a.get("type") == "hazard":
                continue
            nk = norm_key(a.get("name", ""))
            if (adv_num, nk) in seen_adv_actor:
                continue
            seen_adv_actor.add((adv_num, nk))
            doc = clean_mob_actor(a, adv_num, folders[adv_num])
            actors_out.append(doc)
            kv.append((f"!actors!{doc['_id']}", json.dumps(doc, ensure_ascii=False)))

    # 2. Load #07 (Uriel + Serpes) and #11–#20
    parsed = json.load(open(f"{SCRATCH}/parsed_npcs_12_20.json"))
    combined = list(ED11_UNIQUE_NPCS) + parsed
    for b in combined:
        b = copy.deepcopy(b)
        ov = STAT_OVERRIDES.get(b["name"])
        if ov:
            if "name" in ov: b["name"] = ov["name"]
            if "nd" in ov: b["nd"] = ov["nd"]
            if "attrs" in ov: b["attrs"] = ov["attrs"]
        adv_num = b["issue"]
        nk = norm_key(b["name"])
        if (adv_num, nk) in seen_adv_actor:
            continue
        seen_adv_actor.add((adv_num, nk))
        doc = build_npc_from_parsed(b, folders[adv_num], adv_num)
        actors_out.append(doc)
        kv.append((f"!actors!{doc['_id']}", json.dumps(doc, ensure_ascii=False)))

    # 3. All 15 Perigos Complexos
    for h in HAZARDS:
        doc = build_hazard_doc(h, f_haz["_id"])
        actors_out.append(doc)
        kv.append((f"!actors!{doc['_id']}", json.dumps(doc, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "ameacas"), kv)
    return actors_out


# ---------------------------------------------------------------------------
# PACK 2: ITENS (Armas, Equip, Artefatos, Consumíveis, Poderes & Parceiros)
# ---------------------------------------------------------------------------
def make_effect(item_id, idx, eff, icon_path):
    return {
        "_id": det_id(f"ddd:eff:{item_id}:{idx}:{eff['name']}"),
        "name": eff["name"],
        "img": icon_path,
        "type": "base",
        "system": {},
        "changes": [{"key": c["key"], "mode": c.get("mode", 2), "value": str(c["value"]), "priority": None} for c in eff.get("changes", [])],
        "disabled": False,
        "duration": {"startTime": None, "seconds": None, "combat": None, "rounds": None, "turns": None, "startRound": None, "startTurn": None},
        "description": "",
        "origin": None,
        "tint": "#ffffff",
        "transfer": eff.get("transfer", True),
        "statuses": [],
        "flags": {},
    }


def build_itens_pack():
    kv = []
    items_out = []

    rt06 = json.load(open(os.path.join(REPO, "tools", "data_rt20_06.json"), encoding="utf-8"))

    cats = [
        ("armas",      "Armas Exclusivas",                         "#9c2b2b"),
        ("equip",      "Equipamentos, Acessórios e Artefatos",     "#8a5b1e"),
        ("consumiveis","Culinária, Alquímicos, Catalisadores e Venenos", "#2d6e4e"),
        ("poderes",    "Materiais Especiais, Melhorias, Poderes e Parceiros", "#394f8a"),
        ("naidora",    "Raça — Naidora (Edição #06)",              "#1e6b8a"),
        ("ceruleo",    "Distinção — Cavaleiro Cerúleo (Edição #06)", "#244c8f"),
    ]
    fids = {}
    for idx, (ck, cname, col) in enumerate(cats):
        fd = make_folder_doc("itens:" + ck, cname, "Item", (idx + 1) * 100000, col)
        fids[ck] = fd["_id"]
        kv.append((f"!folders!{fd['_id']}", json.dumps(fd, ensure_ascii=False)))

    def push_item_kv(doc):
        items_out.append(doc)
        ldb_doc = copy.deepcopy(doc)
        effs = ldb_doc.get("effects", [])
        ldb_doc["effects"] = [e["_id"] for e in effs]
        kv.append((f"!items!{ldb_doc['_id']}", json.dumps(ldb_doc, ensure_ascii=False)))
        for ef in effs:
            kv.append((f"!items.effects!{ldb_doc['_id']}.{ef['_id']}", json.dumps(ef, ensure_ascii=False)))

    # Armas (Espada Enigma substituída pela versão completa automatizada da RT20 #06)
    for idx, sp in enumerate(ARMAS):
        if sp["name"] == "Espada Enigma":
            doc = copy.deepcopy(rt06["espada_enigma"])
            doc["folder"] = fids["armas"]
            doc["sort"] = (idx + 1) * 100000
            push_item_kv(doc)
            continue
        iid = det_id("ddd:item:arma:" + sp["name"])
        icon = f"{MOD_PREFIX}/icons/{sp['icon']}.webp"
        atk_b = sp.get("ataque_bonus", 0)
        dmg_b = sp.get("dano_bonus", 0)
        dmg_expr = f"{sp['dano']}+{dmg_b}" if dmg_b else sp["dano"]
        effs = [make_effect(iid, ei, e, icon) for ei, e in enumerate(sp.get("effects", []))]
        doc = {
            "_id": iid, "name": sp["name"], "type": "arma", "img": icon,
            "folder": fids["armas"], "sort": (idx + 1) * 100000,
            "flags": {"duelo-de-dragoes-t20": {"adv": sp["adv"]}},
            "effects": effs,
            "system": {
                "description": {"value": sp["desc"], "unidentified": ""},
                "source": sp["source"],
                "equipado": 0, "carregado": True, "espacos": sp["espacos"], "qtd": 1, "preco": sp["preco"],
                "proficiencia": sp["proficiencia"], "proposito": sp["proposito"], "empunhadura": sp["empunhadura"],
                "alcance": sp["alcance"], "criticoM": sp["crit_m"], "criticoX": sp["crit_x"],
                "propriedades": sp.get("propriedades", {}),
                "rolls": [
                    {"name": "Ataque", "key": "ataque0", "type": "ataque", "parts": [["1d20", "", ""], ["luta" if sp["proposito"] == "corpo-a-corpo" else "pont", "", ""], [str(atk_b), "", ""]], "adaptavel": "", "versatil": ""},
                    {"name": "Dano", "key": "dano1", "type": "dano", "parts": [[dmg_expr, sp["tipo_dano"], ""]], "adaptavel": "", "versatil": ""},
                ],
            },
            "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
        }
        push_item_kv(doc)

    # Equipamentos & Artefatos (Cetro do Poder Usurpado substituído pela versão completa automatizada)
    for idx, sp in enumerate(EQUIPAMENTOS + ARTEFATOS):
        if sp["name"] == "Cetro do Poder Usurpado":
            doc = copy.deepcopy(rt06["cetro_usurpado"])
            doc["folder"] = fids["equip"]
            doc["sort"] = (idx + 1) * 100000
            push_item_kv(doc)
            continue
        iid = det_id("ddd:item:equip:" + sp["name"])
        icon = f"{MOD_PREFIX}/icons/{sp['icon']}.webp"
        effs = [make_effect(iid, ei, e, icon) for ei, e in enumerate(sp.get("effects", []))]
        doc = {
            "_id": iid, "name": sp["name"], "type": "equipamento", "img": icon,
            "folder": fids["equip"], "sort": (idx + 1) * 100000,
            "flags": {"duelo-de-dragoes-t20": {"adv": sp["adv"]}},
            "effects": effs,
            "system": {
                "description": {"value": sp["desc"], "unidentified": ""},
                "source": sp["source"],
                "tipo": sp["tipo"], "equipado": False, "carregado": True,
                "espacos": sp["espacos"], "qtd": 1, "preco": sp["preco"],
                "armadura": {"value": sp.get("defesa", 0), "penalidade": sp.get("penalidade", 0), "maxAtr": 0},
            },
            "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
        }
        push_item_kv(doc)

    # Consumíveis
    for idx, sp in enumerate(CONSUMIVEIS):
        iid = det_id("ddd:item:cons:" + sp["name"])
        icon = f"{MOD_PREFIX}/icons/{sp['icon']}.webp"
        effs = [make_effect(iid, ei, e, icon) for ei, e in enumerate(sp.get("effects", []))]
        doc = {
            "_id": iid, "name": sp["name"], "type": "consumivel", "img": icon,
            "folder": fids["consumiveis"], "sort": (idx + 1) * 100000,
            "flags": {"duelo-de-dragoes-t20": {"adv": sp["adv"]}},
            "effects": effs,
            "system": {
                "description": {"value": sp["desc"], "unidentified": ""},
                "source": sp["source"],
                "tipo": sp["subtipo"], "carregado": True,
                "espacos": sp["espacos"], "qtd": 1, "preco": sp["preco"],
                "ativacao": {"execucao": "action", "custo": 0, "qtd": "", "condicao": "", "special": ""},
            },
            "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
        }
        push_item_kv(doc)

    # Poderes, Materiais, Melhorias, Parceiros
    for idx, sp in enumerate(PODERES_E_REGRAS):
        iid = det_id("ddd:item:poder:" + sp["name"])
        icon = f"{MOD_PREFIX}/icons/{sp['icon']}.webp"
        effs = [make_effect(iid, ei, e, icon) for ei, e in enumerate(sp.get("effects", []))]
        doc = {
            "_id": iid, "name": sp["name"], "type": "poder", "img": icon,
            "folder": fids["poderes"], "sort": (idx + 1) * 100000,
            "flags": {"duelo-de-dragoes-t20": {"adv": sp["adv"]}},
            "effects": effs,
            "system": {
                "description": {"value": sp["desc"], "unidentified": ""},
                "source": sp["source"],
                "tipo": sp.get("tipo", "geral"), "subtipo": "", "origin": "", "tags": [], "chatFlavor": "",
                "ativacao": {"execucao": "passive" if not sp.get("custo") else "free", "custo": sp.get("custo", 0), "qtd": "", "condicao": "", "special": ""},
                "duracao": {"value": 0, "units": "inst", "special": ""},
                "range": {"value": None, "units": ""}, "efeito": "", "alcance": "none", "area": "",
                "resistencia": {"pericia": "", "atributo": "", "bonus": 0, "txt": ""}, "rolls": [],
            },
            "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
        }
        push_item_kv(doc)

    # Raça — Naidora (RT20 #06, p. 15–16)
    for idx, raw in enumerate(rt06["naidora"]):
        doc = copy.deepcopy(raw)
        doc["folder"] = fids["naidora"]
        doc["sort"] = (idx + 1) * 100000
        push_item_kv(doc)

    # Distinção — Cavaleiro Cerúleo (RT20 #06, p. 16–17)
    for idx, raw in enumerate(rt06["cavaleiro_ceruleo"]):
        doc = copy.deepcopy(raw)
        doc["folder"] = fids["ceruleo"]
        doc["sort"] = (idx + 1) * 100000
        push_item_kv(doc)

    write_leveldb_pack(os.path.join(REPO, "packs", "itens"), kv)
    return items_out


# ---------------------------------------------------------------------------
# PACK 3: CENAS (53 mapas táticos com paredes e luzes escaladas!)
# ---------------------------------------------------------------------------
def build_cenas_pack():
    meta = json.load(open(f"{SCRATCH}/maps_meta.json"))
    kv = []
    scenes_out = []

    folders = {}
    for adv_num, title, _, color, _ in ADVENTURES_INFO:
        fdoc = make_folder_doc(f"cenas:ed{adv_num:02d}", f"Edição {adv_num:02d} — {title}", "Scene", adv_num * 100000, color)
        folders[adv_num] = fdoc["_id"]
        kv.append((f"!folders!{fdoc['_id']}", json.dumps(fdoc, ensure_ascii=False)))

    for idx, m in enumerate(meta):
        sid = det_id("ddd:scene:" + m["file"])
        src = f"{MOD_PREFIX}/maps/{m['file']}"
        sdoc = {
            "_id": sid,
            "name": m["name"],
            "active": False,
            "navigation": False,
            "navOrder": 0,
            "navName": m["name"],
            "folder": folders[m["adv"]],
            "sort": (idx + 1) * 100000,
            "background": {"src": src, "anchorX": 0, "anchorY": 0, "offsetX": 0, "offsetY": 0, "fit": "fill", "scaleX": 1, "scaleY": 1, "rotation": 0, "tint": "#ffffff", "alphaThreshold": 0},
            "foreground": None,
            "thumb": src,
            "width": m["width"],
            "height": m["height"],
            "padding": 0.05,
            "initial": {"x": None, "y": None, "scale": None},
            "backgroundColor": "#111318",
            "grid": {
                "type": 1,
                "size": m["grid_size"],
                "style": "solidLines",
                "thickness": 1,
                "color": "#000000",
                "alpha": 0.2,
                "distance": 1.5,
                "units": "m",
            },
            "tokenVision": True,
            "fog": {"exploration": True, "overlay": None, "colors": {"explored": None, "unexplored": None}},
            "environment": {"darknessLevel": 0, "darknessLock": False, "globalLight": {"enabled": True}},
            "drawings": [], "tokens": [], "lights": m.get("lights", []), "notes": [], "sounds": [],
            "templates": [], "tiles": [], "walls": m.get("walls", []),
            "playlist": None, "playlistSound": None, "journal": None, "journalEntryPage": None, "weather": "",
            "flags": {"duelo-de-dragoes-t20": {"adv": m["adv"]}},
            "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
        }
        scenes_out.append(sdoc)
        kv.append((f"!scenes!{sid}", json.dumps(sdoc, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "cenas"), kv)
    return scenes_out


# ---------------------------------------------------------------------------
# PACK 4: DIÁRIOS & HANDOUTS (JournalEntry)
# ---------------------------------------------------------------------------
def make_journal(seed, name, adv_num, folder_id, pages):
    jid = det_id("ddd:journal:" + seed)
    page_docs = []
    for pidx, p in enumerate(pages):
        pid = det_id(f"ddd:jpage:{jid}:{pidx}:{p['name']}")
        if p["type"] == "image":
            page_docs.append({
                "_id": pid, "name": p["name"], "type": "image",
                "src": p["src"], "title": {"show": True, "level": 1},
                "image": {"caption": p.get("caption", "")},
                "sort": (pidx + 1) * 100000, "flags": {},
            })
        else:
            page_docs.append({
                "_id": pid, "name": p["name"], "type": "text",
                "title": {"show": True, "level": 1},
                "text": {"content": p["content"], "format": 1},
                "sort": (pidx + 1) * 100000, "flags": {},
            })
    return {
        "_id": jid, "name": name, "folder": folder_id,
        "sort": adv_num * 100000,
        "pages": page_docs,
        "flags": {"duelo-de-dragoes-t20": {"adv": adv_num}},
        "_stats": {"systemId": "tormenta20", "systemVersion": "1.5.025", "coreVersion": "13.341"},
    }


def sanitize_journal_html(html):
    # Remove any broken Arton/DdD/... or external URLs inside imported Foundry journals
    html = re.sub(r"<img[^>]+src=[\"'](?:Arton/|https?://)[^\"']+[\"'][^>]*>", "", html, flags=re.I)
    html = re.sub(r"https?://[^\s\"'<>]+", "", html)
    return html


def build_diarios_pack():
    kv = []
    journals_out = []

    f_notes = make_folder_doc("diarios:notas", "Notas de Aventura e Regras", "JournalEntry", 100000, "#2c679c")
    f_hand  = make_folder_doc("diarios:handouts", "Handouts e Cartas Ilustradas", "JournalEntry", 200000, "#8a5b1e")
    kv.append((f"!folders!{f_notes['_id']}", json.dumps(f_notes, ensure_ascii=False)))
    kv.append((f"!folders!{f_hand['_id']}", json.dumps(f_hand, ensure_ascii=False)))

    # 1. Campaign Overview Journal
    rows = "".join(f"<tr><td><strong>#{n:02d}</strong></td><td>{t}</td><td>{c}</td></tr>" for n, t, c, _, _ in ADVENTURES_INFO)
    j_guide = make_journal("guia_campanha", "Guia da Campanha: Duelo de Dragões (#01–#20)", 1, f_notes["_id"], [
        {"type": "text", "name": "Visão Geral dos 4 Patamares", "content": (
            "<p><strong>Revista Tormenta20: Duelo de Dragões</strong> é uma campanha épica do 1º ao 20º nível em 20 edições, "
            "levando os heróis de Selentine nas Montanhas Uivantes até Sckharshantallas, aos covis dos Seis Dragões-Reis e ao confronto final contra Edauros e Beluhga.</p>"
            "<table><thead><tr><th>Edição</th><th>Título</th><th>Patamar / Região</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>"
        )}
    ])
    journals_out.append(j_guide)

    # 2. Import deduplicated Foundry Journals from adv01.json and adv02.json!
    for adv_num, fname in [(1, "adv01.json"), (2, "adv02.json")]:
        adv_raw = json.load(open(f"{SCRATCH}/foundry_json/{fname}"))["items"][0]
        seen_j = set()
        for j in adv_raw.get("journal", []):
            jname = j.get("name", "").strip()
            if not jname or jname in seen_j:
                continue
            seen_j.add(jname)
            pages = []
            for p in j.get("pages", []):
                if p.get("type") == "text":
                    content = sanitize_journal_html(p.get("text", {}).get("content", ""))
                    if content.strip():
                        pages.append({"type": "text", "name": p.get("name", jname), "content": content})
            if pages:
                journals_out.append(make_journal(f"imp:{adv_num}:{jname}", f"Ed. {adv_num:02d} — {jname}", adv_num, f_notes["_id"], pages))

    # 3. Illustrated Handout Journals (100% local .webp!)
    journals_out.append(make_journal("handouts_ed01_cartas", "Ed. 01 — Cartas no Alojamento (Handouts)", 1, f_hand["_id"], [
        {"type": "image", "name": "Carta 1", "src": f"{MOD_PREFIX}/handouts/01_carta_1.webp", "caption": "Carta encontrada no alojamento em Selentine (1/4)"},
        {"type": "image", "name": "Carta 2", "src": f"{MOD_PREFIX}/handouts/01_carta_2.webp", "caption": "Carta encontrada no alojamento em Selentine (2/4)"},
        {"type": "image", "name": "Carta 3", "src": f"{MOD_PREFIX}/handouts/01_carta_3.webp", "caption": "Carta encontrada no alojamento em Selentine (3/4)"},
        {"type": "image", "name": "Carta 4", "src": f"{MOD_PREFIX}/handouts/01_carta_4.webp", "caption": "Carta encontrada no alojamento em Selentine (4/4)"},
    ]))

    journals_out.append(make_journal("handouts_ed02_concha", "Ed. 02 — Jogo da Concha & Vila Abandonada", 2, f_hand["_id"], [
        {"type": "image", "name": "Jogo da Concha", "src": f"{MOD_PREFIX}/handouts/02_jogo_da_concha.webp", "caption": "Diagrama do Jogo da Concha de Thalassa"},
        {"type": "image", "name": "Mapa da Mão de Safira", "src": f"{MOD_PREFIX}/handouts/02_mapa_mao_safira.webp", "caption": "Mapa de exploração da região"},
        {"type": "image", "name": "Aldeia Abandonada", "src": f"{MOD_PREFIX}/handouts/02_vila_abandonada.webp", "caption": "Vista da aldeia congelada"},
    ]))

    journals_out.append(make_journal("handouts_ed03_cerise", "Ed. 03 — Carta da Cerise & Terra dos Pequenos", 3, f_hand["_id"], [
        {"type": "image", "name": "Carta da Cerise", "src": f"{MOD_PREFIX}/handouts/03_carta_cerise.webp", "caption": "Carta deixada por Cerise, Acólita de Kallyadranoch"},
        {"type": "image", "name": "Terra dos Pequenos", "src": f"{MOD_PREFIX}/handouts/03_terra_pequenos.webp", "caption": "Ilustração oficial da Terra dos Pequenos (RT20 #03)"},
    ]))

    journals_out.append(make_journal("handouts_ed04_aparelho", "Ed. 04 — Aparelho de Mana", 4, f_hand["_id"], [
        {"type": "image", "name": "Aparelho de Mana", "src": f"{MOD_PREFIX}/handouts/04_aparelho_mana.webp", "caption": "Artefato/dispositivo mágico encontrado em Resposta Fria (RT20 #04)"},
    ]))

    journals_out.append(make_journal("handouts_ed05_villent", "Ed. 05 — Vista de Villent & Garganta do Troll", 5, f_hand["_id"], [
        {"type": "image", "name": "Vista de Villent", "src": f"{MOD_PREFIX}/handouts/05_vista_villent.webp", "caption": "A Cidade-Muralha de Villent (RT20 #05)"},
        {"type": "image", "name": "Garganta do Troll", "src": f"{MOD_PREFIX}/handouts/05_garganta_troll.webp", "caption": "A passagem montanhosa da Garganta do Troll (RT20 #05)"},
    ]))

    journals_out.append(make_journal("handouts_ed06_ceruleos", "Ed. 06 — Brasão Cerúleo & Castelo Monteclaro", 6, f_hand["_id"], [
        {"type": "image", "name": "Brasão dos Cavaleiros Cerúleos", "src": f"{MOD_PREFIX}/handouts/06_brasao_ceruleos.webp", "caption": "Brasão oficial da Ordem dos Cavaleiros Cerúleos (RT20 #06)"},
        {"type": "image", "name": "Castelo Monteclaro", "src": f"{MOD_PREFIX}/handouts/06_castelo_monteclaro.webp", "caption": "Castelo dos Cavaleiros Celestes (RT20 #06)"},
    ]))

    journals_out.append(make_journal("handouts_ed07_covil", "Ed. 07 — Covil dos Cultistas & Estatueta", 7, f_hand["_id"], [
        {"type": "image", "name": "Entrada do Covil", "src": f"{MOD_PREFIX}/handouts/07_covil_arte.webp", "caption": "O covil de Uriel D'ohr Vousharr (RT20 #07)"},
        {"type": "image", "name": "A Estatueta (Pentalépide)", "src": f"{MOD_PREFIX}/handouts/07_estatueta.webp", "caption": "Primeira visão do Pentalépide de Kryzzaorin (RT20 #07)"},
    ]))

    journals_out.append(make_journal("handouts_ed08_pentalepide", "Ed. 08 — O Pentalépide de Kryzzaorin", 8, f_hand["_id"], [
        {"type": "image", "name": "Pentalépide de Kryzzaorin", "src": f"{MOD_PREFIX}/handouts/08_pentalepide.webp", "caption": "Ilustração oficial do artefato Pentalépide de Kryzzaorin (RT20 #08)"},
    ]))

    journals_out.append(make_journal("handouts_ed10_barao", "Ed. 10 — Carta para o Barão", 10, f_hand["_id"], [
        {"type": "image", "name": "Carta para o Barão", "src": f"{MOD_PREFIX}/handouts/10_carta_barao.webp", "caption": "Carta encontrada no Castelo Escarlate em Tyros (RT20 #10)"},
    ]))

    journals_out.append(make_journal("handouts_ed11_katar", "Ed. 11 — Katar da Bruma", 11, f_hand["_id"], [
        {"type": "image", "name": "Katar", "src": f"{MOD_PREFIX}/handouts/11_katar.webp", "caption": "A arma favorita dos rebeldes da Bruma em Thenarallan (RT20 #11)"},
    ]))

    journals_out.append(make_journal("handouts_ed15_edauros", "Ed. 15 — Correspondências de Edauros (6 Cartas)", 15, f_hand["_id"], [
        {"type": "image", "name": f"Correspondência de Edauros #{i}", "src": f"{MOD_PREFIX}/handouts/15_carta_edauros_{i}.webp",
         "caption": f"Carta {i} de 6 encontrada no Forte Curanthor (RT20 #15)"}
        for i in range(1, 7)
    ]))

    journals_out.append(make_journal("handouts_ed16_tributo", "Ed. 16 — Dia do Tributo em Ghallystrix", 16, f_hand["_id"], [
        {"type": "image", "name": "Dia do Tributo", "src": f"{MOD_PREFIX}/handouts/16_dia_tributo.webp", "caption": "A grandiosa cerimônia diante de Sckhar (RT20 #16)"},
    ]))

    journals_out.append(make_journal("handouts_ed18_montanha", "Ed. 18 — Montanha da Tempestade", 18, f_hand["_id"], [
        {"type": "image", "name": "Montanha da Tempestade", "src": f"{MOD_PREFIX}/handouts/18_montanha_tempestade.webp", "caption": "O domínio tempestuoso de Hydora (RT20 #18)"},
    ]))

    journals_out.append(make_journal("handouts_ed19_caverna", "Ed. 19 — Cena da Caverna", 19, f_hand["_id"], [
        {"type": "image", "name": "Cena da Caverna", "src": f"{MOD_PREFIX}/handouts/19_cena_caverna.webp", "caption": "Handout oficial da Edição #19"},
    ]))

    journals_out.append(make_journal("handouts_ed20_hexalepide", "Ed. 20 — O Hexalépide Draco-Real", 20, f_hand["_id"], [
        {"type": "image", "name": "Hexalépide Draco-Real", "src": f"{MOD_PREFIX}/handouts/20_hexalepide.webp", "caption": "O artefato desperto imbuído com o sopro dos Dragões-Reis"},
    ]))

    for j in journals_out:
        kv.append((f"!journal!{j['_id']}", json.dumps(j, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "diarios"), kv)
    return journals_out


# ---------------------------------------------------------------------------
# PACK 5: AVENTURAS (20 native Foundry Adventure docs — 1-click Importar Aventura!)
# ---------------------------------------------------------------------------
def build_aventuras_pack(actors, items, scenes, journals):
    kv = []
    adventures_out = []

    for adv_num, title, caption, color, summary_html in ADVENTURES_INFO:
        adv_id = det_id(f"ddd:adventure:{adv_num:02d}")
        cover_img = f"{MOD_PREFIX}/covers/adv_{adv_num:02d}.webp"
        short = f"Ed. {adv_num:02d} — {title}"

        f_actor   = make_folder_doc(f"adv:{adv_num:02d}:actor",   f"Duelo de Dragões — {short}", "Actor",        adv_num * 100000, color)
        f_item    = make_folder_doc(f"adv:{adv_num:02d}:item",    f"Duelo de Dragões — {short}", "Item",         adv_num * 100000, color)
        f_scene   = make_folder_doc(f"adv:{adv_num:02d}:scene",   f"Duelo de Dragões — {short}", "Scene",        adv_num * 100000, color)
        f_journal = make_folder_doc(f"adv:{adv_num:02d}:journal", f"Duelo de Dragões — {short}", "JournalEntry", adv_num * 100000, color)

        adv_actors = []
        for a in actors:
            if a.get("flags", {}).get("duelo-de-dragoes-t20", {}).get("adv") == adv_num:
                ac = copy.deepcopy(a)
                ac["folder"] = f_actor["_id"]
                adv_actors.append(ac)

        adv_items = []
        for it in items:
            if it.get("flags", {}).get("duelo-de-dragoes-t20", {}).get("adv") == adv_num:
                ic = copy.deepcopy(it)
                ic["folder"] = f_item["_id"]
                adv_items.append(ic)

        adv_scenes = []
        for sc in scenes:
            if sc.get("flags", {}).get("duelo-de-dragoes-t20", {}).get("adv") == adv_num:
                scc = copy.deepcopy(sc)
                scc["folder"] = f_scene["_id"]
                adv_scenes.append(scc)

        adv_journals = []
        for j in journals:
            if j.get("flags", {}).get("duelo-de-dragoes-t20", {}).get("adv") == adv_num:
                jc = copy.deepcopy(j)
                jc["folder"] = f_journal["_id"]
                adv_journals.append(jc)

        adv_folders = []
        if adv_actors:   adv_folders.append(f_actor)
        if adv_items:    adv_folders.append(f_item)
        if adv_scenes:   adv_folders.append(f_scene)
        if adv_journals: adv_folders.append(f_journal)

        n_haz = sum(1 for a in adv_actors if a.get("type") == "hazard")
        n_npc = len(adv_actors) - n_haz
        n_walled = sum(1 for s in adv_scenes if s.get("walls"))
        desc_html = (
            f"<p style=\"text-align:justify\">{summary_html}</p>"
            f"<hr />"
            f"<p><strong>Conteúdo incluído nesta importação:</strong></p>"
            f"<ul>"
            f"<li><strong>Ameaças e NPCs:</strong> {n_npc} fichas com tokens locais (molduras oficiais T20 por tamanho)</li>"
            + (f"<li><strong>Perigos Complexos:</strong> {n_haz} ficha(s) nativa(s)</li>" if n_haz else "")
            + (f"<li><strong>Itens, Armas, Artefatos e Poderes:</strong> {len(adv_items)} itens prontos</li>" if adv_items else "")
            + f"<li><strong>Mapas / Cenas Táticas:</strong> {len(adv_scenes)} cenas em .webp"
            + (f" ({n_walled} com paredes e iluminação do Foundry)" if n_walled else "") + "</li>"
            + (f"<li><strong>Diários e Handouts:</strong> {len(adv_journals)} entradas ilustradas</li>" if adv_journals else "")
            + "</ul>"
            f"<p><em>Compatível com Foundry VTT v13 e v14 (Tormenta20 1.5+). Clique em <strong>Importar Aventura</strong> abaixo para importar todas as pastas organizadas no seu mundo.</em></p>"
        )

        adv_doc = {
            "_id": adv_id,
            "name": f"Duelo de Dragões — Edição {adv_num:02d}: {title}",
            "img": cover_img,
            "caption": caption,
            "description": desc_html,
            "actors": adv_actors,
            "combats": [],
            "items": adv_items,
            "journal": adv_journals,
            "scenes": adv_scenes,
            "tables": [], "macros": [], "cards": [], "playlists": [],
            "folders": adv_folders,
            "folder": None,
            "sort": adv_num * 100000,
            "flags": {},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        adventures_out.append(adv_doc)
        kv.append((f"!adventures!{adv_id}", json.dumps(adv_doc, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "aventuras"), kv)
    return adventures_out


# ---------------------------------------------------------------------------
# INTEGRITY CHECK
# ---------------------------------------------------------------------------
def verify_all(actors, items, scenes, journals, adventures):
    missing = []
    external = []

    def check_path(label, p):
        if not p: return
        if p.startswith(("http://", "https://", "Arton/", "modules/Revista")):
            external.append((label, p))
            return
        if p.startswith(MOD_PREFIX + "/"):
            rel = p[len(MOD_PREFIX) + 1:]
            if not os.path.exists(os.path.join(REPO, rel)):
                missing.append((label, p))

    for a in actors:
        check_path(f"Actor:{a['name']}", a.get("img"))
        check_path(f"Token:{a['name']}", a.get("prototypeToken", {}).get("texture", {}).get("src"))
        for it in a.get("items", []):
            check_path(f"ActItem:{a['name']}/{it.get('name')}", it.get("img"))
    for it in items:
        check_path(f"Item:{it['name']}", it.get("img"))
    for sc in scenes:
        check_path(f"Scene:{sc['name']}", sc.get("background", {}).get("src"))
    for j in journals:
        for p in j.get("pages", []):
            if p.get("type") == "image":
                check_path(f"Journal:{j['name']}/{p['name']}", p.get("src"))
    for adv in adventures:
        check_path(f"Adventure:{adv['name']}", adv.get("img"))

    n_haz = sum(1 for a in actors if a.get("type") == "hazard")
    n_walled = sum(1 for s in scenes if s.get("walls"))
    print(f"\n=== VERIFICAÇÃO DE INTEGRIDADE: DUELO DE DRAGÕES ===")
    print(f"Aventuras (Importador 1-clique): {len(adventures)} (Edições #01 a #20)")
    print(f"Atores: {len(actors)} ({len(actors)-n_haz} ameaças/NPCs + {n_haz} Perigos Complexos)")
    print(f"Itens/Armas/Artefatos/Poderes: {len(items)}")
    print(f"Cenas/Mapas Táticos: {len(scenes)} ({n_walled} com paredes e iluminação)")
    print(f"Diários e Handouts: {len(journals)}")
    print(f"URLs externas/quebradas: {len(external)}")
    print(f"Arquivos locais faltando: {len(missing)}")
    if external: print("EXTERNAL:", external[:15])
    if missing:  print("MISSING:", missing[:15])
    assert not external, "External/broken URLs detected!"
    assert not missing, "Missing local asset paths detected!"

    print("\nResumo por Edição:")
    for adv in adventures:
        print(f"  - {adv['name']}: {len(adv['actors'])} atores, {len(adv['items'])} itens, {len(adv['scenes'])} mapas, {len(adv['journal'])} diários")


if __name__ == "__main__":
    actors     = build_ameacas_pack()
    items      = build_itens_pack()
    scenes     = build_cenas_pack()
    journals   = build_diarios_pack()
    adventures = build_aventuras_pack(actors, items, scenes, journals)
    verify_all(actors, items, scenes, journals, adventures)
    print("\nALL 5 LEVELDB COMPENDIUMS BUILT & VERIFIED SUCCESSFULLY!")
