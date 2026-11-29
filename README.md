# Revista Tormenta20: Duelo de Dragões (T20)

Adaptação completa para **Foundry VTT (v13 e v14)** e sistema **Tormenta20 (1.5+)** da campanha **Duelo de Dragões** (*Revista Tormenta20 #01 a #20*, do 1º ao 20º nível).

> **Aviso Legal:** Este conteúdo **não é oficial da Jambô Editora**, não possui fins lucrativos e todos os direitos autorais sobre *Tormenta20*, *Revista Tormenta20* e *Duelo de Dragões* pertencem integralmente à **Jambô Editora** e seus respectivos autores e artistas. Material produzido exclusivamente para fins de estudo e aprendizado, sem uso comercial liberado.

---

## Instalação no Foundry VTT

No menu **Módulos Complementares → Instalar Módulo**, cole a URL de manifesto abaixo:

```text
https://raw.githubusercontent.com/rpgascencion/duelo-de-dragoes-t20/main/module.json
```

---

## O que está incluído

Todos os **5 compêndios** ficam organizados dentro da pasta **Revista Tormenta20: Duelo de Dragões**, com **100% de assets locais em `.webp`** (zero links externos quebrados e sem precisar copiar pastas manuais):

1. **Duelo de Dragões — Aventuras (Importar)** (`Adventure`)
   - Todas as **20 Aventuras** (*Edição #01: Inverno Inesperado* até *Edição #20: Duelo de Dragões*) com capas oficiais, resumo, pastas organizadas e o botão nativo **"Importar Aventura"** de 1 clique!
2. **Duelo de Dragões — Ameaças e Perigos** (`Actor`)
   - Todas as ameaças e NPCs das **Edições #01 a #20**, incluindo **Uriel D'ohr Vousharr** (#07), **Trishantyr**, **Stridnix**, **Khirollandra**, **Mojo'sarindi**, **Ullgrivizztan**, **Lyuba**, **Edauros**, e todos os **Seis Dragões-Reis** (*Sckhar*, *Benthos*, *Hydora*, *Mzzileyn*, *Zadbblein* e *Beluhga* em suas três formas!).
   - Todos os **15 Perigos Complexos** nativos (`type: "hazard"`) da campanha.
   - **163 tokens locais em `.webp`** — utilizando os **129 tokens oficiais da Jambô Editora** (das pastas oficiais de Extras #01–#19, já com molduras oficiais T20 por tamanho e efeito pop-out) + tokens oficiais com moldura T20 para as 19 criaturas sem token avulso e os 15 Perigos Complexos.
3. **Duelo de Dragões — Itens, Armas e Poderes** (`Item` — **41 documentos em 6 pastas**)
   - **Armas Exclusivas:** *Espada Enigma* (com efeitos automáticos das formas Escudo/Lua/Pilar e ícone próprio), *Lança do Guerreiro Dragão*, *Pistola-Punhal*, *Katar* e *Arpão*.
   - **Equipamentos, Acessórios e Artefatos:** *Casaco Braseiro*, *Cetro do Poder Usurpado* (com Raio Arcano embutido e efeitos dracônicos completos), *Coroa das Serpes*, *Pentalépide de Kryzzaorin* e *Hexalépide Draco-Real*.
   - **Culinária, Alquímicos, Catalisadores e Venenos:** *Bolo de Linhaça*, *Cozido de Serpe*, *Licor de Lágrimas*, *Treckodimm*, *Bomba de Fumaça*, *Granada de Bola de Fogo*, *Pedaço de Língua*, *Veneno Batráquio*, *Peçonha Flamejante* e *Soro Supremo*.
   - **Materiais Especiais, Melhorias, Poderes e Parceiros:** *Vidro Selentino*, *Quitina Razza*, *Guarda*, *Tesoura*, *Habilidade Híbrida*, *Método Zaratt* e parceiros da campanha (*Safira*, *Zaldrin*, *Dame Lia*, *Serpe de Fogo*, *Tannara*).
   - **Raça — Naidora (Edição #06):** item `type: "race"` completo com `grants` automáticos (*Alma das Nuvens*, *Asas Emplumadas* e *Sentidos Élficos*).
   - **Distinção — Cavaleiro Cerúleo (Edição #06):** todos os 6 poderes com `rolltags` (`@CavaleiroCeruleo`) e Active Effects (*Voar é Viver*, *Investida Cerúlea*, *Acrobacia Aérea*, *Criar o Firmamento*, *Nuvem de Aço* e *Proteger Sempre*).
   - Active Effects automatizados e compatibilidade transparente para **Foundry v13 e v14** (`scripts/compat-v14.mjs`).
4. **Duelo de Dragões — Mapas e Cenas** (`Scene`)
   - **65 mapas táticos** cobrindo todas as 20 Edições (#01 a #20) em `.webp` com grade métrica (`1,5m`):
     - Todos os **56 mapas táticos oficiais da Jambô Editora** (#01 a #19, versões limpas sem grid + versão Mestre do Covil dos Cultistas, incluindo *Navio Tritão*, *Porto/Arena/Salão de Fross*, *Praça de Tyros*, *Acampamento/Masmorra/Templo de Thenarallan*, *Casa Oculta/Plantação/Pântano*, *Museu/Ateliê de Durtras*, *Térreo/Subsolo/Laboratório do Forte Curanthor*, *Sala do Trono de Sckhar*, *Clareira/Acampamento/Trilha #17*, *Pico de Hydora*, *Fundo do Mar de Benthos*, *Floresta de Zadbblein* e *Covil de Mzzileyn*).
     - **7 cenas extras com paredes e iluminação pré-configuradas** (*Prisma Prudente*, *Estalagem dos Pequenos*, *Porão da Estalagem*, *Ermos Gelados*, *Carruagem Aérea*, *Cabana na Floresta* e *Floresta Sombria*).
     - **2 mapas épicos para a Edição #20** (*Palácio de Gelo de Beluhga* e *Arena Final: Duelo de Dragões*).
5. **Duelo de Dragões — Diários e Handouts** (`JournalEntry`)
   - **24 diários** com o Guia Geral dos 4 Patamares, notas de aventura importadas (#01 e #02) e **29 handouts oficiais ilustrados em `.webp`** (*4 Cartas no Alojamento*, *Jogo da Concha*, *Terra dos Pequenos*, *Carta da Cerise*, *Aparelho de Mana*, *Vista de Villent*, *Garganta do Troll*, *Brasão dos Cavaleiros Cerúleos*, *Castelo Monteclaro*, *Pentalépide*, *Carta para o Barão*, *Katar*, todas as *6 Correspondências de Edauros* em alta resolução, *Dia do Tributo*, *Montanha da Tempestade*, *Cena da Caverna* e *Hexalépide Draco-Real*).
