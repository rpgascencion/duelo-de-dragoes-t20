# -*- coding: utf-8 -*-
"""
Todos os 15 Perigos Complexos (type: "hazard") da campanha Revista Tormenta20: Duelo de Dragões (#01 a #20).
"""

HAZARDS = [
    {
        "name": "Jornada pelos Esgotos (Perigo Complexo)",
        "adv": 1, "nd": "1/2", "token": "hazard_esgotos",
        "source": "Revista Tormenta20 #01 — Inverno Inesperado",
        "goal": "<p>Encontrar a vidreira Safira nos esgotos labirínticos de Selentine.</p>",
        "effects": (
            "<p>O grupo precisa acumular <strong>três sucessos na ação Explorar</strong> para encontrar Safira. "
            "Cada rodada conta como alguns minutos de busca e expõe os heróis a vapores tóxicos, causando "
            "<strong>1 ponto de dano de veneno</strong> (evitado com <em>Prender a Respiração</em>). "
            "Sem fonte de luz, os heróis têm –2 nos testes.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Explorar (Sobrevivência CD 12):</strong> Orienta-se pelos corredores; cada sucesso aproxima o grupo de Safira.</li>"
            "<li><strong>Prender a Respiração (Fortitude CD 12):</strong> Evita o dano de veneno da rodada.</li>"
            "<li><strong>Prever o Caminho (Intuição CD 12):</strong> Conta como 1 sucesso em Explorar (apenas se já tiver falhado em Explorar, 1x por personagem).</li>"
            "<li><strong>Procurar Rastros (Investigação CD 12):</strong> Concede +2 no próximo teste de Explorar de um aliado.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Fuga da Torre (Perigo Complexo)",
        "adv": 1, "nd": "1", "token": "hazard_torre",
        "source": "Revista Tormenta20 #01 — Inverno Inesperado",
        "goal": "<p>Sair vivo da torre de Zaldrin antes que ela desmorone sobre o grupo.</p>",
        "effects": (
            "<p>Cada personagem precisa acumular <strong>três sucessos na ação Fugir</strong>. "
            "No final de cada rodada, escombros caem sobre quem ainda estiver na torre, causando "
            "<strong>1d6 pontos de dano de impacto</strong>.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Fugir (Atletismo ou Sobrevivência CD 15):</strong> Aproxima-se da saída; superar por 10+ conta como 2 sucessos.</li>"
            "<li><strong>Encontrar Rota (Conhecimento ou Percepção CD 15):</strong> Concede +5 no próximo teste para fugir.</li>"
            "<li><strong>Carregar Alguém (Atletismo CD 20):</strong> Conta como 1 sucesso de Fugir para você e para um aliado com o mesmo número de sucessos.</li>"
            "<li><strong>Guiar (Diplomacia CD 15):</strong> Fornece +5 ao próximo teste de um aliado.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Obter Recursos (Perigo Complexo)",
        "adv": 2, "nd": "1", "token": "hazard_recursos",
        "source": "Revista Tormenta20 #02 — Uma Chama na Escarcha",
        "goal": "<p>Coletar cinco recursos (água, comida e lenha) nos ermos congelados para o acampamento.</p>",
        "effects": (
            "<p>O grupo precisa obter <strong>5 recursos</strong>. Falhar por 5 ou mais faz perder <strong>1d6 PV</strong>. "
            "Cada recurso encontrado de um tipo aumenta a CD daquele tipo em +2 cumulativamente. "
            "Ao fim de cada rodada, cada personagem sofre <strong>1d6 de dano de frio</strong> "
            "(Fort CD 15 +1 por teste anterior reduz à metade; dano recuperado apenas ao fim do perigo ou com Aquecer).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Encontrar Recursos (Sobrevivência CD 15):</strong> Escolha água, comida ou lenha; sucesso coleta 1 unidade.</li>"
            "<li><strong>Aquecer (Sobrevivência CD 15):</strong> Recupera dano de frio sofrido no perigo e concede +2 na próxima Fortitude contra o frio.</li>"
            "<li><strong>Ajudar (Varia CD 10):</strong> Auxilia um aliado conforme regras padrão.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Avalanche Menor (Perigo Complexo)",
        "adv": 2, "nd": "1", "token": "hazard_avalanche",
        "source": "Revista Tormenta20 #02 — Uma Chama na Escarcha",
        "goal": "<p>Escapar da avalanche nas encostas congeladas.</p>",
        "effects": (
            "<p>Cada personagem precisa de <strong>três sucessos na ação Fugir</strong> (progresso individual). "
            "Cada rodada causa <strong>1d6 pontos de dano de impacto</strong> (Reflexos CD 15 reduz à metade). "
            "Um personagem que acumule <strong>três falhas fica inconsciente</strong>.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Fugir (Atletismo ou Sobrevivência CD 15):</strong> Avança para longe da avalanche.</li>"
            "<li><strong>Ajudar Aliado (Atletismo CD 15):</strong> Concede +2 no próximo teste de um companheiro.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Jornada nos Ermos Gelados (Perigo Complexo)",
        "adv": 3, "nd": "1", "token": "hazard_ermos",
        "source": "Revista Tormenta20 #03 — Maldição Álgida",
        "goal": "<p>Alcançar a Terra dos Pequenos atravessando os ermos gelados.</p>",
        "effects": (
            "<p>Jornada pelos Ermos curta (Tormenta20, p. 320): exige <strong>3 sucessos</strong> para avançar "
            "com <strong>CD 20</strong> pelos rigores do gelo. Cada falha faz os personagens perderem <strong>1d6 PV</strong>.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Avançar (Sobrevivência CD 20):</strong> Guia o grupo pelos ermos rumo à Terra dos Pequenos.</li>"
            "<li><strong>Ajudar (Varia CD 10):</strong> Concede bônus ao teste de Avançar.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Céus Hostis (Perigo Complexo)",
        "adv": 6, "nd": "4", "token": "hazard_ceus",
        "source": "Revista Tormenta20 #06 — Promessas Sopradas na Brisa",
        "goal": "<p>Cruzar o espaço aéreo até o Castelo Monteclaro a bordo da carruagem aérea sem ser abatido pelos puristas.</p>",
        "effects": (
            "<p>O grupo precisa passar em <strong>7 testes de Navegar</strong>. A cada falha, uma patrulha purista em terra "
            "detecta a carruagem e dispara armas de cerco: cada personagem sofre <strong>2d6 de dano</strong> "
            "(1–2 fogo, 3–4 impacto, 5–6 perfuração; Reflexos CD 15 evita).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Navegar (Pilotagem ou Sobrevivência CD 20):</strong> Auxilia Dame Lia na navegação aérea.</li>"
            "<li><strong>Vigiar os Céus (Percepção CD 20):</strong> Concede +2 no próximo teste de Navegar ou Reflexos do grupo.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Deslizamento na Garganta do Troll (Perigo Complexo)",
        "adv": 6, "nd": "4", "token": "hazard_deslizamento",
        "source": "Revista Tormenta20 #06 — Promessas Sopradas na Brisa",
        "goal": "<p>Escapar dos escombros na Garganta do Troll antes de serem soterrados.</p>",
        "effects": (
            "<p>O grupo tem <strong>5 rodadas</strong> para se afastar. Ao final da 5ª rodada:</p>"
            "<ul>"
            "<li><strong>0 a 2 sucessos (Zona de Soterramento):</strong> Sofre 16d6 de dano de impacto e fica soterrado (imóvel, 1d6/rodada).</li>"
            "<li><strong>3 a 4 sucessos (Zona de Deslizamento):</strong> Sofre 8d6 de dano de impacto.</li>"
            "<li><strong>5+ sucessos:</strong> Escapa ileso.</li>"
            "</ul>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Correr (Atletismo ou Acrobacia CD 20):</strong> Obtém 1 sucesso individual.</li>"
            "<li><strong>Carregar Outro (Atletismo CD 25):</strong> Obtém 1 sucesso para si e para um aliado/cavaleiro.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Tempestade Fluvial (Perigo Complexo)",
        "adv": 8, "nd": "8", "token": "hazard_tempestade",
        "source": "Revista Tormenta20 #08 — Águas Turvas",
        "goal": "<p>Sobreviver à fúria das águas e ventos a bordo do Tritão Sorridente por 1d6+6 rodadas.</p>",
        "effects": (
            "<p>No início de cada turno, cada personagem faz um teste de <strong>Reflexos (CD 20 + 1d6 rolado por rodada)</strong> "
            "para evitar ondas gigantes. Falha causa <strong>4d6 de dano de impacto</strong>; falha por 10+ joga o personagem no rio "
            "(na água, falha automaticamente contra ondas).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Manobrar o Navio (Pilotagem ou Sobrevivência CD 22):</strong> Reduz a CD da rodada seguinte em –2.</li>"
            "<li><strong>Resgatar Tripulante (Atletismo CD 20):</strong> Puxa um aliado ou NPC de volta ao convés.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Jornada para Tyros (Perigo Complexo)",
        "adv": 10, "nd": "9", "token": "hazard_tyros",
        "source": "Revista Tormenta20 #10 — Castelo Escarlate",
        "goal": "<p>Atravessar a fronteira escaldante até Tyros sob a influência climática de Sckhar.</p>",
        "effects": (
            "<p>O grupo precisa realizar <strong>7 testes</strong>. Para cada falha, os personagens perdem <strong>2d8 PV</strong> "
            "(cansaço/desgaste, curável apenas 1 dia após o fim da jornada). Acumular <strong>3 falhas</strong> reduz os PM máximos "
            "em –1 por nível até descansarem em Tyros.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Avançar (Sobrevivência CD 25):</strong> Conduz o grupo pela fronteira de Trebuck.</li>"
            "<li><strong>Resistir ao Calor (Fortitude CD 25):</strong> Evita a perda de PV em caso de falha na rodada.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Jornada para Thenarallan (Perigo Complexo)",
        "adv": 11, "nd": "10", "token": "hazard_thenarallan",
        "source": "Revista Tormenta20 #11 — Bruma Ardente",
        "goal": "<p>Chegar a Thenarallan em segurança sob o calor opressivo de Sckharshantallas.</p>",
        "effects": (
            "<p>O grupo precisa obter <strong>3 sucessos na ação Avançar</strong>. Para cada falha, cada personagem perde "
            "<strong>3d6 PV</strong> por desgaste térmico (curável apenas após descanso completo na cidade).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Avançar (Sobrevivência CD 26):</strong> Abre caminho pelo terreno árido e escaldante.</li>"
            "<li><strong>Ajudar (Varia CD 15):</strong> Concede bônus ao guia da expedição.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Apagar o Incêndio (Perigo Complexo)",
        "adv": 12, "nd": "11", "token": "hazard_incendio",
        "source": "Revista Tormenta20 #12 — A Casa Oculta",
        "goal": "<p>Apagar o incêndio alquímico e salvar a plantação de treckod de Allinthonarid.</p>",
        "effects": (
            "<p>O grupo precisa acumular <strong>5 sucessos</strong> antes que o pomar seja consumido. "
            "No início de cada rodada, cada personagem faz <strong>Fortitude CD 25</strong> ou perde <strong>3d6 PV</strong> "
            "por sufocamento com a fumaça (efeito de metabolismo).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Água Mágica (Vontade CD 20 + PM):</strong> Magias como <em>Controlar Água</em>, <em>Sopro das Uivantes</em> ou <em>Tempestade Divina</em> contam como sucessos automáticos ou múltiplos.</li>"
            "<li><strong>Abafar as Chamas (Atletismo ou Sobrevivência CD 25):</strong> Combate o fogo diretamente.</li>"
            "<li><strong>Coordenar Voluntários (Diplomacia ou Guerra CD 25):</strong> Concede +2 nos testes de todos os aliados na próxima rodada.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Exposição no Museu de Durtras (Perigo Complexo)",
        "adv": 14, "nd": "13", "token": "hazard_museu",
        "source": "Revista Tormenta20 #14 — Contos de Durtras",
        "goal": "<p>Encontrar o ladrão infiltrado e arrecadar doações durante o evento beneficente (5 rodadas).</p>",
        "effects": (
            "<p>Dura <strong>5 rodadas</strong>. O grupo precisa de <strong>5 sucessos em Pega Ladrão</strong> antes do fim "
            "(3 falhas ou fim do tempo = surpreendidos na Cena 3). Cada sucesso em <em>Dourar a Pílula</em> aumenta a recompensa "
            "em +T$ 5.000 (3 falhas anulam o bônus financeiro). Cada falha custa <strong>1d6 PM</strong> pela tensão social.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Pega Ladrão (Investigação CD 30):</strong> Identifica o nobre suspeito entre os convidados.</li>"
            "<li><strong>Dourar a Pílula (Diplomacia, Enganação ou Intimidação CD 30):</strong> Aumenta a arrecadação em +T$ 5.000.</li>"
            "<li><strong>Ajudar (Varia CD 10):</strong> Investigação/Percepção para Pega Ladrão; perícias sociais para Dourar a Pílula.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Presentes para Sckhar (Perigo Complexo)",
        "adv": 16, "nd": "14", "token": "hazard_presentes",
        "source": "Revista Tormenta20 #16 — Coroa de Fogo",
        "goal": "<p>Vasculhar os mercados de Ghallystrix para conseguir um presente digno do Dragão-Rei para cada herói.</p>",
        "effects": (
            "<p>Se o grupo acumular <strong>3 falhas</strong>, os nobres compram todos os itens dignos e a frustração faz cada "
            "personagem perder <strong>1 PM por nível</strong> (recuperados apenas no fim da aventura).</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Adquirir (Nobreza CD 30, +5 por presente adicional):</strong> Encontra o presente perfeito (custo 1d10 × T$ 2.000).</li>"
            "<li><strong>Garimpar Pechinchas (Investigação CD 30):</strong> Reduz em 10% o preço do próximo item (cumulativo com Pechinchar).</li>"
            "<li><strong>Pechinchar (Diplomacia CD 30):</strong> Reduz em 10% o preço (+5% a cada 5 pontos acima da CD).</li>"
            "<li><strong>Localizar Alvo (Investigação CD 30):</strong> Localiza um nobre que acabou de comprar um presente perfeito.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Jornada Subaquática (Perigo Complexo)",
        "adv": 18, "nd": "16", "token": "hazard_subaquatica",
        "source": "Revista Tormenta20 #18 — Das Nuvens Para o Mar",
        "goal": "<p>Navegar pelas águas abissais repletas de monstros até o santuário de Benthos, Dragão-Rei dos Mares.</p>",
        "effects": (
            "<p>Cada personagem precisa acumular <strong>3 avanços</strong>. No início de cada rodada, role 1d6: "
            "1–2 nada acontece; 3–6 um monstro marinho ataca o grupo e desaparece na escuridão. "
            "Acumular <strong>3 falhas</strong> separa o personagem do grupo.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Nadar (Atletismo CD 30):</strong> Obtém 1 avanço.</li>"
            "<li><strong>Carregar Aliado (Atletismo CD 40):</strong> Obtém 1 avanço para si e para um aliado.</li>"
            "<li><strong>Apressar (Atletismo CD 50, exige 1+ avanço):</strong> Sucesso dá 2 avanços; falha perde 1 avanço.</li>"
            "<li><strong>Prever Caminho (Percepção CD 10):</strong> Funciona como teste de Ajudar para acompanhar Lauss.</li>"
            "</ul>"
        ),
    },
    {
        "name": "Vagalhão Kobold (Perigo Complexo)",
        "adv": 19, "nd": "18", "token": "hazard_vagalhao",
        "source": "Revista Tormenta20 #19 — As Trevas Jazem Além da Floresta",
        "goal": "<p>Sobreviver ao frenesi selvagem do Vagalhão Kobold durante 1d6+3 rodadas.</p>",
        "effects": (
            "<p>No início do turno, cada personagem faz <strong>Fortitude (CD 40 + 1d10 rolado por rodada; falha automática se caído)</strong> "
            "ou sofre <strong>12d12 de dano de corte</strong> (falha por 5+ derruba; armadura fica avariada; sem armadura sofre +2d12). "
            "Ao fim de cada rodada, role 1d6 por item mágico vestido/empunhado (1d4 se caído): num 1, é roubado pelo vagalhão "
            "(recuperável depois com Sobrevivência CD 35 + duração, 25% destruído). Conta como enxame.</p>"
        ),
        "actions": (
            "<ul>"
            "<li><strong>Resistir à Maré (Fortitude CD 40 + 1d10):</strong> Evita ser engolfado e derrubado pela horda.</li>"
            "<li><strong>Dispersar em Área (Magia/Ataque de Área):</strong> Dano em área reduz temporariamente a intensidade do vagalhão.</li>"
            "</ul>"
        ),
    },
]
