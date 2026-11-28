# -*- coding: utf-8 -*-
"""
Todos os itens, armas, equipamentos, artefatos, pratos culinários, alquímicos,
venenos, materiais especiais, melhorias, poderes e parceiros exclusivos da
campanha Revista Tormenta20: Duelo de Dragões (#01 a #20).
"""

# ---------------------------------------------------------------------------
# ARMAS (type: "arma")
# ---------------------------------------------------------------------------
ARMAS = [
    {
        "name": "Espada Enigma",
        "adv": 6,
        "source": "Revista Tormenta20 #06 (p. 23)",
        "icon": "espada_enigma",
        "preco": 750, "espacos": 1,
        "proficiencia": "exotica", "proposito": "corpo-a-corpo", "empunhadura": "uma",
        "dano": "1d6", "tipo_dano": "corte", "crit_m": 19, "crit_x": 2, "alcance": "",
        "propriedades": {"agi": True, "des": True, "ada": True, "alo": True},
        "desc": (
            "<p>Essa espada segmentada é capaz de assumir várias formas dependendo de como é empunhada. "
            "A arma é um verdadeiro quebra-cabeças marcial e exige uma mente tão afiada quanto a lâmina.</p>"
            "<p><strong>Arma Híbrida:</strong> Mudar de uma forma para outra exige uma ação padrão "
            "(ou ação de movimento com sucesso em Conhecimento CD 20; com <em>Saque Rápido</em>, ação de movimento ou livre com Conhecimento CD 20). "
            "Todas as formas são ágeis e desbalanceadas.</p>"
            "<ul>"
            "<li><strong>Serpente:</strong> Forma básica, arma ágil e alongada.</li>"
            "<li><strong>Escudo:</strong> A lâmina se enrola em círculo, funcionando como escudo leve (+1 Defesa; perde o bônus por 1 rodada se atacar com ela; não pode receber melhorias/encantos de escudo).</li>"
            "<li><strong>Lua:</strong> Lâmina em formato de C; pode ser arremessada em alcance curto. Em um acerto crítico, ricocheteia e retorna para sua mão.</li>"
            "<li><strong>Pilar:</strong> Segmentos travados em haste pontiaguda; torna-se arma adaptável e alongada.</li>"
            "</ul>"
        ),
        "effects": [],
    },
    {
        "name": "Lança do Guerreiro Dragão",
        "adv": 7,
        "source": "Revista Tormenta20 #07 (p. 25)",
        "icon": "lanca_guerreiro_dragao",
        "preco": 24000, "espacos": 1,
        "proficiencia": "simples", "proposito": "corpo-a-corpo", "empunhadura": "uma",
        "dano": "1d6", "tipo_dano": "perfuracao", "crit_m": 20, "crit_x": 2, "alcance": "curto",
        "ataque_bonus": 2, "dano_bonus": 2,
        "propriedades": {"arr": True},
        "desc": (
            "<p><strong>Arma Mágica Específica (Formidável +2/+2).</strong> Concedida por Kallyadranoch "
            "como recompensa para dracomantes de inclinação marcial.</p>"
            "<p>Se estiver empunhando esta lança formidável quando lança uma magia, ela recebe "
            "<strong>+2 nas rolagens de dano</strong> e sua <strong>CD aumenta em +2</strong>.</p>"
        ),
        "effects": [
            {
                "name": "Lança do Guerreiro Dragão (+2 CD e Dano Mágico)",
                "changes": [
                    {"key": "system.attributes.cd", "mode": 2, "value": "2"},
                ],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Pistola-Punhal",
        "adv": 9,
        "source": "Revista Tormenta20 #09 (p. 29)",
        "icon": "pistola_punhal",
        "preco": 300, "espacos": 1,
        "proficiencia": "exotica", "proposito": "disparo", "empunhadura": "uma",
        "dano": "2d6", "tipo_dano": "perfuracao", "crit_m": 19, "crit_x": 3, "alcance": "curto",
        "propriedades": {"lev": True},
        "desc": (
            "<p><strong>Arma Híbrida (Exótica · Uma Mão).</strong> Uma pistola equipada com uma lâmina de punhal integrada.</p>"
            "<ul>"
            "<li><strong>Modo Corpo a Corpo:</strong> Dano 1d6, Crítico 18, Perfuração.</li>"
            "<li><strong>Modo À Distância (Alcance Curto):</strong> Dano 2d6, Crítico 19/x3, Perfuração. Recarregar exige uma ação padrão.</li>"
            "</ul>"
            "<p>Trocar de modo é uma ação de movimento (ou livre se tiver <em>Saque Rápido</em>). "
            "Aplicar melhorias e encantos em uma arma híbrida custa o dobro do preço em tibares.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Katar",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 27)",
        "icon": "katar",
        "preco": 50, "espacos": 1,
        "proficiencia": "exotica", "proposito": "corpo-a-corpo", "empunhadura": "leve",
        "dano": "1d6", "tipo_dano": "perfuracao", "crit_m": 20, "crit_x": 4, "alcance": "",
        "propriedades": {"lev": True},
        "desc": (
            "<p>Uma das armas preferidas dos rebeldes da Bruma em Sckharshantallas, o katar é uma arma de punho "
            "discreta cuja lâmina triangular projeta-se à frente dos nós dos dedos.</p>"
            "<p>Se você possuir a habilidade <em>Briga</em> ou o poder <em>Estilo Desarmado</em>, o katar conta como "
            "uma <strong>arma simples</strong> para você.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Arpão",
        "adv": 17,
        "source": "Revista Tormenta20 #17 (p. 27)",
        "icon": "arpao",
        "preco": 30, "espacos": 1,
        "proficiencia": "exotica", "proposito": "arremesso", "empunhadura": "uma",
        "dano": "1d10", "tipo_dano": "perfuracao", "crit_m": 20, "crit_x": 3, "alcance": "curto",
        "propriedades": {"arr": True},
        "desc": (
            "<p>Instrumento de pesca convertido em arma, esta haste tem rebarbas em uma extremidade e uma corda na outra.</p>"
            "<p>Se causar dano com um ataque, o arpão fica preso no alvo. Enquanto você segura a corda, sempre que o alvo se move, "
            "pode fazer um teste de Atletismo oposto; se vencer, o alvo só pode se mover até o limite da corda (9m). "
            "Ele pode se soltar gastando uma ação de movimento, mas perde 1d10 PV.</p>"
            "<p>O arpão é uma arma de arremesso; pode ser usado em corpo a corpo com penalidade de –5 no teste de ataque. "
            "<strong>Permitida para devotos do Oceano</strong> e se beneficia de poderes concedidos que afetam essas armas.</p>"
        ),
        "effects": [],
    },
]

# ---------------------------------------------------------------------------
# EQUIPAMENTOS E ACESSÓRIOS (type: "equipamento")
# ---------------------------------------------------------------------------
EQUIPAMENTOS = [
    {
        "name": "Casaco Braseiro",
        "adv": 1,
        "source": "Revista Tormenta20 #01",
        "icon": "casaco_braseiro",
        "tipo": "traje", "preco": 120, "espacos": 1, "defesa": 0, "penalidade": 0,
        "desc": (
            "<p>Casaco pesado forrado com peles e compartimentos térmicos de brasas lentas, tradicional em Selentine "
            "e nas encostas das Montanhas Uivantes.</p>"
            "<p>Enquanto veste este casaco, você recebe <strong>+5 em testes de Fortitude contra frio</strong> "
            "e <strong>Redução de Frio 5</strong>.</p>"
        ),
        "effects": [
            {
                "name": "Casaco Braseiro (RD Frio 5)",
                "changes": [
                    {"key": "system.tracos.resistencias.frio.value", "mode": 2, "value": "5"},
                ],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Cetro do Poder Usurpado",
        "adv": 6,
        "source": "Revista Tormenta20 #06 (p. 24)",
        "icon": "cetro_poder_usurpado",
        "tipo": "esoterico", "preco": 9000, "espacos": 1, "defesa": 0, "penalidade": 0,
        "desc": (
            "<p><strong>Acessório Menor.</strong> Este cetro se parece com a pata de um dragão segurando um orbe em sua extremidade.</p>"
            "<p>Quando o empunha, você pode usar o poder <strong>Raio Arcano</strong> (CD seu atributo-chave de magias ou Car); "
            "se já o possuir, em vez disso cada dado de dano aumenta em um passo.</p>"
            "<ul>"
            "<li><strong>Devoto de Kallyadranoch:</strong> Pode usar também <em>Raio Elemental</em>; se já o possuir, seu custo é reduzido a 0 PM.</li>"
            "<li><strong>Kallyanach:</strong> O dano do seu Raio Arcano aumenta em +1 passo adicional.</li>"
            "<li><strong>Feiticeiro (Linhagem Dracônica):</strong> A CD para resistir ao seu Raio aumenta em +2.</li>"
            "</ul>"
        ),
        "effects": [],
    },
    {
        "name": "Coroa das Serpes",
        "adv": 14,
        "source": "Revista Tormenta20 #14 (p. 23)",
        "icon": "coroa_serpes",
        "tipo": "acessorio", "preco": 9000, "espacos": 1, "defesa": 0, "penalidade": 0,
        "desc": (
            "<p><strong>Acessório Menor.</strong> Criado por artesãos sckharjagar para garantir que os filhos de Sckhar "
            "conseguiriam controlar as dracoferas do fogo.</p>"
            "<p>Enquanto veste esta coroa, você se torna <strong>treinado em Adestramento e Cavalgar</strong> e recebe "
            "<strong>+5 em testes dessas perícias com serpes do fogo</strong>. Além disso, pode se comunicar com serpes "
            "do fogo por linguagem corporal e vocalizações, usando Adestramento para mudar atitude e persuasão, "
            "como em <em>Empatia Selvagem</em>.</p>"
        ),
        "effects": [
            {
                "name": "Coroa das Serpes (+5 Adestramento/Cavalgar c/ Serpes)",
                "changes": [
                    {"key": "system.pericias.ades.treinado", "mode": 5, "value": "true"},
                    {"key": "system.pericias.cava.treinado", "mode": 5, "value": "true"},
                ],
                "transfer": True,
            }
        ],
    },
]

# ---------------------------------------------------------------------------
# ARTEFATOS (type: "equipamento", subtipo "esoterico")
# ---------------------------------------------------------------------------
ARTEFATOS = [
    {
        "name": "Pentalépide de Kryzzaorin",
        "adv": 7,
        "source": "Revista Tormenta20 #07 (p. 18) e #08 (p. 21)",
        "icon": "pentalepide",
        "tipo": "esoterico", "preco": 0, "espacos": 1, "defesa": 2, "penalidade": 0,
        "desc": (
            "<p><strong>Artefato · Item Esotérico (1 espaço).</strong> Estatueta que aprisiona a alma do antigo sumo-sacerdote "
            "de Kallyadranoch, Kryzzaorin, capaz de absorver o sopro dos Dragões-Reis.</p>"
            "<ul>"
            "<li>Fornece <strong>+2 na Defesa</strong>, <strong>+2 na CD de magias arcanas</strong> e <strong>resistência a dragões +2</strong>.</li>"
            "<li><strong>Sangue de Dragão (Humanoide):</strong> Derramar sangue de dragão sobre a estatueta aumenta os bônus "
            "para <strong>+5</strong> por um dia e aumenta seu limite de PM para magias arcanas em <strong>+5</strong> pelo mesmo tempo.</li>"
            "<li><strong>Sangue Próprio (Dragão):</strong> Além dos benefícios normais, recebe as habilidades de um dragão de uma categoria de idade acima da sua.</li>"
            "</ul>"
        ),
        "effects": [
            {
                "name": "Pentalépide de Kryzzaorin (+2 Defesa e +2 CD Arcana)",
                "changes": [
                    {"key": "system.attributes.defesa.bonus", "mode": 2, "value": "2"},
                    {"key": "system.attributes.cd", "mode": 2, "value": "2"},
                ],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Hexalépide Draco-Real",
        "adv": 20,
        "source": "Revista Tormenta20 #20 (p. 18)",
        "icon": "hexalepide",
        "tipo": "esoterico", "preco": 0, "espacos": 1, "defesa": 6, "penalidade": 0,
        "desc": (
            "<p><strong>Artefato · Item Esotérico (1 espaço).</strong> A forma desperta e suprema do Pentalépide, "
            "imbuída com o sopro dos Dragões-Reis de Arton.</p>"
            "<ul>"
            "<li>Fornece <strong>+6 na Defesa</strong>, <strong>+6 na CD de magias arcanas</strong> e <strong>resistência a dragões +6</strong>.</li>"
            "<li>O portador torna-se <strong>imune a efeitos de atordoamento, cansaço, metamorfose e paralisia</strong>.</li>"
            "<li>Se o portador for um dragão, sua <strong>resistência a magia e redução de dano são dobradas</strong>.</li>"
            "</ul>"
        ),
        "effects": [
            {
                "name": "Hexalépide Draco-Real (+6 Defesa e +6 CD Arcana)",
                "changes": [
                    {"key": "system.attributes.defesa.bonus", "mode": 2, "value": "6"},
                    {"key": "system.attributes.cd", "mode": 2, "value": "6"},
                ],
                "transfer": True,
            }
        ],
    },
]

# ---------------------------------------------------------------------------
# CONSUMÍVEIS: CULINÁRIA, ALQUÍMICOS, CATALISADORES E VENENOS (type: "consumivel")
# ---------------------------------------------------------------------------
CONSUMIVEIS = [
    {
        "name": "Bolo de Linhaça",
        "adv": 3,
        "source": "Revista Tormenta20 #03 (p. 15)",
        "icon": "bolo_linhaca",
        "subtipo": "alimentacao", "preco": 5, "espacos": 0.5,
        "desc": (
            "<p><strong>Culinária dos Pequenos.</strong> Bolo acolhedor da Terra dos Pequenos, feito com farinha de linhaça "
            "e decorado com frutas cristalizadas. Massa leve e calórica.</p>"
            "<p>Concede <strong>+2 em Atletismo e Iniciativa</strong> até o fim do dia.</p>"
        ),
        "effects": [
            {
                "name": "Bolo de Linhaça (+2 Atletismo e Iniciativa)",
                "changes": [
                    {"key": "system.pericias.atle.bonus", "mode": 2, "value": "2"},
                    {"key": "system.pericias.inic.bonus", "mode": 2, "value": "2"},
                ],
                "transfer": False,
            }
        ],
    },
    {
        "name": "Cozido de Serpe",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 9)",
        "icon": "cozido_serpe",
        "subtipo": "alimentacao", "preco": 12, "espacos": 0.5,
        "desc": (
            "<p><strong>Culinária Sckharjagar.</strong> Sopa especial preparada por horas para neutralizar o veneno natural da serpe. "
            "Prepará-la exige um teste estendido de Ofício (cozinheiro) CD 20 (3 sucessos antes de 3 falhas; falha envenena por 1d12 PV/rodada por 3 rodadas, Fort CD 20 reduz para 1).</p>"
            "<p>Fornece <strong>+1 em todos os testes de perícia</strong>, cumulativo com outros itens.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Licor de Lágrimas",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 9)",
        "icon": "licor_lagrimas",
        "subtipo": "alimentacao", "preco": 8, "espacos": 0.5,
        "desc": (
            "<p><strong>Culinária Sckharjagar.</strong> Bebida alcoólica forte feita de suco de treckod fermentado, tradicional em Thenarallan.</p>"
            "<p>Fornece <strong>+5 em Vontade</strong>, mas se falhar em algum teste de Vontade enquanto o efeito durar, "
            "fica <em>esmorecido</em> até o efeito do prato acabar.</p>"
        ),
        "effects": [
            {
                "name": "Licor de Lágrimas (+5 Vontade)",
                "changes": [{"key": "system.pericias.vont.bonus", "mode": 2, "value": "5"}],
                "transfer": False,
            }
        ],
    },
    {
        "name": "Treckodimm",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 9)",
        "icon": "treckodimm",
        "subtipo": "alimentacao", "preco": 10, "espacos": 0.5,
        "desc": (
            "<p><strong>Culinária Sckharjagar.</strong> Doce tradicional de mel, farinha de grão-de-bico e polpa de treckod, "
            "servido na casca da fruta.</p>"
            "<p>Revigorante, fornece <strong>resistência a cansaço +2</strong>.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Bomba de Fumaça",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 27)",
        "icon": "bomba_fumaca",
        "subtipo": "alquimico", "preco": 15, "espacos": 0.5,
        "desc": (
            "<p><strong>Preparado Alquímico.</strong> Saco de estopa com pavio contendo pólvora fumígena especial.</p>"
            "<p>Segue as regras da bomba, mas em vez de dano emite uma nuvem de fumaça espessa com <strong>6m de raio</strong> "
            "que dura até o fim da cena. Criaturas a até 1,5m têm <em>camuflagem leve</em> e a partir de 3m têm <em>camuflagem total</em>.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Granada de Bola de Fogo",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 19)",
        "icon": "bomba_fumaca",
        "subtipo": "alquimico", "preco": 150, "espacos": 0.5,
        "desc": (
            "<p>Frasco com líquido avermelhado inflamável oferecido pela Princesa Stridnix como recompensa pelo combate contra a Bruma.</p>"
            "<p>Ao ser arremessada (alcance curto, ação padrão), explode como a magia <em>Bola de Fogo</em> (6d6 de dano de fogo em esfera de 6m de raio, Ref CD 20 reduz à metade).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Pedaço de Língua",
        "adv": 12,
        "source": "Revista Tormenta20 #12 (p. 20)",
        "icon": "pedaco_lingua",
        "subtipo": "catalisador", "preco": 30, "espacos": 0.5,
        "desc": (
            "<p><strong>Catalisador Alquímico</strong> (extraído de sapos gigantes/Opala, CD 18).</p>"
            "<p>Glândulas que fornecem <strong>+1 na CD dos testes de Fortitude</strong> para resistir às suas magias.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Veneno Batráquio",
        "adv": 12,
        "source": "Revista Tormenta20 #12 (p. 20)",
        "icon": "veneno_batraquio",
        "subtipo": "veneno", "preco": 30, "espacos": 0.5,
        "desc": (
            "<p><strong>Veneno de Contato</strong> (extraído da saliva de sapos gigantes, CD 18).</p>"
            "<p>A vítima perde <strong>1d12 PV</strong> e fica <strong>enjoada por 1 rodada</strong> "
            "(Fortitude reduz para perda de 1d6 PV e evita a condição).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Peçonha Flamejante",
        "adv": 14,
        "source": "Revista Tormenta20 #14 (p. 21)",
        "icon": "peconha_flamejante",
        "subtipo": "veneno", "preco": 300, "espacos": 0.5,
        "desc": (
            "<p><strong>Veneno</strong> (extraído de serpes de fogo, CD 24).</p>"
            "<p>A vítima perde <strong>1d12 PV e fica em chamas por rodada durante 3 rodadas</strong> "
            "(Fortitude CD 24 reduz a duração para 1 rodada e evita a condição em chamas).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Soro Supremo",
        "adv": 18,
        "source": "Revista Tormenta20 #18 (p. 25)",
        "icon": "soro_supremo",
        "subtipo": "alquimico", "preco": 0, "espacos": 0.5,
        "desc": (
            "<p><strong>Alquímico Secreto Purista.</strong> Extraído do corpo de um Soldado Superior via teste estendido de "
            "Ofício (alquimista) CD 40 (5 sucessos antes de 3 falhas, 1 dia por teste).</p>"
            "<p>Ingerir uma dose aumenta <strong>permanentemente Força, Destreza ou Constituição em +1</strong> "
            "(escolhido na fabricação). Um personagem só pode se beneficiar de uma dose de Soro Supremo.</p>"
        ),
        "effects": [],
    },
]

# ---------------------------------------------------------------------------
# MATERIAIS ESPECIAIS, MELHORIAS, PODERES E PARCEIROS (type: "poder" / "tesouro")
# ---------------------------------------------------------------------------
PODERES_E_REGRAS = [
    {
        "name": "Material Especial: Vidro Selentino",
        "adv": 1,
        "source": "Revista Tormenta20 #01 e #17 (p. 9)",
        "icon": "vidro_selentino",
        "tipo": "geral",
        "desc": (
            "<p><strong>Material Especial (+T$ 600).</strong> Vidro tão resistente quanto o aço, transparente e refinado, "
            "fabricado pelos mestres vidreiros de Selentine.</p>"
            "<ul>"
            "<li><strong>Arma Corpo a Corpo:</strong> Fornece <strong>+5 em Enganação para fintar</strong>.</li>"
            "<li><strong>Escudo:</strong> Fornece <strong>+1 na margem de ameaça</strong> contra um inimigo que fez ataque corpo a corpo contra você nesta rodada ou na anterior.</li>"
            "<li><strong>Item Esotérico:</strong> Serve como lente, concedendo <strong>+5 em Misticismo para detectar magia</strong>.</li>"
            "</ul>"
        ),
        "effects": [],
    },
    {
        "name": "Habilidade de Arma: Híbrida",
        "adv": 6,
        "source": "Revista Tormenta20 #06 (p. 23) e #09 (p. 29)",
        "icon": "habilidade_hibrida",
        "tipo": "geral",
        "desc": (
            "<p>Uma arma híbrida possui dois ou mais modos de uso (como a <em>Espada Enigma</em> ou a <em>Pistola-Punhal</em>). "
            "Ao usá-la, considere apenas as características do modo ativo e aplique habilidades/efeitos que afetem esse modo.</p>"
            "<p>Trocar de modo normalmente exige uma <strong>ação de movimento</strong> (ou livre com <em>Saque Rápido</em>). "
            "Aplicar melhorias e encantos em uma arma híbrida custa o <strong>dobro do preço em tibares</strong>.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Melhoria de Arma: Guarda",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 27)",
        "icon": "melhoria_guarda",
        "tipo": "geral",
        "desc": (
            "<p><strong>Melhoria para Armas.</strong> Enquanto empunha esta arma, você recebe <strong>+1 na Defesa</strong> "
            "e <strong>+1 em testes contra manobras</strong>.</p>"
            "<p>Esses bônus se acumulam caso use duas armas com guarda; um par de armas com guarda conta como um único item para cálculo de Defesa.</p>"
        ),
        "effects": [
            {
                "name": "Melhoria Guarda (+1 Defesa)",
                "changes": [{"key": "system.attributes.defesa.bonus", "mode": 2, "value": "1"}],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Melhoria de Arma: Tesoura",
        "adv": 11,
        "source": "Revista Tormenta20 #11 (p. 27)",
        "icon": "melhoria_tesoura",
        "tipo": "geral",
        "desc": (
            "<p><strong>Melhoria para Armas (Pré-requisito: arma perfurante).</strong></p>"
            "<p>A lâmina da arma se abre ao penetrar o corpo do alvo e amplia o ferimento: uma criatura atingida por um "
            "<strong>acerto crítico</strong> desta arma fica <strong>sangrando</strong>.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Método Zaratt",
        "adv": 16,
        "source": "Revista Tormenta20 #16 (p. 13)",
        "icon": "metodo_zaratt",
        "tipo": "combate",
        "custo": 2,
        "desc": (
            "<p><strong>Poder de Combate.</strong> <em>Pré-requisitos:</em> proficiente com katar, Briga ou Estilo Desarmado, "
            "Esquiva, Foco em Arma (ataque desarmado ou katar), treinamento com Zaratt em Ghallystrix.</p>"
            "<p>Você pode usar habilidades exclusivas para ataques desarmados (como <em>Golpe Relâmpago</em>) com um katar. "
            "Além disso, se tiver bônus em ataque ou dano para ataque desarmado ou katar (como Foco em Arma), aplica a ambos "
            "(sem acumular bônus do mesmo poder).</p>"
            "<p>Finalmente, se acertar o mesmo alvo com um ataque com katar e um ataque desarmado no mesmo turno, pode gastar "
            "<strong>2 PM</strong> para fazer um ataque adicional com katar, somando o dano fixo do seu ataque desarmado ao dano desse ataque.</p>"
        ),
        "effects": [],
    },
    {
        "name": "Material Especial: Quitina Razza",
        "adv": 19,
        "source": "Revista Tormenta20 #19 (p. 21)",
        "icon": "quitina_razza",
        "tipo": "geral",
        "desc": (
            "<p><strong>Material Especial</strong> (obtido ao abater um Razza'kham, CD 32 para extrair).</p>"
            "<ul>"
            "<li><strong>Arma (1 peça):</strong> Sempre que rolar o resultado máximo em um dado do dano básico da arma, role um dado extra, repetindo a cada resultado máximo.</li>"
            "<li><strong>Armadura Leve / Escudo (1 peça):</strong> Concede <strong>+2 em Percepção</strong> e aumenta o bônus na Defesa em <strong>+1</strong>.</li>"
            "<li><strong>Armadura Pesada (3 peças):</strong> Concede <strong>+5 em Percepção</strong> e aumenta o bônus na Defesa em <strong>+2</strong>.</li>"
            "<li><strong>Item Esotérico (1 peça):</strong> Sempre que rolar o resultado máximo em um dado do dano básico da magia, role um dado extra, repetindo a cada resultado máximo.</li>"
            "</ul>"
        ),
        "effects": [],
    },
    # --- PARCEIROS DA CAMPANHA ---
    {
        "name": "Parceiro: Safira (Ajudante)",
        "adv": 1,
        "source": "Revista Tormenta20 #01–#17",
        "icon": "parceiro_aliado",
        "tipo": "geral",
        "desc": (
            "<p><strong>Parceira Ajudante (Iniciante).</strong> A jovem vidreira de Selentine acompanha o grupo desde o início da campanha.</p>"
            "<p>Fornece <strong>+2 em Atuação e Ofício (artesão)</strong>, além de <strong>+2 em Diplomacia</strong> ao lidar com artesãos e moradores das Uivantes.</p>"
        ),
        "effects": [
            {
                "name": "Parceira Safira (+2 Atuação)",
                "changes": [{"key": "system.pericias.atua.bonus", "mode": 2, "value": "2"}],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Parceiro: Zaldrin Grymnix (Pesquisador Dracônico)",
        "adv": 1,
        "source": "Revista Tormenta20 #01–#17",
        "icon": "parceiro_aliado",
        "tipo": "geral",
        "desc": (
            "<p><strong>Parceiro Ajudante (Veterano).</strong> Estudioso das alterações climáticas causadas pelos Dragões-Reis.</p>"
            "<p>Fornece <strong>+2 em Conhecimento e Misticismo</strong> (sobe para +4 em testes relacionados a dragões e clima mágico).</p>"
        ),
        "effects": [
            {
                "name": "Parceiro Zaldrin (+2 Conhecimento e Misticismo)",
                "changes": [
                    {"key": "system.pericias.conh.bonus", "mode": 2, "value": "2"},
                    {"key": "system.pericias.mist.bonus", "mode": 2, "value": "2"},
                ],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Parceiro: Dame Lia (Guardiã Cerúlea)",
        "adv": 5,
        "source": "Revista Tormenta20 #05–#10",
        "icon": "parceiro_aliado",
        "tipo": "geral",
        "desc": (
            "<p><strong>Parceira Guardiã (Veterana).</strong> Cavaleira Cerúlea medusa de lealdade inabalável.</p>"
            "<p>Fornece <strong>+3 na Defesa</strong> enquanto luta ao lado do grupo.</p>"
        ),
        "effects": [
            {
                "name": "Parceira Dame Lia (+3 Defesa)",
                "changes": [{"key": "system.attributes.defesa.bonus", "mode": 2, "value": "3"}],
                "transfer": True,
            }
        ],
    },
    {
        "name": "Parceiro: Serpe de Fogo (Montaria)",
        "adv": 14,
        "source": "Revista Tormenta20 #14 (p. 21)",
        "icon": "parceiro_aliado",
        "tipo": "geral",
        "desc": (
            "<p><strong>Parceiro Montaria (Grande).</strong> Dracofera de Sckharshantallas.</p>"
            "<ul>"
            "<li><strong>Iniciante:</strong> Seu deslocamento muda para 12m e você recebe deslocamento de voo 12m.</li>"
            "<li><strong>Veterano:</strong> Deslocamento de voo muda para 18m e você pode fazer uma ação de movimento extra por turno (apenas para se deslocar).</li>"
            "<li><strong>Mestre:</strong> Deslocamento de voo muda para 24m e você pode gastar 1 PM e uma reação para usar <em>Sangue Ardente</em>.</li>"
            "</ul>"
        ),
        "effects": [],
    },
    {
        "name": "Parceiro: Tannara (Guardiã das Uivantes)",
        "adv": 17,
        "source": "Revista Tormenta20 #17 (p. 27)",
        "icon": "parceiro_aliado",
        "tipo": "geral",
        "desc": (
            "<p><strong>Parceira Guardiã (Mestre).</strong> Caçadora kallyanach das Montanhas Uivantes montada em Katja.</p>"
            "<p>Fornece <strong>+4 na Defesa e +4 em Sobrevivência</strong>, além de ignorar terreno difícil em ambientes árticos.</p>"
        ),
        "effects": [
            {
                "name": "Parceira Tannara (+4 Defesa e +4 Sobrevivência)",
                "changes": [
                    {"key": "system.attributes.defesa.bonus", "mode": 2, "value": "4"},
                    {"key": "system.pericias.sobr.bonus", "mode": 2, "value": "4"},
                ],
                "transfer": True,
            }
        ],
    },
]
