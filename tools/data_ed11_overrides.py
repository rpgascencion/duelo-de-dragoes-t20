# -*- coding: utf-8 -*-
"""
6 ameaças exclusivas da Edição #11 (Bruma Ardente) + correções exatas de ND/Atributos
para statblocks das Edições #07 e #12–#20 onde a fita flutuante de ND no PDF apareceu deslocada.
"""

ED11_UNIQUE_NPCS = [
    {
        "issue": 11, "name": "Ginete de Serpe", "type_size": "Humanoide (humano) Médio", "nd": "9",
        "ini": 13, "perc": 9, "senses": "", "def": 33, "fort": 20, "ref": 15, "von": 10, "def_extra": "",
        "pv": 72, "pm": 0, "desl": "6m (4q), montado 9m (6q), voo 18m (12q)",
        "attrs": {"for": 4, "des": 2, "con": 3, "int": 0, "sab": 1, "car": 1},
        "pericias": "Cavalgar +13, Intimidação +13.",
        "equip": "Cota de malha, escudo pesado, mangual certeiro.", "tesouro": "Padrão",
        "abilities_raw": (
            "Corpo a Corpo Mangual x2 +29 (2d10+20, 19, mais 1d12 perfurante).\n"
            "Escudo Escamoso (Reação) Uma vez por rodada, quando é afetado por um ataque ou efeito, o ginete de serpe faz com que uma revoada de serpes em alcance curto sofra todos os efeitos em seu lugar.\n"
            "Montaria Feral O ginete monta uma serpe (parceiro montaria Grande). Enquanto montado, deslocamento muda para 9m, voo 18m e +1d12 em rolagens de dano corpo a corpo (já contabilizado)."
        ),
    },
    {
        "issue": 11, "name": "Revoada de Serpes", "type_size": "Monstro Enorme", "nd": "9",
        "ini": 7, "perc": 9, "senses": "faro, visão no escuro", "def": 34, "fort": 15, "ref": 21, "von": 9,
        "def_extra": "imunidade a paralisia",
        "pv": 1000, "pm": 0, "desl": "9m (6q), voo 18m (12q)",
        "attrs": {"for": 6, "des": 2, "con": 6, "int": -2, "sab": 1, "car": -1},
        "pericias": "", "equip": "", "tesouro": "8d4 doses de peçonha concentrada (CD 24 para extrair)",
        "abilities_raw": (
            "Corpo a Corpo [Bando] Mordida +27 (4d6+24) e ferrão +27 (2d8+24 mais veneno).\n"
            "Agarrar Aprimorado (Livre) Mordida (teste +32).\n"
            "Veneno Peçonha concentrada (perde 1d12 pontos de vida por rodada durante 3 rodadas, Fortitude CD 20 reduz a duração para uma rodada)."
        ),
    },
    {
        "issue": 11, "name": "Bando de Rebeldes", "type_size": "Humanoide (humano) Grande", "nd": "7",
        "ini": 12, "perc": 10, "senses": "visão na penumbra", "def": 30, "fort": 9, "ref": 19, "von": 13, "def_extra": "",
        "pv": 60, "pm": 0, "desl": "12m (8q)",
        "attrs": {"for": 1, "des": 4, "con": 2, "int": 1, "sab": 1, "car": 1},
        "pericias": "Acrobacia +12, Enganação +10, Furtividade +13.",
        "equip": "Armadura de couro x10, besta leve x10, bomba de fumaça x30, Katar x20, virotes x200.", "tesouro": "Metade",
        "abilities_raw": (
            "Corpo a Corpo [Bando] Katar x2 +26 (3d6+13, 19).\n"
            "À Distância Besta leve x2 +26 (3d8, 19).\n"
            "Ataque Furtivo Uma vez por rodada, causa +3d6 pontos de dano com ataques corpo a corpo ou à distância em alcance curto contra alvos desprevenidos ou flanqueados.\n"
            "Bomba de Fumaça (Movimento) Arremessa uma bomba de fumaça em alcance curto (raio 6m, camuflagem leve a 1,5m, camuflagem total a 3m+, até o fim da cena).\n"
            "Olhos Treinados Ignora camuflagem leve por nuvens de fumaça.\n"
            "Saque Rápido Pode sacar/guardar itens e recarregar besta leve como ação livre."
        ),
    },
    {
        "issue": 11, "name": "Rebelde da Bruma", "type_size": "Humanoide (humano) Médio", "nd": "3",
        "ini": 10, "perc": 7, "senses": "visão na penumbra", "def": 20, "fort": 5, "ref": 14, "von": 8, "def_extra": "",
        "pv": 25, "pm": 0, "desl": "12m (8q)",
        "attrs": {"for": 1, "des": 4, "con": 1, "int": 1, "sab": 1, "car": 1},
        "pericias": "Acrobacia +9, Enganação +8, Furtividade +11.",
        "equip": "Armadura de couro, besta leve, bomba de fumaça x3, katar x2, virotes x20.", "tesouro": "Metade",
        "abilities_raw": (
            "Corpo a Corpo Katar x2 +16 (1d6+6, 19).\n"
            "À Distância Besta leve x2 +16 (1d8, 19).\n"
            "Ataque Furtivo Uma vez por rodada, causa +3d6 pontos de dano contra alvos desprevenidos ou flanqueados.\n"
            "Bomba de Fumaça (Movimento) Arremessa uma bomba de fumaça em alcance curto (raio 6m, camuflagem leve a 1,5m, camuflagem total a 3m+, até o fim da cena)."
        ),
    },
    {
        "issue": 11, "name": "Kallyanach Ceifador", "type_size": "Monstro (kallyanach) Médio", "nd": "9",
        "ini": 14, "perc": 9, "senses": "faro, visão no escuro", "def": 32, "fort": 9, "ref": 21, "von": 15,
        "def_extra": "evasão, redução de fogo 10",
        "pv": 340, "pm": 0, "desl": "9m (6q), voo 9m (6q)",
        "attrs": {"for": 3, "des": 5, "con": 3, "int": 1, "sab": 1, "car": 2},
        "pericias": "Acrobacia +12, Atletismo +9, Enganação +11, Furtividade +14, Intimidação +9, Ladinagem +12.",
        "equip": "Couro batido ajustado, gadanho, gazua.", "tesouro": "Padrão",
        "abilities_raw": (
            "Corpo a Corpo Gadanho x2 +27 (2d4+20, x4) e mordida +27 (1d6+20).\n"
            "Ataque Furtivo Uma vez por rodada, causa +4d6 pontos de dano contra alvos desprevenidos ou flanqueados.\n"
            "Finta Aprimorada Pode fintar como uma ação de movimento.\n"
            "Sopro Dracônico (Padrão) Criaturas em um cone de 6m sofrem 3d12 pontos de dano de fogo, ficam em chamas e, se surpreendidas, sofrem dano adicional de ataque furtivo (Ref CD 28 reduz à metade e evita a condição). Recarga (movimento)."
        ),
    },
    {
        "issue": 11, "name": "Trishantyr", "type_size": "Humanoide (humano) Médio", "nd": "9",
        "ini": 15, "perc": 11, "senses": "visão na penumbra", "def": 34, "fort": 9, "ref": 22, "von": 14,
        "def_extra": "evasão",
        "pv": 365, "pm": 0, "desl": "15m (10q), escalada 9m (6q)",
        "attrs": {"for": 2, "des": 6, "con": 3, "int": 2, "sab": 1, "car": 2},
        "pericias": "Acrobacia +15, Enganação +16, Furtividade +18, Ladinagem +15.",
        "equip": "Katar injeção alquímica guarda tesoura x2, couro batido reforçado sob medida, adaga x4, bomba de fumaça x3, peçonha concentrada x10.",
        "tesouro": "Padrão",
        "abilities_raw": (
            "Corpo a Corpo Katar certeiro guarda tesoura x2 +27 (3d6+18 mais veneno, x4).\n"
            "À Distância Adaga x2 +27 (3d4+18 mais veneno, 19).\n"
            "Ataque Furtivo Uma vez por rodada, causa +6d6 pontos de dano contra alvos desprevenidos ou flanqueados.\n"
            "Bomba de Fumaça (Movimento) Arremessa bomba de fumaça em alcance curto (raio 6m, camuflagem leve a 1,5m, camuflagem total a 3m+, até o fim da cena).\n"
            "Escorregadio Pode se mover 6m (4q) como ação livre depois de acertar um ataque corpo a corpo.\n"
            "Mestre da Bruma Ignora camuflagem leve.\n"
            "Saque Rápido Pode sacar ou guardar itens como ação livre.\n"
            "Veneno Peçonha concentrada (perde 1d12 pontos de vida por rodada durante 3 rodadas, Fort CD 28 reduz a duração para 1 rodada)."
        ),
    },
]

# Official ND, name cleanups, and multi-line attribute fixes verified directly from the RT20 PDFs
STAT_OVERRIDES = {
    "Uriel D’ohr Vousharr":                  {"nd": "6"},
    "Serpe Jovem":                           {"nd": "3", "attrs": {"for": 4, "des": 2, "con": 4, "int": -2, "sab": 1, "car": -1}},
    "Serpe":                                 {"nd": "5"},
    "Açucena de Allihanna":                  {"nd": "5"},
    "Açucena de Kallyadranoch":              {"nd": "12"},
    "Cavaleiro de Kally":                    {"nd": "8"},
    "Clérigo de Kally":                      {"nd": "9"},
    "Kallyagrai do Ácido Superior":          {"nd": "6", "attrs": {"for": 2, "des": 5, "con": 3, "int": 0, "sab": 2, "car": -1}},
    "Kallyagrai do Fogo Superior":           {"nd": "7", "attrs": {"for": 6, "des": 0, "con": 6, "int": 0, "sab": 2, "car": 2}},
    "Kallyagrai do Veneno Superior":         {"nd": "6"},
    "Violeta":                               {"nd": "10"},
    "Opala":                                 {"nd": "4"},
    "Golem de Bronze":                       {"nd": "10"},
    "Kallyagrai da Luz":                     {"nd": "6", "attrs": {"for": 2, "des": 4, "con": 3, "int": 0, "sab": 3, "car": 3}},
    "Kallyagrai das Trevas":                 {"nd": "6"},
    "Khirollandra":                          {"nd": "7"},
    "Stridnix":                              {"nd": "7"},
    "Mari Labareda":                         {"nd": "9"},
    "Mari Lanceira":                         {"nd": "13"},
    "De Durtras Khaltass":                   {"name": "Khaltass", "nd": "6"},
    "Lorde Seyrus":                          {"nd": "13"},
    "Serpe de Fogo":                         {"nd": "7"},
    "Dragão Bicéfalo":                       {"nd": "13"},
    "Necrodraco Galvanizado":                {"nd": "12", "attrs": {"for": 8, "des": 2, "con": 6, "int": -2, "sab": 2, "car": 0}},
    "Kallyagrai da Eletricidade":            {"nd": "6"},
    "Sckhar, Dragão-Rei do Fogo":            {"nd": "S+"},
    "Sckhar, o Dragão-Rei do Fogo":          {"nd": "S+"},
    "Mestre Assassino":                      {"nd": "9"},
    "Bando de Mestres Assassinos":           {"nd": "14"},
    "Das Uivantes Lyuba":                    {"name": "Lyuba", "nd": "14"},
    "Hip Higgarin":                          {"nd": "5"},
    "Tannara":                               {"nd": "12"},
    "Verme do Gelo Larva":                   {"nd": "10"},
    "Cavaleiro de Kallyadranoch":            {"nd": "8"},
    "Dragão Venerável da Ruína":             {"nd": "15"},
    "Dragão Venerável dos Recifes":          {"nd": "15"},
    "Mzzileyn, Dragão-Rei das Trevas":       {"nd": "S"},
    "Verme do Pântano":                      {"nd": "8", "attrs": {"for": 7, "des": 1, "con": 8, "int": -4, "sab": 1, "car": -2}},
    "Bando de Vermes do Pântano":            {"nd": "14"},
    "Beluhga, a Dragoa-Rainha do Gelo":      {"nd": "S"},
    "Beluhga, a Voz de Kallyadranoch":       {"nd": "S+"},
    "Beluhga, a Dragoa-Rainha do Gelo e da Luz": {"nd": "S+"},
    "Hassaram/kazirim":                      {"name": "Hassaram / Kazirim", "nd": "12"},
    "Cardume de Mega-selakos":               {"name": "Cardume de Mega-Selakos", "nd": "18"},
}
