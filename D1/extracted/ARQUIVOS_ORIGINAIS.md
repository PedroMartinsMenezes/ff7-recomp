# Arquivos originais do Final Fantasy VII (PSX) – Disco 1

Classificação dos 3.377 arquivos da pasta `original/`. Para o que foi extraído deles, veja o [README](README.md).

Clique no título de uma seção para abri-la ou fechá-la.

<details open>
<summary><b>Como ler</b></summary>

- **Formato:** "LZS" e "GZIP" são compactações; o restante indica o tipo de conteúdo.
- **¹** marca descrições deduzidas do nome do arquivo, sem confirmação no conteúdo.
- **Nomes de inimigos** vêm de `BATTLE/SCENE.BIN`, e os **nomes de cenários entre aspas** vêm dos textos do próprio arquivo, em inglês e com a grafia do jogo.
- **Músicas nº** é o número usado em `audio/musica/`.
- Onde o conteúdo não foi reconhecido, a descrição diz "não identificado".

</details>

<details open>
<summary><b>Resumo por categoria</b></summary>

| Categoria | Arquivos |
|---|---:|
| Modelo 3D | 1.235 |
| Imagem | 785 |
| Script e dados | 718 |
| Efeito visual | 289 |
| Outro | 237 |
| Vídeo | 51 |
| Programa | 29 |
| Dados | 21 |
| Áudio | 10 |
| Configuração | 2 |
| **Total** | **3.377** |

</details>

<details open>
<summary><b>Resumo por pasta</b></summary>

| Pasta | Conteúdo | Arquivos |
|---|---|---:|
| [BATTLE](#battle) | Sistema de batalha | 7 |
| [ENEMY1](#enemy1) | Modelos de inimigos 0 a 59 | 60 |
| [ENEMY2](#enemy2) | Modelos de inimigos 60 a 119 | 60 |
| [ENEMY3](#enemy3) | Modelos de inimigos 120 a 179 | 60 |
| [ENEMY4](#enemy4) | Modelos de inimigos 180 a 239 | 60 |
| [ENEMY5](#enemy5) | Modelos de inimigos 240 a 299 | 60 |
| [ENEMY6](#enemy6) | Inimigos 300 a 369 e personagens do grupo | 93 |
| [FIELD](#field) | Cenários de exploração | 2.374 |
| [INIT](#init) | Dados centrais e fonte | 3 |
| [MAGIC](#magic) | Magias, invocações e ataques | 318 |
| [MENU](#menu) | Menus e retratos | 26 |
| [MINI](#mini) | Minigames | 38 |
| [MINT](#mint) | Identificação do disco | 2 |
| [MOVIE](#movie) | Filmes e telas | 72 |
| [Raiz](#raiz) | Arquivos de partida | 2 |
| [SOUND](#sound) | Instrumentos e efeitos sonoros | 5 |
| [STAGE1](#stage1) | Cenários de batalha 0 a 49 | 53 |
| [STAGE2](#stage2) | Cenários de batalha 50 a 89 | 40 |
| [STARTUP](#startup) | Tela inicial da Sony | 1 |
| [WORLD](#world) | Mapa-múndi | 43 |

A categoria indica o conteúdo principal. Muitos arquivos misturam tipos: os `.DAT` de `FIELD`, por exemplo, também guardam músicas.

</details>

<details id="battle">
<summary><b>BATTLE</b> – Sistema de batalha (7 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `BATTLE/BATINI.X` | Programa | Código MIPS, GZIP | Inicialização da batalha¹ |
| `BATTLE/BATRES.X` | Programa | Código MIPS, GZIP | Resultado e fim da batalha¹ |
| `BATTLE/BATTLE.X` | Programa | Código MIPS, GZIP | Módulo principal do sistema de batalha |
| `BATTLE/BROM.X` | Programa | Código MIPS, GZIP | Módulo auxiliar da batalha; função exata não identificada |
| `BATTLE/CO.BIN` | Imagem | Blocos GZIP (textura e dados) | Texturas gerais de batalha, com 14 paletas |
| `BATTLE/SCENE.BIN` | Dados | 256 blocos GZIP | Formações de batalha: atributos, nomes, ataques e IA dos inimigos |
| `BATTLE/TITLE.BIN` | Imagem | Imagem, GZIP | Tela de título com o logotipo Final Fantasy VII |

</details>

<details id="enemy1">
<summary><b>ENEMY1</b> – Modelos de inimigos 0 a 59 (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY1/ENEMY000.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY001.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY002.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY003.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY004.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY005.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY006.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY007.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY008.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY009.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado aos personagens do grupo |
| `ENEMY1/ENEMY010.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Diamond Weapon |
| `ENEMY1/ENEMY011.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ruby Weapon |
| `ENEMY1/ENEMY012.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ruby's Tentacle |
| `ENEMY1/ENEMY013.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Emerald Weapon. Tem textura TIM |
| `ENEMY1/ENEMY014.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Leg |
| `ENEMY1/ENEMY015.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Eye. Tem textura TIM |
| `ENEMY1/ENEMY016.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: MP |
| `ENEMY1/ENEMY017.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guard Hound |
| `ENEMY1/ENEMY018.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mono Drive |
| `ENEMY1/ENEMY019.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grunt. Tem textura TIM |
| `ENEMY1/ENEMY020.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: 1st Ray |
| `ENEMY1/ENEMY021.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sweeper |
| `ENEMY1/ENEMY022.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guard Scorpion |
| `ENEMY1/ENEMY023.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grashtrike |
| `ENEMY1/ENEMY024.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Rocket Launcher |
| `ENEMY1/ENEMY025.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Whole Eater |
| `ENEMY1/ENEMY026.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chuse Tank |
| `ENEMY1/ENEMY027.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Blugu |
| `ENEMY1/ENEMY028.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hedgehog Pie |
| `ENEMY1/ENEMY029.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Smogger |
| `ENEMY1/ENEMY030.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Special Combatant. Tem textura TIM |
| `ENEMY1/ENEMY031.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Blood Taste |
| `ENEMY1/ENEMY032.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Proto Machinegun |
| `ENEMY1/ENEMY033.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Air Buster |
| `ENEMY1/ENEMY034.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Vice |
| `ENEMY1/ENEMY035.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Corneo's Lackey. Idêntico a `ENEMY1/ENEMY036.LZS` e mais 3 |
| `ENEMY1/ENEMY036.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Scotch. Idêntico a `ENEMY1/ENEMY035.LZS` e mais 3 |
| `ENEMY1/ENEMY037.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Aps |
| `ENEMY1/ENEMY038.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sahagin. Tem textura TIM |
| `ENEMY1/ENEMY039.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ceasar |
| `ENEMY1/ENEMY040.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Eligor |
| `ENEMY1/ENEMY041.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ghost |
| `ENEMY1/ENEMY042.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cripshay |
| `ENEMY1/ENEMY043.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Deenglow |
| `ENEMY1/ENEMY044.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hell House |
| `ENEMY1/ENEMY045.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hell House |
| `ENEMY1/ENEMY046.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Aero Combatant |
| `ENEMY1/ENEMY047.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Aero Combatant |
| `ENEMY1/ENEMY048.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Reno. Tem textura TIM. Idêntico a `ENEMY3/ENEMY127.LZS` e mais 2 |
| `ENEMY1/ENEMY049.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado |
| `ENEMY1/ENEMY050.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Warning Board. Tem textura TIM |
| `ENEMY1/ENEMY051.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Machine Gun |
| `ENEMY1/ENEMY052.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Laser Cannon |
| `ENEMY1/ENEMY053.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hammer Blaster |
| `ENEMY1/ENEMY054.LZS` | Outro | LZS (conteúdo mínimo) | Sem modelo útil; número reservado |
| `ENEMY1/ENEMY055.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sword Dance. Tem textura TIM |
| `ENEMY1/ENEMY056.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: SOLDIER:3rd |
| `ENEMY1/ENEMY057.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mighty Grunt |
| `ENEMY1/ENEMY058.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mighty Grunt |
| `ENEMY1/ENEMY059.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Moth Slasher |

</details>

<details id="enemy2">
<summary><b>ENEMY2</b> – Modelos de inimigos 60 a 119 (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY2/ENEMY060.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grenade Combatant. Idêntico a `ENEMY2/ENEMY094.LZS` e mais 1 |
| `ENEMY2/ENEMY061.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Brain Pod |
| `ENEMY2/ENEMY062.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Vargid Police |
| `ENEMY2/ENEMY063.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Zenene. Tem textura TIM |
| `ENEMY2/ENEMY064.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sample:H0512 |
| `ENEMY2/ENEMY065.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sample:H0512-opt |
| `ENEMY2/ENEMY066.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hundred Gunner. Tem textura TIM |
| `ENEMY2/ENEMY067.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Heli Gunner |
| `ENEMY2/ENEMY068.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Rufus. Tem textura TIM |
| `ENEMY2/ENEMY069.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dark Nation |
| `ENEMY2/ENEMY070.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo |
| `ENEMY2/ENEMY071.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Motor Ball |
| `ENEMY2/ENEMY072.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Devil Ride |
| `ENEMY2/ENEMY073.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Custom Sweeper |
| `ENEMY2/ENEMY074.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Kalm Fang |
| `ENEMY2/ENEMY075.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Prowler |
| `ENEMY2/ENEMY076.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Elfadunk |
| `ENEMY2/ENEMY077.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mu. Tem textura TIM |
| `ENEMY2/ENEMY078.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo. Tem textura TIM |
| `ENEMY2/ENEMY079.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mandragora |
| `ENEMY2/ENEMY080.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Levrikon |
| `ENEMY2/ENEMY081.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Midgar Zolom |
| `ENEMY2/ENEMY082.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Madouge |
| `ENEMY2/ENEMY083.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Crawler. Tem textura TIM |
| `ENEMY2/ENEMY084.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ark Dragon |
| `ENEMY2/ENEMY085.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Castanets |
| `ENEMY2/ENEMY086.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Zemzelett |
| `ENEMY2/ENEMY087.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Nerosuferoth |
| `ENEMY2/ENEMY088.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hell Rider VR2 |
| `ENEMY2/ENEMY089.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Formula |
| `ENEMY2/ENEMY090.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Capparwire |
| `ENEMY2/ENEMY091.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bottomswell |
| `ENEMY2/ENEMY092.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Waterpolo |
| `ENEMY2/ENEMY093.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Scrutin Eye |
| `ENEMY2/ENEMY094.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Marine. Idêntico a `ENEMY2/ENEMY060.LZS` e mais 1 |
| `ENEMY2/ENEMY095.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jenova•BIRTH |
| `ENEMY2/ENEMY096.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grangalan. Tem textura TIM |
| `ENEMY2/ENEMY097.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grangalan Jr. Tem textura TIM |
| `ENEMY2/ENEMY098.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grangalan Jr.Jr. Tem textura TIM |
| `ENEMY2/ENEMY099.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Beachplug |
| `ENEMY2/ENEMY100.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Search Crown |
| `ENEMY2/ENEMY101.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Needle Kiss |
| `ENEMY2/ENEMY102.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bloatfloat |
| `ENEMY2/ENEMY103.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bagnadrana |
| `ENEMY2/ENEMY104.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cokatolis |
| `ENEMY2/ENEMY105.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bomb |
| `ENEMY2/ENEMY106.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Death Claw |
| `ENEMY2/ENEMY107.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: 2-Faced |
| `ENEMY2/ENEMY108.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bandit |
| `ENEMY2/ENEMY109.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bullmotor |
| `ENEMY2/ENEMY110.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Land Worm |
| `ENEMY2/ENEMY111.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dyne. Tem textura TIM |
| `ENEMY2/ENEMY112.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado |
| `ENEMY2/ENEMY113.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Spencer. Tem textura TIM |
| `ENEMY2/ENEMY114.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Joker. Tem textura TIM |
| `ENEMY2/ENEMY115.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Flapbeat |
| `ENEMY2/ENEMY116.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Harpy |
| `ENEMY2/ENEMY117.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grand Horn |
| `ENEMY2/ENEMY118.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gagighandi |
| `ENEMY2/ENEMY119.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Touch Me |

</details>

<details id="enemy3">
<summary><b>ENEMY3</b> – Modelos de inimigos 120 a 179 (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY3/ENEMY120.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Crown Lance |
| `ENEMY3/ENEMY121.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Flower Prong. Tem textura TIM |
| `ENEMY3/ENEMY122.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Flower Prong. Tem textura TIM |
| `ENEMY3/ENEMY123.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Flower Prong. Tem textura TIM |
| `ENEMY3/ENEMY124.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Slaps |
| `ENEMY3/ENEMY125.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Kimara Bug. Tem textura TIM |
| `ENEMY3/ENEMY126.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Heavy Tank |
| `ENEMY3/ENEMY127.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Reno. Tem textura TIM. Idêntico a `ENEMY1/ENEMY048.LZS` e mais 2 |
| `ENEMY3/ENEMY128.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Rude. Tem textura TIM. Idêntico a `ENEMY5/ENEMY275.LZS` e mais 2 |
| `ENEMY3/ENEMY129.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Skeeskee. Tem textura TIM. Idêntico a `ENEMY3/ENEMY179.LZS` |
| `ENEMY3/ENEMY130.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Griffin. Tem textura TIM |
| `ENEMY3/ENEMY131.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Golem. Tem textura TIM |
| `ENEMY3/ENEMY132.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bagrisk. Tem textura TIM |
| `ENEMY3/ENEMY133.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Desert Sahagin. Tem textura TIM |
| `ENEMY3/ENEMY134.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gi Spector. Tem textura TIM |
| `ENEMY3/ENEMY135.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sneaky Step |
| `ENEMY3/ENEMY136.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Heg |
| `ENEMY3/ENEMY137.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Stinger |
| `ENEMY3/ENEMY138.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Soul Fire. Tem textura TIM |
| `ENEMY3/ENEMY139.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gi Nattak |
| `ENEMY3/ENEMY140.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Nibel Wolf |
| `ENEMY3/ENEMY141.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Velcher Task |
| `ENEMY3/ENEMY142.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bahba Velamyu. Tem textura TIM |
| `ENEMY3/ENEMY143.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Valron. Idêntico a `ENEMY3/ENEMY178.LZS` |
| `ENEMY3/ENEMY144.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Battery Cap |
| `ENEMY3/ENEMY145.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mirage |
| `ENEMY3/ENEMY146.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dorky Face. Tem textura TIM |
| `ENEMY3/ENEMY147.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jersey |
| `ENEMY3/ENEMY148.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Black Bat |
| `ENEMY3/ENEMY149.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ghirofelgo |
| `ENEMY3/ENEMY150.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chain |
| `ENEMY3/ENEMY151.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ying |
| `ENEMY3/ENEMY152.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Yang |
| `ENEMY3/ENEMY153.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ying/Yang |
| `ENEMY3/ENEMY154.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Lost Number |
| `ENEMY3/ENEMY155.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Lost Number |
| `ENEMY3/ENEMY156.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Lost Number |
| `ENEMY3/ENEMY157.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dragon |
| `ENEMY3/ENEMY158.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sonic Speed. Tem textura TIM |
| `ENEMY3/ENEMY159.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Twin Brain. Idêntico a `ENEMY4/ENEMY180.LZS` |
| `ENEMY3/ENEMY160.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Zuu |
| `ENEMY3/ENEMY161.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Kyuvilduns |
| `ENEMY3/ENEMY162.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Screamer. Idêntico a `ENEMY4/ENEMY181.LZS` |
| `ENEMY3/ENEMY163.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Materia Keeper |
| `ENEMY3/ENEMY164.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Palmer. Tem textura TIM |
| `ENEMY3/ENEMY165.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo |
| `ENEMY3/ENEMY166.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo. Tem textura TIM |
| `ENEMY3/ENEMY167.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Thunderbird |
| `ENEMY3/ENEMY168.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Razor Weed |
| `ENEMY3/ENEMY169.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Edgehead |
| `ENEMY3/ENEMY170.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarre Bug. Tem textura TIM |
| `ENEMY3/ENEMY171.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Tail Vault |
| `ENEMY3/ENEMY172.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Adamantaimai |
| `ENEMY3/ENEMY173.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Attack Squad. Idêntico a `ENEMY5/ENEMY250.LZS` |
| `ENEMY3/ENEMY174.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Foulander. Tem textura TIM |
| `ENEMY3/ENEMY175.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Garuda. Tem textura TIM |
| `ENEMY3/ENEMY176.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jayjujayme. Tem textura TIM |
| `ENEMY3/ENEMY177.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Rapps |
| `ENEMY3/ENEMY178.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gorkii. Idêntico a `ENEMY3/ENEMY143.LZS` |
| `ENEMY3/ENEMY179.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Shake. Tem textura TIM. Idêntico a `ENEMY3/ENEMY129.LZS` |

</details>

<details id="enemy4">
<summary><b>ENEMY4</b> – Modelos de inimigos 180 a 239 (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY4/ENEMY180.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chekhov. Idêntico a `ENEMY3/ENEMY159.LZS` |
| `ENEMY4/ENEMY181.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Staniv. Idêntico a `ENEMY3/ENEMY162.LZS` |
| `ENEMY4/ENEMY182.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Godo. Tem textura TIM |
| `ENEMY4/ENEMY183.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado |
| `ENEMY4/ENEMY184.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado |
| `ENEMY4/ENEMY185.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Under Lizard |
| `ENEMY4/ENEMY186.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Kelzmelzer |
| `ENEMY4/ENEMY187.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dual Horn |
| `ENEMY4/ENEMY188.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Tonadu |
| `ENEMY4/ENEMY189.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Toxic Frog |
| `ENEMY4/ENEMY190.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jemnezmy. Tem textura TIM |
| `ENEMY4/ENEMY191.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Doorbull |
| `ENEMY4/ENEMY192.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ancient Dragon |
| `ENEMY4/ENEMY193.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Red Dragon |
| `ENEMY4/ENEMY194.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: 8 eye |
| `ENEMY4/ENEMY195.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Demons Gate |
| `ENEMY4/ENEMY196.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jenova•LIFE |
| `ENEMY4/ENEMY197.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Vlakorados |
| `ENEMY4/ENEMY198.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Trickplay. Tem textura TIM |
| `ENEMY4/ENEMY199.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo. Tem textura TIM |
| `ENEMY4/ENEMY200.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Boundfat |
| `ENEMY4/ENEMY201.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Malldancer |
| `ENEMY4/ENEMY202.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grimguard. Tem textura TIM |
| `ENEMY4/ENEMY203.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hungry |
| `ENEMY4/ENEMY204.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Acrophies |
| `ENEMY4/ENEMY205.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ice Golem. Tem textura TIM |
| `ENEMY4/ENEMY206.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Shred |
| `ENEMY4/ENEMY207.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Lessaloploth |
| `ENEMY4/ENEMY208.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Frozen Nail |
| `ENEMY4/ENEMY209.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jumping |
| `ENEMY4/ENEMY210.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Snow. Tem textura TIM |
| `ENEMY4/ENEMY211.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bandersnatch |
| `ENEMY4/ENEMY212.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Magnade |
| `ENEMY4/ENEMY213.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo |
| `ENEMY4/ENEMY214.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aparece nas batalhas, mas sem nome no jogo |
| `ENEMY4/ENEMY215.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Malboro |
| `ENEMY4/ENEMY216.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Blue Dragon |
| `ENEMY4/ENEMY217.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Icicle. Tem textura TIM |
| `ENEMY4/ENEMY218.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Headbomber. Tem textura TIM |
| `ENEMY4/ENEMY219.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Stilva |
| `ENEMY4/ENEMY220.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Zolokalter |
| `ENEMY4/ENEMY221.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Evilhead |
| `ENEMY4/ENEMY222.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cuahl. Tem textura TIM |
| `ENEMY4/ENEMY223.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gigas |
| `ENEMY4/ENEMY224.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grenade |
| `ENEMY4/ENEMY225.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gremlin |
| `ENEMY4/ENEMY226.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ironite |
| `ENEMY4/ENEMY227.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sculpture. Tem textura TIM |
| `ENEMY4/ENEMY228.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Schizo(Right) |
| `ENEMY4/ENEMY229.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Schizo(Left) |
| `ENEMY4/ENEMY230.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Wind Wing |
| `ENEMY4/ENEMY231.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dragon Rider |
| `ENEMY4/ENEMY232.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Killbin. Tem textura TIM |
| `ENEMY4/ENEMY233.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Tonberry |
| `ENEMY4/ENEMY234.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jenova•DEATH |
| `ENEMY4/ENEMY235.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Roulette Cannon |
| `ENEMY4/ENEMY236.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Pedestal |
| `ENEMY4/ENEMY237.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: SOLDIER:2nd |
| `ENEMY4/ENEMY238.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Death Machine |
| `ENEMY4/ENEMY239.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Slalom. Idêntico a `ENEMY5/ENEMY265.LZS` |

</details>

<details id="enemy5">
<summary><b>ENEMY5</b> – Modelos de inimigos 240 a 299 (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY5/ENEMY240.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Scissors |
| `ENEMY5/ENEMY241.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Scissors(Upper) |
| `ENEMY5/ENEMY242.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Scissors(Lower) |
| `ENEMY5/ENEMY243.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guard System. Tem textura TIM |
| `ENEMY5/ENEMY244.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Quick Machine Gun |
| `ENEMY5/ENEMY245.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Rocket Launcher |
| `ENEMY5/ENEMY246.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ghost Ship |
| `ENEMY5/ENEMY247.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Corvette |
| `ENEMY5/ENEMY248.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Diver Nest |
| `ENEMY5/ENEMY249.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Submarine Crew. Idêntico a `ENEMY2/ENEMY060.LZS` e mais 1 |
| `ENEMY5/ENEMY250.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Captain. Idêntico a `ENEMY3/ENEMY173.LZS` |
| `ENEMY5/ENEMY251.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Underwater MP |
| `ENEMY5/ENEMY252.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Senior Grunt. Tem textura TIM |
| `ENEMY5/ENEMY253.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hard Attacker |
| `ENEMY5/ENEMY254.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guardian |
| `ENEMY5/ENEMY255.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guardian(Right) |
| `ENEMY5/ENEMY256.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Guardian(Left) |
| `ENEMY5/ENEMY257.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gun Carrier |
| `ENEMY5/ENEMY258.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Carry Armor |
| `ENEMY5/ENEMY259.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Right Arm |
| `ENEMY5/ENEMY260.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Left Arm |
| `ENEMY5/ENEMY261.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Rilfsak |
| `ENEMY5/ENEMY262.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Diablo |
| `ENEMY5/ENEMY263.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Epiolnis |
| `ENEMY5/ENEMY264.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ho-chu |
| `ENEMY5/ENEMY265.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gas Ducter. Idêntico a `ENEMY4/ENEMY239.LZS` |
| `ENEMY5/ENEMY266.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Wolfmeister. Tem textura TIM |
| `ENEMY5/ENEMY267.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Eagle Gun |
| `ENEMY5/ENEMY268.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Serpent |
| `ENEMY5/ENEMY269.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Poodler. Idêntico a `ENEMY6/ENEMY363.LZS` |
| `ENEMY5/ENEMY270.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bad Rap. Idêntico a `ENEMY6/ENEMY362.LZS` |
| `ENEMY5/ENEMY271.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Unknown |
| `ENEMY5/ENEMY272.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Unknown 3 |
| `ENEMY5/ENEMY273.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Unknown 2 |
| `ENEMY5/ENEMY274.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Reno. Tem textura TIM. Idêntico a `ENEMY1/ENEMY048.LZS` e mais 2 |
| `ENEMY5/ENEMY275.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Rude. Tem textura TIM. Idêntico a `ENEMY3/ENEMY128.LZS` e mais 2 |
| `ENEMY5/ENEMY276.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hippogriff. Tem textura TIM |
| `ENEMY5/ENEMY277.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Head Hunter |
| `ENEMY5/ENEMY278.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Spiral |
| `ENEMY5/ENEMY279.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Crysales. Tem textura TIM |
| `ENEMY5/ENEMY280.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sea Worm |
| `ENEMY5/ENEMY281.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Rude. Tem textura TIM. Idêntico a `ENEMY3/ENEMY128.LZS` e mais 2 |
| `ENEMY5/ENEMY282.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: CMD.Grand Horn. Idêntico a `ENEMY5/ENEMY283.LZS` e mais 1 |
| `ENEMY5/ENEMY283.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: CMD.Grand Horn. Idêntico a `ENEMY5/ENEMY282.LZS` e mais 1 |
| `ENEMY5/ENEMY284.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: CMD.Grand Horn. Idêntico a `ENEMY5/ENEMY282.LZS` e mais 1 |
| `ENEMY5/ENEMY285.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Behemoth |
| `ENEMY5/ENEMY286.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cromwell |
| `ENEMY5/ENEMY287.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Manhole. Tem textura TIM |
| `ENEMY5/ENEMY288.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Manhole(Lid). Tem textura TIM |
| `ENEMY5/ENEMY289.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Crazy Saw |
| `ENEMY5/ENEMY290.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Shadow Maker |
| `ENEMY5/ENEMY291.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grosspanzer•Big |
| `ENEMY5/ENEMY292.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grosspanzer•Small |
| `ENEMY5/ENEMY293.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Grosspanzer•Mobile |
| `ENEMY5/ENEMY294.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gargoyle |
| `ENEMY5/ENEMY295.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gargoyle |
| `ENEMY5/ENEMY296.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Elena. Tem textura TIM |
| `ENEMY5/ENEMY297.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Reno. Tem textura TIM. Idêntico a `ENEMY1/ENEMY048.LZS` e mais 2 |
| `ENEMY5/ENEMY298.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Turks:Rude. Tem textura TIM. Idêntico a `ENEMY3/ENEMY128.LZS` e mais 2 |
| `ENEMY5/ENEMY299.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Proud Clod. Tem textura TIM |

</details>

<details id="enemy6">
<summary><b>ENEMY6</b> – Inimigos 300 a 369 e personagens do grupo (93 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `ENEMY6/BARRETT.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Barret em batalha. Tem textura TIM |
| `ENEMY6/BARRETT2.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Barret em batalha, variação. Tem textura TIM |
| `ENEMY6/BARRETT3.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Barret em batalha, variação. Tem textura TIM |
| `ENEMY6/BARRETT4.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Barret em batalha, variação. Tem textura TIM |
| `ENEMY6/CHAOS.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Chaos (transformação de Vincent) em batalha |
| `ENEMY6/CID.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Cid em batalha. Tem textura TIM |
| `ENEMY6/CLOUD.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Cloud em batalha. Tem textura TIM |
| `ENEMY6/DEATHGIG.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Death Gigas (transformação de Vincent) em batalha |
| `ENEMY6/EARITH.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Aerith em batalha. Tem textura TIM |
| `ENEMY6/ENEMY300.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jamar Armor |
| `ENEMY6/ENEMY301.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: SOLDIER:1st |
| `ENEMY6/ENEMY302.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: XCannon. Tem textura TIM |
| `ENEMY6/ENEMY303.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado |
| `ENEMY6/ENEMY304.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Maximum Kimaira |
| `ENEMY6/ENEMY305.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Hojo. Tem textura TIM |
| `ENEMY6/ENEMY306.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Helletic Hojo |
| `ENEMY6/ENEMY307.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Right Arm |
| `ENEMY6/ENEMY308.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Left Arm |
| `ENEMY6/ENEMY309.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Lifeform-Hojo N |
| `ENEMY6/ENEMY310.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Magic Pot. Tem textura TIM |
| `ENEMY6/ENEMY311.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Christopher |
| `ENEMY6/ENEMY312.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Gighee. Tem textura TIM |
| `ENEMY6/ENEMY313.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: King Behemoth |
| `ENEMY6/ENEMY314.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Allemagne |
| `ENEMY6/ENEMY315.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dragon Zombie. Tem textura TIM |
| `ENEMY6/ENEMY316.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Armored Golem. Tem textura TIM |
| `ENEMY6/ENEMY317.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Master Tonberry |
| `ENEMY6/ENEMY318.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Pollensalta. Tem textura TIM |
| `ENEMY6/ENEMY319.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mover |
| `ENEMY6/ENEMY320.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Iron Man. Tem textura TIM |
| `ENEMY6/ENEMY321.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Parasite |
| `ENEMY6/ENEMY322.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Dark Dragon |
| `ENEMY6/ENEMY323.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Death Dealer. Tem textura TIM |
| `ENEMY6/ENEMY324.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Jenova•SYNTHESIS |
| `ENEMY6/ENEMY325.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY328.LZS` |
| `ENEMY6/ENEMY326.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY329.LZS` |
| `ENEMY6/ENEMY327.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY330.LZS` |
| `ENEMY6/ENEMY328.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY325.LZS` |
| `ENEMY6/ENEMY329.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY326.LZS` |
| `ENEMY6/ENEMY330.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bizarro•Sephiroth. Tem textura TIM. Idêntico a `ENEMY6/ENEMY327.LZS` |
| `ENEMY6/ENEMY331.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Safer•Sephiroth. Tem textura TIM |
| `ENEMY6/ENEMY332.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Sephiroth. Tem textura TIM |
| `ENEMY6/ENEMY333.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ultimate Weapon. Idêntico a `ENEMY6/ENEMY334.LZS` |
| `ENEMY6/ENEMY334.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ultimate Weapon. Idêntico a `ENEMY6/ENEMY333.LZS` |
| `ENEMY6/ENEMY335.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ultimate Weapon. Idêntico a `ENEMY6/ENEMY336.LZS` |
| `ENEMY6/ENEMY336.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Ultimate Weapon. Idêntico a `ENEMY6/ENEMY335.LZS` |
| `ENEMY6/ENEMY337.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cactuer. Idêntico a `ENEMY6/ENEMY364.LZS` |
| `ENEMY6/ENEMY338.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Goblin |
| `ENEMY6/ENEMY339.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY340.LZS` e mais 12 |
| `ENEMY6/ENEMY340.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY341.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY342.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY343.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY344.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY345.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY346.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY347.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY348.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY349.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY350.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY351.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY352.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Chocobo. Idêntico a `ENEMY6/ENEMY339.LZS` e mais 12 |
| `ENEMY6/ENEMY353.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY354.LZS` e mais 4 |
| `ENEMY6/ENEMY354.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY353.LZS` e mais 4 |
| `ENEMY6/ENEMY355.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY353.LZS` e mais 4 |
| `ENEMY6/ENEMY356.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY353.LZS` e mais 4 |
| `ENEMY6/ENEMY357.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY353.LZS` e mais 4 |
| `ENEMY6/ENEMY358.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Mystery Ninja. Tem textura TIM. Idêntico a `ENEMY6/ENEMY353.LZS` e mais 4 |
| `ENEMY6/ENEMY359.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Corneo's Lackey. Idêntico a `ENEMY1/ENEMY035.LZS` e mais 3 |
| `ENEMY6/ENEMY360.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Corneo's Lackey. Idêntico a `ENEMY1/ENEMY035.LZS` e mais 3 |
| `ENEMY6/ENEMY361.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Mesmo modelo de Corneo's Lackey. Idêntico a `ENEMY1/ENEMY035.LZS` e mais 3 |
| `ENEMY6/ENEMY362.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Bad Rap Sample. Idêntico a `ENEMY5/ENEMY270.LZS` |
| `ENEMY6/ENEMY363.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Poodler Sample. Idêntico a `ENEMY5/ENEMY269.LZS` |
| `ENEMY6/ENEMY364.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Inimigo: Cactuar. Idêntico a `ENEMY6/ENEMY337.LZS` |
| `ENEMY6/ENEMY365.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado. Idêntico a `ENEMY6/ENEMY366.LZS` e mais 3 |
| `ENEMY6/ENEMY366.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado. Idêntico a `ENEMY6/ENEMY365.LZS` e mais 3 |
| `ENEMY6/ENEMY367.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado. Idêntico a `ENEMY6/ENEMY365.LZS` e mais 3 |
| `ENEMY6/ENEMY368.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado. Idêntico a `ENEMY6/ENEMY365.LZS` e mais 3 |
| `ENEMY6/ENEMY369.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Não aparece nas formações de SCENE.BIN; inimigo não identificado. Idêntico a `ENEMY6/ENEMY365.LZS` e mais 3 |
| `ENEMY6/FAN2.SND` | Áudio | Sequência AKAO | Música nº 47, Fanfare (vitória) |
| `ENEMY6/GALL.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Galian Beast (transformação de Vincent) em batalha |
| `ENEMY6/HELLMASK.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Hellmasker (transformação de Vincent) em batalha |
| `ENEMY6/HICLOUD.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Cloud em alta resolução em batalha¹. Tem textura TIM |
| `ENEMY6/KETCY.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Cait Sith em batalha. Tem textura TIM |
| `ENEMY6/OVER2.SND` | Áudio | Sequência AKAO | Música nº 59, Continue (Game Over). Idêntico a `MOVIE/OVER2.SND` |
| `ENEMY6/RED13.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Red XIII em batalha. Tem textura TIM |
| `ENEMY6/SEFFECT.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Modelo ligado a Sephiroth ou a efeito¹. Tem textura TIM. Idêntico a `MAGIC/KNIGHT15.LZS` |
| `ENEMY6/SEFIROS.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Sephiroth em batalha. Tem textura TIM |
| `ENEMY6/TIFA.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Tifa em batalha. Tem textura TIM |
| `ENEMY6/VINSENT.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Vincent em batalha. Tem textura TIM |
| `ENEMY6/VINSENT2.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Vincent em batalha, variação. Tem textura TIM |
| `ENEMY6/VINSENT3.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Vincent em batalha, variação. Tem textura TIM |
| `ENEMY6/YUFI.LZS` | Modelo 3D | Modelo e animações de batalha, LZS | Yuffie em batalha. Tem textura TIM |

</details>

<details id="field">
<summary><b>FIELD</b> – Cenários de exploração (2.374 arquivos)</summary>

Agrupado pelo prefixo comum dos nomes. Nomes avulsos, que não formam um grupo, estão em **Demais arquivos**, no fim da seção.

<details>
<summary><b>4SBWY</b> – Midgar, sob a placa do Setor 4 e subterrâneo (21 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/4SBWY_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "4th Street Plate Int." |
| `FIELD/4SBWY_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "4th Street Plate Int."; músicas nº 29, 8 |
| `FIELD/4SBWY_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "4th Street Plate Int." |
| `FIELD/4SBWY_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "4th Street Plate Int." |
| `FIELD/4SBWY_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "4th Street Plate Int."; músicas nº 29, 8 |
| `FIELD/4SBWY_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "4th Street Plate Int.". Idêntico a `FIELD/4SBWY_22.MIM` |
| `FIELD/4SBWY_22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 8, Underground" |
| `FIELD/4SBWY_22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 8, Underground"; músicas nº 3, 8 |
| `FIELD/4SBWY_22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 8, Underground". Idêntico a `FIELD/4SBWY_2.MIM` |
| `FIELD/4SBWY_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "4th Street Plate Int." |
| `FIELD/4SBWY_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "4th Street Plate Int."; músicas nº 29, 8 |
| `FIELD/4SBWY_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "4th Street Plate Int." |
| `FIELD/4SBWY_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Lower Sector 4 Plate" |
| `FIELD/4SBWY_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Sector 4 Plate"; músicas nº 29, 8 |
| `FIELD/4SBWY_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Sector 4 Plate" |
| `FIELD/4SBWY_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Lower Sector 4 Plate" |
| `FIELD/4SBWY_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Sector 4 Plate"; músicas nº 29, 8 |
| `FIELD/4SBWY_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Sector 4 Plate" |
| `FIELD/4SBWY_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Lower Sector 4 Plate" |
| `FIELD/4SBWY_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Sector 4 Plate"; músicas nº 29, 8 |
| `FIELD/4SBWY_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Sector 4 Plate" |

</details>

<details>
<summary><b>5MIN1</b> – Casa de dois andares (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/5MIN1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House 1f." |
| `FIELD/5MIN1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House 1f."; música nº 32 |
| `FIELD/5MIN1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House 1f." |
| `FIELD/5MIN1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House 2f." |
| `FIELD/5MIN1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House 2f."; música nº 32 |
| `FIELD/5MIN1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House 2f." |

</details>

<details>
<summary><b>ANCNT</b> – Capital Esquecida e altar da água (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ANCNT1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten City" |
| `FIELD/ANCNT1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 10, 38 |
| `FIELD/ANCNT1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |
| `FIELD/ANCNT2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Water Altar" |
| `FIELD/ANCNT2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Water Altar"; músicas nº 10, 13, 76 |
| `FIELD/ANCNT2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Water Altar" |
| `FIELD/ANCNT3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Capital Esquecida¹ |
| `FIELD/ANCNT3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Capital Esquecida¹; música nº 13 |
| `FIELD/ANCNT3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Capital Esquecida¹ |
| `FIELD/ANCNT4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Water Altar" |
| `FIELD/ANCNT4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Water Altar"; música nº 38 |
| `FIELD/ANCNT4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Water Altar" |

</details>

<details>
<summary><b>ANFRST</b> – Floresta Antiga (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ANFRST_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ancient Forest" |
| `FIELD/ANFRST_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ancient Forest"; músicas nº 4, 8 |
| `FIELD/ANFRST_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ancient Forest" |
| `FIELD/ANFRST_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ancient Forest" |
| `FIELD/ANFRST_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ancient Forest"; músicas nº 4, 8 |
| `FIELD/ANFRST_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ancient Forest" |
| `FIELD/ANFRST_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ancient Forest" |
| `FIELD/ANFRST_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ancient Forest"; músicas nº 4, 8 |
| `FIELD/ANFRST_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ancient Forest" |
| `FIELD/ANFRST_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ancient Forest" |
| `FIELD/ANFRST_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ancient Forest"; músicas nº 4, 8 |
| `FIELD/ANFRST_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ancient Forest" |
| `FIELD/ANFRST_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ancient Forest" |
| `FIELD/ANFRST_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ancient Forest"; músicas nº 4, 8 |
| `FIELD/ANFRST_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ancient Forest" |

</details>

<details>
<summary><b>ASTAGE</b> – Gold Saucer, Event Square (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ASTAGE_A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Event square" |
| `FIELD/ASTAGE_A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Event square"; músicas nº 55, 56 |
| `FIELD/ASTAGE_A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Event square" |
| `FIELD/ASTAGE_B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Gold Saucer, Event Square¹ |
| `FIELD/ASTAGE_B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Gold Saucer, Event Square¹; música nº 63 |
| `FIELD/ASTAGE_B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Gold Saucer, Event Square¹ |

</details>

<details>
<summary><b>BLACKBG</b> – Telas pretas (transições e eventos) (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BLACKBG1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG2.MIM` e mais 19 |
| `FIELD/BLACKBG2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; músicas nº 96, 35, 34, 37, 14, 36, 69, 86, 95, 87, 90, 91, 17 |
| `FIELD/BLACKBG2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; músicas nº 90, 56, 39, 91, 13, 72, 84, 48, 49, 93, 94 |
| `FIELD/BLACKBG3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; música nº 80 |
| `FIELD/BLACKBG5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; músicas nº 46, 37, 8, 94 |
| `FIELD/BLACKBG7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBG9.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBG9.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; música nº 39 |
| `FIELD/BLACKBG9.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; sem imagem de fundo. Idêntico a `FIELD/BLACKBGF.BSX` e mais 3 |
| `FIELD/BLACKBGA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹ (sem fundo montável). Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; músicas nº 11, 66, 75 |
| `FIELD/BLACKBGB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGC.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBGE.BSX` e mais 1 |
| `FIELD/BLACKBGC.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGC.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGD.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGD.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGD.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGE.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBGC.BSX` e mais 1 |
| `FIELD/BLACKBGE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGF.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBGA.DAT` e mais 3 |
| `FIELD/BLACKBGF.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; sem imagem de fundo. Idêntico a `FIELD/BLACKBGA.DAT` e mais 3 |
| `FIELD/BLACKBGF.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹ (sem fundo montável). Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGG.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBGA.DAT` e mais 3 |
| `FIELD/BLACKBGG.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; sem imagem de fundo. Idêntico a `FIELD/BLACKBGA.DAT` e mais 3 |
| `FIELD/BLACKBGG.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹ (sem fundo montável). Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGH.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBGC.BSX` e mais 1 |
| `FIELD/BLACKBGH.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; música nº 8 |
| `FIELD/BLACKBGH.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGI.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGI.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; música nº 65 |
| `FIELD/BLACKBGI.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGJ.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGJ.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGJ.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/BLACKBGK.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela preta (transição, evento ou teste)¹ |
| `FIELD/BLACKBGK.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela preta (transição, evento ou teste)¹; músicas nº 45, 11 |
| `FIELD/BLACKBGK.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela preta (transição, evento ou teste)¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |

</details>

<details>
<summary><b>BLIN</b> – Prédio da Shinra (120 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BLIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 1f. lobby" |
| `FIELD/BLIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 1f. lobby"; músicas nº 31, 3, 8, 39 |
| `FIELD/BLIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 1f. lobby" |
| `FIELD/BLIN2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg. 2f. Lobby" |
| `FIELD/BLIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 2f. Lobby"; músicas nº 31, 3, 8 |
| `FIELD/BLIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 2f. Lobby" |
| `FIELD/BLIN2_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 2f. Shop" |
| `FIELD/BLIN2_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 2f. Shop"; músicas nº 31, 3, 30, 55 |
| `FIELD/BLIN2_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 2f. Shop" |
| `FIELD/BLIN3_1.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg. 3f. Lobby" |
| `FIELD/BLIN3_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 3f. Lobby"; músicas nº 31, 3, 8 |
| `FIELD/BLIN3_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 3f. Lobby" |
| `FIELD/BLIN59.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 59f." |
| `FIELD/BLIN59.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 59f."; músicas nº 31, 8, 3 |
| `FIELD/BLIN59.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 59f." |
| `FIELD/BLIN60_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 60f." |
| `FIELD/BLIN60_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 60f."; músicas nº 31, 8 |
| `FIELD/BLIN60_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 60f." |
| `FIELD/BLIN60_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 60f." |
| `FIELD/BLIN60_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 60f."; música nº 31 |
| `FIELD/BLIN60_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 60f." |
| `FIELD/BLIN61.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 61f." |
| `FIELD/BLIN61.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 61f."; música nº 31 |
| `FIELD/BLIN61.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 61f." |
| `FIELD/BLIN62_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 62f." |
| `FIELD/BLIN62_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 62f."; músicas nº 31, 8 |
| `FIELD/BLIN62_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 62f." |
| `FIELD/BLIN62_2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg. 62f." |
| `FIELD/BLIN62_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 62f."; música nº 31 |
| `FIELD/BLIN62_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 62f." |
| `FIELD/BLIN62_3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Prédio da Shinra, 62º andar¹ |
| `FIELD/BLIN62_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 62º andar¹ |
| `FIELD/BLIN62_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 62º andar¹ |
| `FIELD/BLIN63_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 63f." |
| `FIELD/BLIN63_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 63f."; músicas nº 31, 8 |
| `FIELD/BLIN63_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 63f." |
| `FIELD/BLIN63_T.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 63f." |
| `FIELD/BLIN63_T.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 63f."; músicas nº 31, 8 |
| `FIELD/BLIN63_T.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 63f." |
| `FIELD/BLIN64.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 64f." |
| `FIELD/BLIN64.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 64f."; músicas nº 31, 8 |
| `FIELD/BLIN64.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 64f." |
| `FIELD/BLIN65_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 65f." |
| `FIELD/BLIN65_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 65f."; músicas nº 31, 8 |
| `FIELD/BLIN65_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 65f." |
| `FIELD/BLIN65_2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg. 65f." |
| `FIELD/BLIN65_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 65f."; músicas nº 31, 8 |
| `FIELD/BLIN65_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 65f." |
| `FIELD/BLIN66_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 66º andar¹; músicas nº 31, 8 |
| `FIELD/BLIN66_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 66º andar¹; músicas nº 31, 8 |
| `FIELD/BLIN66_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 66º andar¹. Idêntico a `FIELD/BLIN66_6.MIM` |
| `FIELD/BLIN66_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 66º andar¹; músicas nº 31, 8 |
| `FIELD/BLIN66_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 66º andar¹; músicas nº 32, 8 |
| `FIELD/BLIN66_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 66º andar¹; músicas nº 32, 8 |
| `FIELD/BLIN66_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 66º andar¹ |
| `FIELD/BLIN66_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Conference Room" |
| `FIELD/BLIN66_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Conference Room"; música nº 31 |
| `FIELD/BLIN66_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Conference Room". Idêntico a `FIELD/BLIN66_2.MIM` |
| `FIELD/BLIN671B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN671B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹; música nº 25 |
| `FIELD/BLIN671B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN673B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN673B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹; música nº 25 |
| `FIELD/BLIN673B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹; músicas nº 31, 8 |
| `FIELD/BLIN67_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹; músicas nº 10, 25, 31, 8, 58 |
| `FIELD/BLIN67_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹; músicas nº 31, 8, 19 |
| `FIELD/BLIN67_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_4.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN67_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 67º andar¹ |
| `FIELD/BLIN68_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 68º andar¹ |
| `FIELD/BLIN68_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 68º andar¹; músicas nº 25, 31, 8 |
| `FIELD/BLIN68_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 68º andar¹ |
| `FIELD/BLIN68_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Prédio da Shinra, 68º andar¹ |
| `FIELD/BLIN68_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prédio da Shinra, 68º andar¹; músicas nº 25, 31, 8, 55, 11, 27 |
| `FIELD/BLIN68_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prédio da Shinra, 68º andar¹ |
| `FIELD/BLIN69_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 69f." |
| `FIELD/BLIN69_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 69f."; músicas nº 11, 25, 31, 8 |
| `FIELD/BLIN69_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 69f." |
| `FIELD/BLIN69_2.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/BLIN69_2.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/BLIN69_2.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/BLIN70_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 70f."; músicas nº 11, 25, 30, 8 |
| `FIELD/BLIN70_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 70f."; músicas nº 11, 30, 8 |
| `FIELD/BLIN70_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. 70f."; músicas nº 8, 30, 11 |
| `FIELD/BLIN70_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. 70f." |
| `FIELD/BLIN70_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shin-Ra Building 70f" |
| `FIELD/BLIN70_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shin-Ra Building 70f"; músicas nº 83, 49, 84, 94 |
| `FIELD/BLIN70_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shin-Ra Building 70f" |
| `FIELD/BLINELE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Elevator" |
| `FIELD/BLINELE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Elevator"; música nº 3 |
| `FIELD/BLINELE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Elevator" |
| `FIELD/BLINST_1.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg. Stairs" |
| `FIELD/BLINST_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. Stairs"; música nº 31 |
| `FIELD/BLINST_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. Stairs" |
| `FIELD/BLINST_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. Stairs" |
| `FIELD/BLINST_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. Stairs"; música nº 31 |
| `FIELD/BLINST_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. Stairs" |
| `FIELD/BLINST_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg. Stairs" |
| `FIELD/BLINST_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg. Stairs"; música nº 31 |
| `FIELD/BLINST_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg. Stairs" |

</details>

<details>
<summary><b>BLUE</b> – Capital Esquecida (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BLUE_1.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Forgotten City" |
| `FIELD/BLUE_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 10, 75 |
| `FIELD/BLUE_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |
| `FIELD/BLUE_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten City" |
| `FIELD/BLUE_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 13, 10, 75 |
| `FIELD/BLUE_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |

</details>

<details>
<summary><b>BONEVIL</b> – Bone Village (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BONEVIL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bone Village" |
| `FIELD/BONEVIL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bone Village"; música nº 57 |
| `FIELD/BONEVIL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bone Village". Idêntico a `FIELD/BONEVIL2.MIM` |
| `FIELD/BONEVIL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bone Village" |
| `FIELD/BONEVIL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bone Village"; músicas nº 57, 58 |
| `FIELD/BONEVIL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bone Village". Idêntico a `FIELD/BONEVIL.MIM` |

</details>

<details>
<summary><b>BUGIN</b> – Observatório de Bugenhagen (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BUGIN1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Observatory" |
| `FIELD/BUGIN1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Observatory"; músicas nº 26, 65 |
| `FIELD/BUGIN1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Observatory" |
| `FIELD/BUGIN1B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Observatory" |
| `FIELD/BUGIN1B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Observatory"; música nº 44 |
| `FIELD/BUGIN1B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Observatory". Idêntico a `FIELD/BUGIN1C.MIM` |
| `FIELD/BUGIN1C.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Observatory" |
| `FIELD/BUGIN1C.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Observatory"; música nº 44 |
| `FIELD/BUGIN1C.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Observatory". Idêntico a `FIELD/BUGIN1B.MIM` |
| `FIELD/BUGIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bugen Research Center" |
| `FIELD/BUGIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bugen Research Center"; músicas nº 26, 28 |
| `FIELD/BUGIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bugen Research Center" |
| `FIELD/BUGIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Observatório de Bugenhagen¹ |
| `FIELD/BUGIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Observatório de Bugenhagen¹ |
| `FIELD/BUGIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Observatório de Bugenhagen¹ |

</details>

<details>
<summary><b>BWHLIN</b> – Gold Saucer, dentro da roda-gigante (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/BWHLIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside the Ferris Wheel" |
| `FIELD/BWHLIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside the Ferris Wheel"; músicas nº 42, 50 |
| `FIELD/BWHLIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside the Ferris Wheel" |
| `FIELD/BWHLIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside the Ferris Wheel" |
| `FIELD/BWHLIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside the Ferris Wheel" |
| `FIELD/BWHLIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside the Ferris Wheel" |

</details>

<details>
<summary><b>CANON</b> – Mako Cannon (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CANON_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mako Cannon" |
| `FIELD/CANON_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mako Cannon"; músicas nº 3, 8 |
| `FIELD/CANON_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mako Cannon" |
| `FIELD/CANON_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mako Cannon |
| `FIELD/CANON_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mako Cannon; músicas nº 3, 53, 25 |
| `FIELD/CANON_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mako Cannon |

</details>

<details>
<summary><b>CHORACE</b> – Gold Saucer, Chocobo Square (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CHORACE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Chocobo Square" |
| `FIELD/CHORACE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Chocobo Square"; músicas nº 30, 55, 56 |
| `FIELD/CHORACE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Chocobo Square". Idêntico a `FIELD/CHORACE2.MIM` |
| `FIELD/CHORACE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Chocobo Square" |
| `FIELD/CHORACE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Chocobo Square"; músicas nº 55, 56, 10 |
| `FIELD/CHORACE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Chocobo Square". Idêntico a `FIELD/CHORACE.MIM` |

</details>

<details>
<summary><b>CHRIN</b> – Interior da igreja (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CHRIN_1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "church in the slums" |
| `FIELD/CHRIN_1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "church in the slums"; músicas nº 46, 38 |
| `FIELD/CHRIN_1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "church in the slums" |
| `FIELD/CHRIN_1B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "church in the slums" |
| `FIELD/CHRIN_1B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "church in the slums"; música nº 38 |
| `FIELD/CHRIN_1B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "church in the slums" |
| `FIELD/CHRIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside the Church" |
| `FIELD/CHRIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside the Church"; músicas nº 46, 38, 8, 55 |
| `FIELD/CHRIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside the Church" |
| `FIELD/CHRIN_3A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Church Roof" |
| `FIELD/CHRIN_3A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Church Roof"; músicas nº 55, 8 |
| `FIELD/CHRIN_3A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Church Roof" |
| `FIELD/CHRIN_3B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Church Roof" |
| `FIELD/CHRIN_3B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Church Roof"; música nº 55 |
| `FIELD/CHRIN_3B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Church Roof" |

</details>

<details>
<summary><b>CLSIN</b> – Gold Saucer, arena e museu de Dio (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CLSIN2_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Arena" |
| `FIELD/CLSIN2_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Arena"; músicas nº 55, 71 |
| `FIELD/CLSIN2_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Arena" |
| `FIELD/CLSIN2_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Dio's Museum" |
| `FIELD/CLSIN2_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Dio's Museum"; músicas nº 55, 56 |
| `FIELD/CLSIN2_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Dio's Museum" |
| `FIELD/CLSIN2_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Gold Saucer, arena¹ |
| `FIELD/CLSIN2_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Gold Saucer, arena¹ |
| `FIELD/CLSIN2_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Gold Saucer, arena¹ |

</details>

<details>
<summary><b>COLNE</b> – Mansão de Corneo e esgoto (24 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/COLNE_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corneo Hall" |
| `FIELD/COLNE_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corneo Hall"; música nº 37 |
| `FIELD/COLNE_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corneo Hall" |
| `FIELD/COLNE_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corneo Hall,1f." |
| `FIELD/COLNE_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corneo Hall,1f."; música nº 24 |
| `FIELD/COLNE_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corneo Hall,1f." |
| `FIELD/COLNE_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corneo Hall,2f."; músicas nº 24, 8 |
| `FIELD/COLNE_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Torture Room" |
| `FIELD/COLNE_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Torture Room"; música nº 24 |
| `FIELD/COLNE_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Torture Room" |
| `FIELD/COLNE_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corneo Hall,2f."; música nº 24 |
| `FIELD/COLNE_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corneo Hall,2f."; música nº 24 |
| `FIELD/COLNE_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corneo Hall,2f." |
| `FIELD/COLNE_B1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sewer" |
| `FIELD/COLNE_B1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sewer"; músicas nº 29, 8, 11 |
| `FIELD/COLNE_B1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sewer" |
| `FIELD/COLNE_B3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sewer" |
| `FIELD/COLNE_B3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sewer"; músicas nº 29, 8 |
| `FIELD/COLNE_B3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sewer" |

</details>

<details>
<summary><b>COLO</b> – Gold Saucer, Battle Square (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/COLOIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Arena Lobby" |
| `FIELD/COLOIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Arena Lobby"; músicas nº 55, 56 |
| `FIELD/COLOIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Arena Lobby" |
| `FIELD/COLOIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Arena Lobby" |
| `FIELD/COLOIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Arena Lobby"; músicas nº 10, 55, 56 |
| `FIELD/COLOIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Arena Lobby" |
| `FIELD/COLOSS.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Battle Square" |
| `FIELD/COLOSS.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Battle Square"; músicas nº 10, 55, 56 |
| `FIELD/COLOSS.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Battle Square" |

</details>

<details>
<summary><b>CON</b> – Fort Condor (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CONDOR1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Base of Fort Condor" |
| `FIELD/CONDOR1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Base of Fort Condor" |
| `FIELD/CONDOR1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Base of Fort Condor" |
| `FIELD/CONDOR2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Entrance to Fort Condor" |
| `FIELD/CONDOR2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Entrance to Fort Condor"; música nº 22 |
| `FIELD/CONDOR2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Entrance to Fort Condor" |
| `FIELD/CONVIL_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Fort Condor" |
| `FIELD/CONVIL_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Fort Condor"; músicas nº 22, 58 |
| `FIELD/CONVIL_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Fort Condor" |
| `FIELD/CONVIL_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Watch Room" |
| `FIELD/CONVIL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Watch Room"; músicas nº 22, 8, 11 |
| `FIELD/CONVIL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Watch Room" |
| `FIELD/CONVIL_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Fort Condor¹ |
| `FIELD/CONVIL_3.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/CONVIL_3.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/CONVIL_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "top of the mountain" |
| `FIELD/CONVIL_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "top of the mountain"; música nº 22 |
| `FIELD/CONVIL_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "top of the mountain" |

</details>

<details>
<summary><b>COREL</b> – Corel¹ (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/COREL1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Corel¹ |
| `FIELD/COREL1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Corel¹ |
| `FIELD/COREL1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Corel¹ |
| `FIELD/COREL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Corel¹ |
| `FIELD/COREL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Corel¹; música nº 43 |
| `FIELD/COREL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Corel¹ |
| `FIELD/COREL3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Corel¹ |
| `FIELD/COREL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Corel¹; música nº 30 |
| `FIELD/COREL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Corel¹ |
| `FIELD/CORELIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Corel¹ |
| `FIELD/CORELIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Corel¹; música nº 43 |
| `FIELD/CORELIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Corel¹ |

</details>

<details>
<summary><b>COS</b> – Cosmo Canyon (48 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/COSIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Canyon" |
| `FIELD/COSIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon"; música nº 26 |
| `FIELD/COSIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COSIN1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Elder's Room" |
| `FIELD/COSIN1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Elder's Room"; música nº 26 |
| `FIELD/COSIN1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Elder's Room" |
| `FIELD/COSIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gate of Naught" |
| `FIELD/COSIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gate of Naught"; música nº 26 |
| `FIELD/COSIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gate of Naught" |
| `FIELD/COSIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Pub "Starlet"" |
| `FIELD/COSIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Pub "Starlet""; músicas nº 26, 58 |
| `FIELD/COSIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Pub "Starlet"" |
| `FIELD/COSIN4.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Cosmo Canyon" |
| `FIELD/COSIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon"; música nº 26 |
| `FIELD/COSIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COSIN5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sealed Cave" |
| `FIELD/COSIN5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sealed Cave"; música nº 26 |
| `FIELD/COSIN5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sealed Cave" |
| `FIELD/COSMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Shop" |
| `FIELD/COSMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Shop"; música nº 26 |
| `FIELD/COSMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Shop" |
| `FIELD/COSMIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Canyon" |
| `FIELD/COSMIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon"; música nº 26 |
| `FIELD/COSMIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COSMIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nanaki's Room" |
| `FIELD/COSMIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nanaki's Room"; música nº 26 |
| `FIELD/COSMIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nanaki's Room" |
| `FIELD/COSMIN6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shildra Inn" |
| `FIELD/COSMIN6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shildra Inn"; música nº 26 |
| `FIELD/COSMIN6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shildra Inn" |
| `FIELD/COSMIN7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/COSMIN7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; música nº 26 |
| `FIELD/COSMIN7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/COSMO.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Canyon" |
| `FIELD/COSMO.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon"; música nº 26 |
| `FIELD/COSMO.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COSMO2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Canyon" |
| `FIELD/COSMO2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon" |
| `FIELD/COSMO2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COS_BTM.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Canyon" |
| `FIELD/COS_BTM.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Canyon"; música nº 26 |
| `FIELD/COS_BTM.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Canyon" |
| `FIELD/COS_BTM2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cosmo Candle" |
| `FIELD/COS_BTM2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cosmo Candle"; músicas nº 10, 28, 26 |
| `FIELD/COS_BTM2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cosmo Candle" |
| `FIELD/COS_TOP.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Observatory" |
| `FIELD/COS_TOP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Observatory"; música nº 26 |
| `FIELD/COS_TOP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Observatory" |

</details>

<details>
<summary><b>CRATER</b> – Cratera (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CRATER_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Crater" |
| `FIELD/CRATER_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Crater"; músicas nº 72, 8 |
| `FIELD/CRATER_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Crater" |
| `FIELD/CRATER_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Crater" |
| `FIELD/CRATER_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Crater"; músicas nº 72, 8 |
| `FIELD/CRATER_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Crater" |

</details>

<details>
<summary><b>CRCIN</b> – Gold Saucer, bilheteria e sala de espera do Chocobo Square (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/CRCIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ticket Office" |
| `FIELD/CRCIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ticket Office"; músicas nº 55, 9 |
| `FIELD/CRCIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ticket Office" |
| `FIELD/CRCIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Waiting Room" |
| `FIELD/CRCIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Waiting Room"; música nº 9 |
| `FIELD/CRCIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Waiting Room" |

</details>

<details>
<summary><b>DATIAO</b> – Wutai, estátua Da-chao (24 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/DATIAO_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue". Idêntico a `FIELD/DATIAO_4.BSX` e mais 1 |
| `FIELD/DATIAO_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue". Idêntico a `FIELD/DATIAO_5.BSX` |
| `FIELD/DATIAO_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue". Idêntico a `FIELD/DATIAO_2.BSX` e mais 1 |
| `FIELD/DATIAO_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue". Idêntico a `FIELD/DATIAO_3.BSX` |
| `FIELD/DATIAO_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 11, 24, 59, 55, 46 |
| `FIELD/DATIAO_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue". Idêntico a `FIELD/DATIAO_2.BSX` e mais 1 |
| `FIELD/DATIAO_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai. Da-chao Statue" |
| `FIELD/DATIAO_8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai. Da-chao Statue"; músicas nº 77, 8 |
| `FIELD/DATIAO_8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai. Da-chao Statue" |

</details>

<details>
<summary><b>DEL</b> – Costa del Sol (27 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/DEL1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Costa del Sol Harbor" |
| `FIELD/DEL1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Costa del Sol Harbor"; música nº 36 |
| `FIELD/DEL1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Costa del Sol Harbor". Idêntico a `FIELD/DEL12.MIM` |
| `FIELD/DEL12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Costa del Sol harbor" |
| `FIELD/DEL12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Costa del Sol harbor"; música nº 30 |
| `FIELD/DEL12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Costa del Sol harbor". Idêntico a `FIELD/DEL1.MIM` |
| `FIELD/DEL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Costa del Sol" |
| `FIELD/DEL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Costa del Sol"; música nº 36 |
| `FIELD/DEL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Costa del Sol" |
| `FIELD/DEL3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Costa del Sol" |
| `FIELD/DEL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Costa del Sol" |
| `FIELD/DEL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Costa del Sol" |
| `FIELD/DELINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Costa del Sol Inn" |
| `FIELD/DELINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Costa del Sol Inn"; músicas nº 36, 58 |
| `FIELD/DELINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Costa del Sol Inn" |
| `FIELD/DELMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House for Sale" |
| `FIELD/DELMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House for Sale"; músicas nº 58, 36, 6 |
| `FIELD/DELMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House for Sale" |
| `FIELD/DELMIN12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cellar" |
| `FIELD/DELMIN12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cellar" |
| `FIELD/DELMIN12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cellar" |
| `FIELD/DELMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Johnny's New Home" |
| `FIELD/DELMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Johnny's New Home" |
| `FIELD/DELMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Johnny's New Home" |
| `FIELD/DELPB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bar" |
| `FIELD/DELPB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bar" |
| `FIELD/DELPB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bar" |

</details>

<details>
<summary><b>DESERT</b> – Deserto de Corel (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/DESERT1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Deserto de Corel¹ |
| `FIELD/DESERT1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Deserto de Corel¹; músicas nº 40, 8 |
| `FIELD/DESERT1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Deserto de Corel¹ |
| `FIELD/DESERT2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Corel Desert" |
| `FIELD/DESERT2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Desert"; músicas nº 40, 8 |
| `FIELD/DESERT2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Desert" |

</details>

<details>
<summary><b>EAL</b> – Casa de Aerith¹ (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/EALIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Casa de Aerith¹ |
| `FIELD/EALIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Casa de Aerith¹; músicas nº 38, 13 |
| `FIELD/EALIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Casa de Aerith¹ |
| `FIELD/EALIN_12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Casa de Aerith¹ |
| `FIELD/EALIN_12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Casa de Aerith¹; músicas nº 38, 13 |
| `FIELD/EALIN_12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Casa de Aerith¹ |
| `FIELD/EALIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Casa de Aerith¹ |
| `FIELD/EALIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Casa de Aerith¹; músicas nº 38, 58 |
| `FIELD/EALIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Casa de Aerith¹ |
| `FIELD/EALS_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Casa de Aerith¹ |
| `FIELD/EALS_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Casa de Aerith¹; música nº 38 |
| `FIELD/EALS_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Casa de Aerith¹ |

</details>

<details>
<summary><b>ELM</b> – Kalm (45 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ELM.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Kalm" |
| `FIELD/ELM.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Kalm"; músicas nº 10, 20 |
| `FIELD/ELM.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Kalm" |
| `FIELD/ELMIN1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 1f" |
| `FIELD/ELMIN1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 1f"; músicas nº 10, 20 |
| `FIELD/ELMIN1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 1f" |
| `FIELD/ELMIN1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 2f" |
| `FIELD/ELMIN1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 2f"; músicas nº 10, 20 |
| `FIELD/ELMIN1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 2f" |
| `FIELD/ELMIN2_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 1f" |
| `FIELD/ELMIN2_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 1f"; músicas nº 10, 20 |
| `FIELD/ELMIN2_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 1f" |
| `FIELD/ELMIN2_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 2f" |
| `FIELD/ELMIN2_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 2f"; músicas nº 10, 20 |
| `FIELD/ELMIN2_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 2f" |
| `FIELD/ELMIN3_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 1f" |
| `FIELD/ELMIN3_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 1f"; músicas nº 10, 20 |
| `FIELD/ELMIN3_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 1f" |
| `FIELD/ELMIN3_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 2f" |
| `FIELD/ELMIN3_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 2f"; músicas nº 10, 20 |
| `FIELD/ELMIN3_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 2f" |
| `FIELD/ELMIN4_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 1f" |
| `FIELD/ELMIN4_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 1f"; músicas nº 10, 20 |
| `FIELD/ELMIN4_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 1f" |
| `FIELD/ELMIN4_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House: 2f" |
| `FIELD/ELMIN4_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House: 2f"; músicas nº 10, 20 |
| `FIELD/ELMIN4_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House: 2f" |
| `FIELD/ELMINN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "1st floor of inn" |
| `FIELD/ELMINN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "1st floor of inn"; músicas nº 10, 20, 58 |
| `FIELD/ELMINN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "1st floor of inn" |
| `FIELD/ELMINN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inn: 2f" |
| `FIELD/ELMINN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inn: 2f"; músicas nº 34, 10, 20 |
| `FIELD/ELMINN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inn: 2f" |
| `FIELD/ELMPB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bar" |
| `FIELD/ELMPB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bar"; músicas nº 10, 20 |
| `FIELD/ELMPB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bar" |
| `FIELD/ELMTOW.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rear Tower (Pagoda)" |
| `FIELD/ELMTOW.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rear Tower (Pagoda)"; músicas nº 10, 20 |
| `FIELD/ELMTOW.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rear Tower (Pagoda)" |
| `FIELD/ELM_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/ELM_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; músicas nº 10, 20 |
| `FIELD/ELM_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/ELM_WA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/ELM_WA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store"; músicas nº 10, 20 |
| `FIELD/ELM_WA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>FR</b> – Fazenda de chocobos (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/FRCYO.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Chocobo Ranch" |
| `FIELD/FRCYO.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Chocobo Ranch"; músicas nº 33, 47, 58 |
| `FIELD/FRCYO.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Chocobo Ranch" |
| `FIELD/FRMIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Chocobo farm" |
| `FIELD/FRMIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Chocobo farm"; músicas nº 33, 58 |
| `FIELD/FRMIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Chocobo farm" |
| `FIELD/FR_E.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Fazenda de chocobos¹ |
| `FIELD/FR_E.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Fazenda de chocobos¹; músicas nº 11, 66 |
| `FIELD/FR_E.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Fazenda de chocobos¹ |

</details>

<details>
<summary><b>FSHIP</b> – Dirigível Highwind (36 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/FSHIP_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind" |
| `FIELD/FSHIP_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind" |
| `FIELD/FSHIP_12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "deck" |
| `FIELD/FSHIP_12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "deck"; músicas nº 73, 84, 93 |
| `FIELD/FSHIP_12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "deck" |
| `FIELD/FSHIP_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Dirigível Highwind¹ |
| `FIELD/FSHIP_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Dirigível Highwind¹; músicas nº 48, 13 |
| `FIELD/FSHIP_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Dirigível Highwind¹. Idêntico a `FIELD/FSHIP_23.MIM` e mais 1 |
| `FIELD/FSHIP_22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Dirigível Highwind¹ |
| `FIELD/FSHIP_22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Dirigível Highwind¹; música nº 30 |
| `FIELD/FSHIP_22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Dirigível Highwind¹ |
| `FIELD/FSHIP_23.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_23.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind"; músicas nº 48, 21 |
| `FIELD/FSHIP_23.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind". Idêntico a `FIELD/FSHIP_2.MIM` e mais 1 |
| `FIELD/FSHIP_24.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bridge" |
| `FIELD/FSHIP_24.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bridge"; músicas nº 30, 73 |
| `FIELD/FSHIP_24.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bridge" |
| `FIELD/FSHIP_25.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_25.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind"; músicas nº 73, 71, 94, 22, 48 |
| `FIELD/FSHIP_25.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind". Idêntico a `FIELD/FSHIP_2.MIM` e mais 1 |
| `FIELD/FSHIP_26.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/FSHIP_26.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/FSHIP_26.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/FSHIP_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind"; música nº 48 |
| `FIELD/FSHIP_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind" |
| `FIELD/FSHIP_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind"; música nº 48 |
| `FIELD/FSHIP_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind" |
| `FIELD/FSHIP_42.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside airship" |
| `FIELD/FSHIP_42.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside airship"; música nº 73 |
| `FIELD/FSHIP_42.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside airship" |
| `FIELD/FSHIP_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind" |
| `FIELD/FSHIP_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind" |
| `FIELD/FSHIP_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind" |

</details>

<details>
<summary><b>GAI</b> – Gaea's Cliff (36 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GAIAFOOT.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Base of Gaea's Cliff" |
| `FIELD/GAIAFOOT.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Base of Gaea's Cliff"; músicas nº 66, 8 |
| `FIELD/GAIAFOOT.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Base of Gaea's Cliff" |
| `FIELD/GAIA_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gaea's Cliff" |
| `FIELD/GAIA_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gaea's Cliff"; músicas nº 66, 8 |
| `FIELD/GAIA_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gaea's Cliff" |
| `FIELD/GAIA_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gaea's Cliff" |
| `FIELD/GAIA_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gaea's Cliff"; músicas nº 66, 8 |
| `FIELD/GAIA_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gaea's Cliff" |
| `FIELD/GAIA_31.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gaea's Cliff" |
| `FIELD/GAIA_31.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gaea's Cliff"; músicas nº 66, 8 |
| `FIELD/GAIA_31.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gaea's Cliff" |
| `FIELD/GAIA_32.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gaea's Cliff" |
| `FIELD/GAIA_32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gaea's Cliff"; músicas nº 66, 72 |
| `FIELD/GAIA_32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gaea's Cliff" |
| `FIELD/GAIIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8 |
| `FIELD/GAIIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8 |
| `FIELD/GAIIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8 |
| `FIELD/GAIIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 66, 8 |
| `FIELD/GAIIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8 |
| `FIELD/GAIIN_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8, 11 |
| `FIELD/GAIIN_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside of Gaea's Cliff" |
| `FIELD/GAIIN_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside of Gaea's Cliff"; músicas nº 29, 8 |
| `FIELD/GAIIN_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside of Gaea's Cliff" |

</details>

<details>
<summary><b>GAMES</b> – Gold Saucer, Wonder Square (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GAMES.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wonder Square" |
| `FIELD/GAMES.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wonder Square"; músicas nº 12, 55, 56 |
| `FIELD/GAMES.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wonder Square" |
| `FIELD/GAMES_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Building 1f." |
| `FIELD/GAMES_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Building 1f."; músicas nº 55, 56 |
| `FIELD/GAMES_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Building 1f." |
| `FIELD/GAMES_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Building 2f." |
| `FIELD/GAMES_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Building 2f."; músicas nº 55, 56 |
| `FIELD/GAMES_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Building 2f." |

</details>

<details>
<summary><b>GHOT</b> – Gold Saucer, Ghost Hotel (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GHOTEL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ghost Hotel" |
| `FIELD/GHOTEL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ghost Hotel"; músicas nº 55, 25 |
| `FIELD/GHOTEL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ghost Hotel" |
| `FIELD/GHOTIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hotel Lobby" |
| `FIELD/GHOTIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hotel Lobby"; músicas nº 55, 25, 58 |
| `FIELD/GHOTIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hotel Lobby". Idêntico a `FIELD/GHOTIN_4.MIM` |
| `FIELD/GHOTIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hotel" |
| `FIELD/GHOTIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hotel" |
| `FIELD/GHOTIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hotel" |
| `FIELD/GHOTIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hotel Shop" |
| `FIELD/GHOTIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hotel Shop"; músicas nº 55, 25 |
| `FIELD/GHOTIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hotel Shop" |
| `FIELD/GHOTIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hotel Lobby" |
| `FIELD/GHOTIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hotel Lobby"; música nº 34 |
| `FIELD/GHOTIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hotel Lobby". Idêntico a `FIELD/GHOTIN_1.MIM` |

</details>

<details>
<summary><b>GIDUN</b> – Caverna dos Gi (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GIDUN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave of the Gi" |
| `FIELD/GIDUN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave of the Gi"; músicas nº 25, 8 |
| `FIELD/GIDUN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave of the Gi" |
| `FIELD/GIDUN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave of the Gi" |
| `FIELD/GIDUN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave of the Gi"; músicas nº 25, 8 |
| `FIELD/GIDUN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave of the Gi" |
| `FIELD/GIDUN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave of the Gi" |
| `FIELD/GIDUN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave of the Gi"; músicas nº 25, 8, 11 |
| `FIELD/GIDUN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave of the Gi" |
| `FIELD/GIDUN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave of the Gi" |
| `FIELD/GIDUN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave of the Gi"; músicas nº 25, 8 |
| `FIELD/GIDUN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave of the Gi" |

</details>

<details>
<summary><b>GLD</b> – Gold Saucer, entrada e teleférico (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GLDELEV.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Gold Saucer¹ |
| `FIELD/GLDELEV.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Gold Saucer¹ |
| `FIELD/GLDELEV.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Gold Saucer¹ |
| `FIELD/GLDGATE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Terminal Floor" |
| `FIELD/GLDGATE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Terminal Floor"; músicas nº 12, 55, 56 |
| `FIELD/GLDGATE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Terminal Floor" |
| `FIELD/GLDINFO.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Gold Saucer¹ |
| `FIELD/GLDINFO.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Gold Saucer¹ |
| `FIELD/GLDINFO.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Gold Saucer¹ |
| `FIELD/GLDST.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ropeway Station" |
| `FIELD/GLDST.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ropeway Station"; músicas nº 55, 56 |
| `FIELD/GLDST.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ropeway Station" |

</details>

<details>
<summary><b>GNMK</b> – Gongaga, reator destruído (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GNMK.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Meltdown Reactor" |
| `FIELD/GNMK.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Meltdown Reactor"; músicas nº 7, 8 |
| `FIELD/GNMK.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Meltdown Reactor" |
| `FIELD/GNMKF.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Meltdown Reactor" |
| `FIELD/GNMKF.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Meltdown Reactor"; músicas nº 72, 14, 8 |
| `FIELD/GNMKF.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Meltdown Reactor" |

</details>

<details>
<summary><b>GON</b> – Gongaga (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/GONGAGA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gongaga Village" |
| `FIELD/GONGAGA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gongaga Village"; música nº 10 |
| `FIELD/GONGAGA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gongaga Village" |
| `FIELD/GONJUN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Jungle" |
| `FIELD/GONJUN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Jungle"; músicas nº 72, 14, 8 |
| `FIELD/GONJUN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Jungle" |
| `FIELD/GONJUN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Jungle" |
| `FIELD/GONJUN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Jungle"; músicas nº 72, 14, 8, 46 |
| `FIELD/GONJUN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Jungle" |
| `FIELD/GON_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/GON_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; música nº 10 |
| `FIELD/GON_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/GON_WA1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapons Store" |
| `FIELD/GON_WA1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapons Store"; música nº 10 |
| `FIELD/GON_WA1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapons Store" |
| `FIELD/GON_WA2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapons Store" |
| `FIELD/GON_WA2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapons Store"; música nº 10 |
| `FIELD/GON_WA2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapons Store" |

</details>

<details>
<summary><b>HIDEWAY</b> – Passagem escondida (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/HIDEWAY1.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Hidden Passage". Idêntico a `FIELD/HIDEWAY2.BSX` |
| `FIELD/HIDEWAY1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hidden Passage"; música nº 77 |
| `FIELD/HIDEWAY1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hidden Passage" |
| `FIELD/HIDEWAY2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Hidden Passage". Idêntico a `FIELD/HIDEWAY1.BSX` |
| `FIELD/HIDEWAY2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hidden Passage"; música nº 77 |
| `FIELD/HIDEWAY2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hidden Passage" |
| `FIELD/HIDEWAY3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hidden Passage" |
| `FIELD/HIDEWAY3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hidden Passage"; música nº 77 |
| `FIELD/HIDEWAY3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hidden Passage" |

</details>

<details>
<summary><b>HILL</b> – Colina¹ (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/HILL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de uma colina¹ |
| `FIELD/HILL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de uma colina¹; música nº 34 |
| `FIELD/HILL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de uma colina¹. Idêntico a `FIELD/HILL2.MIM` |
| `FIELD/HILL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de uma colina¹ |
| `FIELD/HILL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de uma colina¹; música nº 43 |
| `FIELD/HILL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de uma colina¹. Idêntico a `FIELD/HILL.MIM` |

</details>

<details>
<summary><b>HOLU</b> – Base de Gaea's Cliff (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/HOLU_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Base of Gaea's Cliff" |
| `FIELD/HOLU_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Base of Gaea's Cliff"; músicas nº 20, 58 |
| `FIELD/HOLU_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Base of Gaea's Cliff" |
| `FIELD/HOLU_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Base of Gaea's Cliff" |
| `FIELD/HOLU_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Base of Gaea's Cliff"; músicas nº 20, 58 |
| `FIELD/HOLU_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Base of Gaea's Cliff" |

</details>

<details>
<summary><b>HYOU</b> – Grande Geleira (60 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/HYOU1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/HYOU1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU10.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/HYOU10.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU10.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU11.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU13_1.BSX` e mais 5 |
| `FIELD/HYOU11.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU11.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave" |
| `FIELD/HYOU12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave"; músicas nº 78, 8 |
| `FIELD/HYOU12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave" |
| `FIELD/HYOU13_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/HYOU13_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU13_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU13_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave" |
| `FIELD/HYOU13_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave"; músicas nº 78, 8, 11 |
| `FIELD/HYOU13_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave" |
| `FIELD/HYOU14.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/HYOU14.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/HYOU14.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/HYOU2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/HYOU2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU7.BSX` |
| `FIELD/HYOU3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU5_4.BSX` e mais 3 |
| `FIELD/HYOU4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU5_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/HYOU5_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU5_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU5_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/HYOU5_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU5_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU5_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave" |
| `FIELD/HYOU5_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave"; músicas nº 78, 8 |
| `FIELD/HYOU5_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave" |
| `FIELD/HYOU5_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU4.BSX` e mais 3 |
| `FIELD/HYOU5_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU5_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU4.BSX` e mais 3 |
| `FIELD/HYOU6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU3.BSX` |
| `FIELD/HYOU7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU8_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU4.BSX` e mais 3 |
| `FIELD/HYOU8_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU8_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOU8_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cave" |
| `FIELD/HYOU8_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cave"; músicas nº 78, 8 |
| `FIELD/HYOU8_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cave" |
| `FIELD/HYOU9.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU4.BSX` e mais 3 |
| `FIELD/HYOU9.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/HYOU9.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/HYOUMAP.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Mapa da Grande Geleira¹ |
| `FIELD/HYOUMAP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mapa da Grande Geleira¹ |
| `FIELD/HYOUMAP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mapa da Grande Geleira¹ |

</details>

<details>
<summary><b>ICEDUN</b> – Frostbite Cave (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ICEDUN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Frostbite Cave" |
| `FIELD/ICEDUN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Frostbite Cave"; músicas nº 78, 8 |
| `FIELD/ICEDUN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Frostbite Cave" |
| `FIELD/ICEDUN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Frostbite Cave" |
| `FIELD/ICEDUN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Frostbite Cave"; músicas nº 78, 8 |
| `FIELD/ICEDUN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Frostbite Cave" |

</details>

<details>
<summary><b>IT</b> – Mideel (33 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ITHILL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mideel¹ |
| `FIELD/ITHILL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mideel¹ |
| `FIELD/ITHILL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mideel¹ |
| `FIELD/ITHOS.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,Clinic" |
| `FIELD/ITHOS.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,Clinic"; músicas nº 50, 64, 71, 58 |
| `FIELD/ITHOS.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,Clinic" |
| `FIELD/ITMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,House1" |
| `FIELD/ITMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,House1"; música nº 57 |
| `FIELD/ITMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,House1" |
| `FIELD/ITMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,House2" |
| `FIELD/ITMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,House2"; música nº 57 |
| `FIELD/ITMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,House2" |
| `FIELD/ITOWN12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel" |
| `FIELD/ITOWN12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel"; músicas nº 64, 57 |
| `FIELD/ITOWN12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel". Idêntico a `FIELD/ITOWN1A.MIM` |
| `FIELD/ITOWN1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel" |
| `FIELD/ITOWN1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel"; músicas nº 84, 57, 50 |
| `FIELD/ITOWN1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel". Idêntico a `FIELD/ITOWN12.MIM` |
| `FIELD/ITOWN1B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel" |
| `FIELD/ITOWN1B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel"; músicas nº 57, 58, 9 |
| `FIELD/ITOWN1B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel" |
| `FIELD/ITOWN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mideel¹ |
| `FIELD/ITOWN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mideel¹ |
| `FIELD/ITOWN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mideel¹ |
| `FIELD/ITOWN_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,Item Store" |
| `FIELD/ITOWN_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,Item Store"; música nº 9 |
| `FIELD/ITOWN_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,Item Store" |
| `FIELD/ITOWN_M.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,Materia Store" |
| `FIELD/ITOWN_M.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,Materia Store"; música nº 9 |
| `FIELD/ITOWN_M.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,Materia Store" |
| `FIELD/ITOWN_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mideel,Weapon Store" |
| `FIELD/ITOWN_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mideel,Weapon Store"; música nº 9 |
| `FIELD/ITOWN_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mideel,Weapon Store" |

</details>

<details>
<summary><b>JAIL</b> – Prisão de Corel (27 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/JAIL1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corel Prison" |
| `FIELD/JAIL1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Prison"; músicas nº 40, 8 |
| `FIELD/JAIL1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Prison" |
| `FIELD/JAIL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corel Prison" |
| `FIELD/JAIL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Prison"; músicas nº 40, 8 |
| `FIELD/JAIL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Prison" |
| `FIELD/JAIL3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corel Prison" |
| `FIELD/JAIL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Prison"; músicas nº 40, 8 |
| `FIELD/JAIL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Prison" |
| `FIELD/JAIL4.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Corel Prison" |
| `FIELD/JAIL4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Prison"; músicas nº 40, 8 |
| `FIELD/JAIL4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Prison" |
| `FIELD/JAILIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Basement" |
| `FIELD/JAILIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Basement"; músicas nº 40, 8 |
| `FIELD/JAILIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Basement" |
| `FIELD/JAILIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mayor's Old House" |
| `FIELD/JAILIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mayor's Old House" |
| `FIELD/JAILIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mayor's Old House" |
| `FIELD/JAILIN3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Prisão de Corel¹ |
| `FIELD/JAILIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Prisão de Corel¹; música nº 58 |
| `FIELD/JAILIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Prisão de Corel¹ |
| `FIELD/JAILIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Container" |
| `FIELD/JAILIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Container"; música nº 70 |
| `FIELD/JAILIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Container" |
| `FIELD/JAILPB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Prison Pub" |
| `FIELD/JAILPB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Prison Pub"; música nº 40 |
| `FIELD/JAILPB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Prison Pub" |

</details>

<details>
<summary><b>JET</b> – Gold Saucer, Speed Square (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/JET.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Speed square" |
| `FIELD/JET.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Speed square"; músicas nº 55, 56 |
| `FIELD/JET.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Speed square" |
| `FIELD/JETIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Platform" |
| `FIELD/JETIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Platform"; músicas nº 55, 56 |
| `FIELD/JETIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Platform" |

</details>

<details>
<summary><b>JT</b> – Templo dos Anciões (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/JTEMPL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/JTEMPL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8, 66 |
| `FIELD/JTEMPL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/JTEMPLB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/JTEMPLB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8, 66, 41, 76 |
| `FIELD/JTEMPLB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/JTEMPLC.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/JTEMPLC.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 41, 76 |
| `FIELD/JTEMPLC.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/JTMPIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/JTMPIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; música nº 69 |
| `FIELD/JTMPIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/JTMPIN2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Temple of the Ancients" |
| `FIELD/JTMPIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients" |
| `FIELD/JTMPIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |

</details>

<details>
<summary><b>JUN</b> – Junon (159 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/JUNAIR.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Airport" |
| `FIELD/JUNAIR.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Airport"; músicas nº 83, 8, 84, 17, 66 |
| `FIELD/JUNAIR.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Airport" |
| `FIELD/JUNAIR2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Airport" |
| `FIELD/JUNAIR2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Airport"; músicas nº 84, 66, 83, 8 |
| `FIELD/JUNAIR2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Airport" |
| `FIELD/JUNBIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Branch, 1f." |
| `FIELD/JUNBIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Branch, 1f." |
| `FIELD/JUNBIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Branch, 1f." |
| `FIELD/JUNBIN12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Branch, 2f." |
| `FIELD/JUNBIN12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Branch, 2f."; músicas nº 83, 46 |
| `FIELD/JUNBIN12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Branch, 2f." |
| `FIELD/JUNBIN21.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Office" |
| `FIELD/JUNBIN21.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Office" |
| `FIELD/JUNBIN21.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Office" |
| `FIELD/JUNBIN22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Office" |
| `FIELD/JUNBIN22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Office"; músicas nº 84, 66 |
| `FIELD/JUNBIN22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Office" |
| `FIELD/JUNBIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Dr.'s Office" |
| `FIELD/JUNBIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Dr.'s Office"; músicas nº 19, 46 |
| `FIELD/JUNBIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Dr.'s Office" |
| `FIELD/JUNBIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Press Room" |
| `FIELD/JUNBIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Press Room"; músicas nº 84, 55 |
| `FIELD/JUNBIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Press Room" |
| `FIELD/JUNBIN5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gas Room" |
| `FIELD/JUNBIN5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gas Room"; música nº 76 |
| `FIELD/JUNBIN5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gas Room" |
| `FIELD/JUNDOC1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Dock" |
| `FIELD/JUNDOC1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Dock"; músicas nº 83, 17, 6 |
| `FIELD/JUNDOC1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Dock" |
| `FIELD/JUNDOC1B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Dock" |
| `FIELD/JUNDOC1B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Dock" |
| `FIELD/JUNDOC1B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Dock" |
| `FIELD/JUNELE1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Elevator" |
| `FIELD/JUNELE1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Elevator"; músicas nº 55, 8 |
| `FIELD/JUNELE1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Elevator" |
| `FIELD/JUNELE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Elevator" |
| `FIELD/JUNELE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Elevator" |
| `FIELD/JUNELE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Elevator" |
| `FIELD/JUNIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Airport Path" |
| `FIELD/JUNIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Airport Path"; músicas nº 8, 83, 17 |
| `FIELD/JUNIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Airport Path" |
| `FIELD/JUNIN1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Locker Room" |
| `FIELD/JUNIN1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Locker Room"; músicas nº 6, 83, 17 |
| `FIELD/JUNIN1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Locker Room" |
| `FIELD/JUNIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Path 2" |
| `FIELD/JUNIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Path 2"; músicas nº 17, 8, 46, 84, 83 |
| `FIELD/JUNIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Path 2" |
| `FIELD/JUNIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Path" |
| `FIELD/JUNIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Path"; músicas nº 8, 83, 17 |
| `FIELD/JUNIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Path" |
| `FIELD/JUNIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Path" |
| `FIELD/JUNIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Path"; músicas nº 8, 55, 83, 17 |
| `FIELD/JUNIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Path" |
| `FIELD/JUNIN5.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Junon Path" |
| `FIELD/JUNIN5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Path"; músicas nº 8, 55 |
| `FIELD/JUNIN5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Path" |
| `FIELD/JUNIN6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Path" |
| `FIELD/JUNIN6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Path"; músicas nº 8, 55 |
| `FIELD/JUNIN6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Path" |
| `FIELD/JUNIN7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Elevator" |
| `FIELD/JUNIN7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Elevator" |
| `FIELD/JUNIN7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Elevator" |
| `FIELD/JUNINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon Inn" |
| `FIELD/JUNINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon Inn"; músicas nº 83, 17, 58 |
| `FIELD/JUNINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon Inn" |
| `FIELD/JUNMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Barracks" |
| `FIELD/JUNMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Barracks"; músicas nº 83, 17 |
| `FIELD/JUNMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Barracks" |
| `FIELD/JUNMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Barracks" |
| `FIELD/JUNMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Barracks" |
| `FIELD/JUNMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Barracks" |
| `FIELD/JUNMIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Barracks" |
| `FIELD/JUNMIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Barracks" |
| `FIELD/JUNMIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Barracks" |
| `FIELD/JUNMIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Barracks" |
| `FIELD/JUNMIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Barracks" |
| `FIELD/JUNMIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Barracks" |
| `FIELD/JUNMIN5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Barracks" |
| `FIELD/JUNMIN5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Barracks" |
| `FIELD/JUNMIN5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Barracks" |
| `FIELD/JUNMON.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/JUNMON.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/JUNMON.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/JUNON.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Upper Junon" |
| `FIELD/JUNON.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Upper Junon" |
| `FIELD/JUNON.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Upper Junon" |
| `FIELD/JUNONE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Aljunon" |
| `FIELD/JUNONE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Aljunon"; música nº 84 |
| `FIELD/JUNONE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Aljunon" |
| `FIELD/JUNONE22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Junon¹ |
| `FIELD/JUNONE22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Junon¹ |
| `FIELD/JUNONE22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Junon¹ |
| `FIELD/JUNONE3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Aljunon" |
| `FIELD/JUNONE3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Aljunon" |
| `FIELD/JUNONE3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Aljunon" |
| `FIELD/JUNONE4.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Canon" |
| `FIELD/JUNONE4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Canon"; música nº 66 |
| `FIELD/JUNONE4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Canon" |
| `FIELD/JUNONE5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Junon branch,(ext.)" |
| `FIELD/JUNONE5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Junon branch,(ext.)"; música nº 66 |
| `FIELD/JUNONE5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Junon branch,(ext.)" |
| `FIELD/JUNONE6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Canon" |
| `FIELD/JUNONE6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Canon"; música nº 66 |
| `FIELD/JUNONE6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Canon" |
| `FIELD/JUNONE7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Canon" |
| `FIELD/JUNONE7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Canon"; músicas nº 66, 48 |
| `FIELD/JUNONE7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Canon" |
| `FIELD/JUNONL1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Lower Junon" |
| `FIELD/JUNONL1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Junon"; músicas nº 83, 17 |
| `FIELD/JUNONL1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Junon" |
| `FIELD/JUNONL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Lower Junon" |
| `FIELD/JUNONL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Junon" |
| `FIELD/JUNONL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Junon" |
| `FIELD/JUNONL3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Lower Junon". Idêntico a `FIELD/JUNONR3.BSX` |
| `FIELD/JUNONL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Lower Junon"; músicas nº 83, 17 |
| `FIELD/JUNONL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Lower Junon" |
| `FIELD/JUNONR1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Upper Junon" |
| `FIELD/JUNONR1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Upper Junon" |
| `FIELD/JUNONR1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Upper Junon" |
| `FIELD/JUNONR2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Upper Junon" |
| `FIELD/JUNONR2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Upper Junon" |
| `FIELD/JUNONR2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Upper Junon" |
| `FIELD/JUNONR3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Upper Junon". Idêntico a `FIELD/JUNONL3.BSX` |
| `FIELD/JUNONR3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Upper Junon"; músicas nº 83, 17 |
| `FIELD/JUNONR3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Upper Junon" |
| `FIELD/JUNONR4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Upper Junon" |
| `FIELD/JUNONR4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Upper Junon" |
| `FIELD/JUNONR4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Upper Junon" |
| `FIELD/JUNPB_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Member's Bar" |
| `FIELD/JUNPB_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Member's Bar"; música nº 46 |
| `FIELD/JUNPB_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Member's Bar" |
| `FIELD/JUNPB_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Respectable Inn" |
| `FIELD/JUNPB_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Respectable Inn"; música nº 29 |
| `FIELD/JUNPB_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Respectable Inn" |
| `FIELD/JUNPB_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bar" |
| `FIELD/JUNPB_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bar"; música nº 46 |
| `FIELD/JUNPB_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bar" |
| `FIELD/JUNSBD1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Submarine Dock" |
| `FIELD/JUNSBD1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Submarine Dock"; músicas nº 55, 8 |
| `FIELD/JUNSBD1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Submarine Dock" |
| `FIELD/JUN_A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/JUN_A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store" |
| `FIELD/JUN_A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/JUN_I1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/JUN_I1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store" |
| `FIELD/JUN_I1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/JUN_I2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Store" |
| `FIELD/JUN_I2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Store" |
| `FIELD/JUN_I2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Store" |
| `FIELD/JUN_M.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Store" |
| `FIELD/JUN_M.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Store" |
| `FIELD/JUN_M.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Store" |
| `FIELD/JUN_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/JUN_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store"; músicas nº 83, 17 |
| `FIELD/JUN_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |
| `FIELD/JUN_WA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/JUN_WA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store" |
| `FIELD/JUN_WA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>KURO</b> – Templo dos Anciões, interior (39 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/KURO_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_10.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_10.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_10.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_11.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Temple of the Ancients" |
| `FIELD/KURO_11.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_11.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8, 25, 50, 11, 12 |
| `FIELD/KURO_12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; música nº 69 |
| `FIELD/KURO_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 41, 69 |
| `FIELD/KURO_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 69, 8 |
| `FIELD/KURO_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients" |
| `FIELD/KURO_8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 41, 69 |
| `FIELD/KURO_8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients". Idêntico a `FIELD/KURO_82.MIM` |
| `FIELD/KURO_82.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Temple of the Ancients" |
| `FIELD/KURO_82.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Temple of the Ancients"; músicas nº 50, 41, 69, 8, 76, 11 |
| `FIELD/KURO_82.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Temple of the Ancients". Idêntico a `FIELD/KURO_8.MIM` |
| `FIELD/KURO_9.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Templo dos Anciões¹ |
| `FIELD/KURO_9.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Templo dos Anciões¹; músicas nº 50, 69, 41 |
| `FIELD/KURO_9.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Templo dos Anciões¹ |

</details>

<details>
<summary><b>LAS</b> – Cratera do Norte e batalha final (78 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/LAS0_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Highwind, On deck" |
| `FIELD/LAS0_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Highwind, On deck"; música nº 66 |
| `FIELD/LAS0_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Highwind, On deck" |
| `FIELD/LAS0_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Northern Cave Crater" |
| `FIELD/LAS0_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Northern Cave Crater"; música nº 66 |
| `FIELD/LAS0_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Northern Cave Crater" |
| `FIELD/LAS0_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Northern Cave" |
| `FIELD/LAS0_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Northern Cave"; músicas nº 66, 8 |
| `FIELD/LAS0_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Northern Cave" |
| `FIELD/LAS0_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS0_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS0_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS0_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS0_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS0_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS0_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS0_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS0_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS0_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS0_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS0_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS0_8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS0_8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS0_8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 4, 8 |
| `FIELD/LAS1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 4, 8 |
| `FIELD/LAS1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS1_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS1_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 4, 8 |
| `FIELD/LAS1_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS1_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS1_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 4, 8 |
| `FIELD/LAS1_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS2_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS2_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 87, 8 |
| `FIELD/LAS2_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS2_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS2_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 80, 8 |
| `FIELD/LAS2_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS2_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS2_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 80, 8 |
| `FIELD/LAS2_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS2_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/LAS2_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 80, 8 |
| `FIELD/LAS2_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/LAS3_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Nothern Cave" |
| `FIELD/LAS3_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Nothern Cave"; músicas nº 87, 8 |
| `FIELD/LAS3_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Nothern Cave" |
| `FIELD/LAS3_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Nothern Cave" |
| `FIELD/LAS3_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Nothern Cave"; músicas nº 87, 8 |
| `FIELD/LAS3_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Nothern Cave" |
| `FIELD/LAS3_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Nothern Cave" |
| `FIELD/LAS3_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Nothern Cave"; músicas nº 87, 8 |
| `FIELD/LAS3_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Nothern Cave" |
| `FIELD/LAS4_0.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bottom of Nothern Cave" |
| `FIELD/LAS4_0.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bottom of Nothern Cave"; músicas nº 66, 51 |
| `FIELD/LAS4_0.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bottom of Nothern Cave" |
| `FIELD/LAS4_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bottom of Nothern Cave" |
| `FIELD/LAS4_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bottom of Nothern Cave"; música nº 66 |
| `FIELD/LAS4_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bottom of Nothern Cave" |
| `FIELD/LAS4_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside the Planet" |
| `FIELD/LAS4_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside the Planet"; música nº 53 |
| `FIELD/LAS4_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside the Planet" |
| `FIELD/LAS4_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside the Planet" |
| `FIELD/LAS4_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside the Planet"; música nº 53 |
| `FIELD/LAS4_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside the Planet" |
| `FIELD/LAS4_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Cratera do Norte, fundo¹ |
| `FIELD/LAS4_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Cratera do Norte, fundo¹; música nº 85 |
| `FIELD/LAS4_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Cratera do Norte, fundo¹. Idêntico a `FIELD/LAS4_42.MIM` |
| `FIELD/LAS4_42.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Cratera do Norte, fundo¹ |
| `FIELD/LAS4_42.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Cratera do Norte, fundo¹ |
| `FIELD/LAS4_42.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Cratera do Norte, fundo¹. Idêntico a `FIELD/LAS4_4.MIM` |
| `FIELD/LASTMAP.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário da batalha final¹ |
| `FIELD/LASTMAP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário da batalha final¹; músicas nº 88, 92, 82 |
| `FIELD/LASTMAP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário da batalha final¹ |

</details>

<details>
<summary><b>LIFE</b> – Lifestream¹ (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/LIFE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Lifestream¹. Idêntico a `FIELD/LIFE2.BSX` |
| `FIELD/LIFE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Lifestream¹ |
| `FIELD/LIFE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Lifestream¹. Idêntico a `FIELD/LIFE2.MIM` |
| `FIELD/LIFE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Lifestream¹. Idêntico a `FIELD/LIFE.BSX` |
| `FIELD/LIFE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Lifestream¹ |
| `FIELD/LIFE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Lifestream¹. Idêntico a `FIELD/LIFE.MIM` |

</details>

<details>
<summary><b>LOS</b> – Capital Esquecida (30 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/LOSIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Capital Esquecida¹ |
| `FIELD/LOSIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Capital Esquecida¹; músicas nº 10, 75 |
| `FIELD/LOSIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Capital Esquecida¹ |
| `FIELD/LOSIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten Capital" |
| `FIELD/LOSIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 34, 10, 75 |
| `FIELD/LOSIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |
| `FIELD/LOSIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten Capital" |
| `FIELD/LOSIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 10, 75 |
| `FIELD/LOSIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |
| `FIELD/LOSINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten Capital" |
| `FIELD/LOSINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 10, 75, 58 |
| `FIELD/LOSINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |
| `FIELD/LOSLAKE1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten City" |
| `FIELD/LOSLAKE1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 10, 75, 49 |
| `FIELD/LOSLAKE1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |
| `FIELD/LOSLAKE2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Forgotten City" |
| `FIELD/LOSLAKE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 10, 75 |
| `FIELD/LOSLAKE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |
| `FIELD/LOSLAKE3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Capital Esquecida¹ |
| `FIELD/LOSLAKE3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Capital Esquecida¹ |
| `FIELD/LOSLAKE3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Capital Esquecida¹ |
| `FIELD/LOST1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten Capital" |
| `FIELD/LOST1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 10, 75 |
| `FIELD/LOST1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |
| `FIELD/LOST2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten Capital" |
| `FIELD/LOST2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 10, 75 |
| `FIELD/LOST2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |
| `FIELD/LOST3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Forgotten Capital" |
| `FIELD/LOST3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten Capital"; músicas nº 10, 75 |
| `FIELD/LOST3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten Capital" |

</details>

<details>
<summary><b>MD1</b> – Midgar, Setor 1 (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MD1STIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Platform" |
| `FIELD/MD1STIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Platform"; músicas nº 3, 2 |
| `FIELD/MD1STIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Platform" |
| `FIELD/MD1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 1 Station" |
| `FIELD/MD1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 1 Station"; música nº 3 |
| `FIELD/MD1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 1 Station" |
| `FIELD/MD1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 1" |
| `FIELD/MD1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 1"; música nº 3 |
| `FIELD/MD1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 1" |

</details>

<details>
<summary><b>MD8</b> – Midgar, Setor 8 (36 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MD8BRDG.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 8" |
| `FIELD/MD8BRDG.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 8"; músicas nº 10, 8 |
| `FIELD/MD8BRDG.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 8" |
| `FIELD/MD8BRDG2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Midgar, Sector 8" |
| `FIELD/MD8BRDG2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Midgar, Sector 8"; músicas nº 3, 30 |
| `FIELD/MD8BRDG2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Midgar, Sector 8" |
| `FIELD/MD8_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 8" |
| `FIELD/MD8_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 8"; música nº 10 |
| `FIELD/MD8_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 8" |
| `FIELD/MD8_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 8¹; música nº 10 |
| `FIELD/MD8_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 8¹; músicas nº 8, 10 |
| `FIELD/MD8_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_32.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Midgar, Sector 8" |
| `FIELD/MD8_32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Midgar, Sector 8"; músicas nº 3, 8 |
| `FIELD/MD8_32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Midgar, Sector 8" |
| `FIELD/MD8_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "8th Street" |
| `FIELD/MD8_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "8th Street"; músicas nº 73, 8 |
| `FIELD/MD8_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "8th Street" |
| `FIELD/MD8_52.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_52.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 8¹; música nº 94 |
| `FIELD/MD8_52.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 8¹ |
| `FIELD/MD8_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Midgar, Sector 8" |
| `FIELD/MD8_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Midgar, Sector 8"; músicas nº 3, 73, 8 |
| `FIELD/MD8_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Midgar, Sector 8" |
| `FIELD/MD8_B1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 8, Underground" |
| `FIELD/MD8_B1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 8, Underground"; músicas nº 3, 8 |
| `FIELD/MD8_B1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 8, Underground" |
| `FIELD/MD8_B2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 8, Underground" |
| `FIELD/MD8_B2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 8, Underground"; músicas nº 3, 8 |
| `FIELD/MD8_B2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 8, Underground" |

</details>

<details>
<summary><b>MDS5</b> – Midgar, favela do Setor 5 (27 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MDS5_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 5 Slum" |
| `FIELD/MDS5_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 5 Slum"; música nº 32 |
| `FIELD/MDS5_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 5 Slum" |
| `FIELD/MDS5_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 5 Slum" |
| `FIELD/MDS5_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 5 Slum"; músicas nº 32, 8 |
| `FIELD/MDS5_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 5 Slum" |
| `FIELD/MDS5_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 5 Slum" |
| `FIELD/MDS5_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 5 Slum"; músicas nº 32, 8 |
| `FIELD/MDS5_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 5 Slum" |
| `FIELD/MDS5_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 5 Slum" |
| `FIELD/MDS5_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 5 Slum"; música nº 38 |
| `FIELD/MDS5_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 5 Slum" |
| `FIELD/MDS5_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Slum Outskirts" |
| `FIELD/MDS5_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Slum Outskirts"; música nº 65 |
| `FIELD/MDS5_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Slum Outskirts" |
| `FIELD/MDS5_DK.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Earthen Pipe" |
| `FIELD/MDS5_DK.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Earthen Pipe"; música nº 32 |
| `FIELD/MDS5_DK.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Earthen Pipe" |
| `FIELD/MDS5_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/MDS5_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; música nº 32 |
| `FIELD/MDS5_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/MDS5_M.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia store" |
| `FIELD/MDS5_M.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia store"; música nº 32 |
| `FIELD/MDS5_M.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia store" |
| `FIELD/MDS5_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/MDS5_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store"; música nº 32 |
| `FIELD/MDS5_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>MDS6</b> – Midgar, Setor 6 (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MDS6_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 6" |
| `FIELD/MDS6_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 6"; músicas nº 32, 8 |
| `FIELD/MDS6_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 6" |
| `FIELD/MDS6_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 6 park" |
| `FIELD/MDS6_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 6 park"; músicas nº 38, 32 |
| `FIELD/MDS6_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 6 park" |
| `FIELD/MDS6_22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 6 park" |
| `FIELD/MDS6_22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 6 park"; músicas nº 34, 32 |
| `FIELD/MDS6_22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 6 park" |
| `FIELD/MDS6_3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Sector 6" |
| `FIELD/MDS6_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 6"; música nº 32 |
| `FIELD/MDS6_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 6" |

</details>

<details>
<summary><b>MDS7</b> – Midgar, favela do Setor 7 (42 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MDS7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Slums" |
| `FIELD/MDS7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Slums"; música nº 35 |
| `FIELD/MDS7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Slums" |
| `FIELD/MDS7PB_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "7th Heaven" |
| `FIELD/MDS7PB_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "7th Heaven"; músicas nº 42, 35, 58 |
| `FIELD/MDS7PB_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "7th Heaven" |
| `FIELD/MDS7PB_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "AVALANCHE Hideout" |
| `FIELD/MDS7PB_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "AVALANCHE Hideout"; músicas nº 42, 34, 58 |
| `FIELD/MDS7PB_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "AVALANCHE Hideout" |
| `FIELD/MDS7PLR1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Slums" |
| `FIELD/MDS7PLR1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Slums"; músicas nº 8, 42, 35, 34 |
| `FIELD/MDS7PLR1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Slums" |
| `FIELD/MDS7PLR2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Mechanized Tower" |
| `FIELD/MDS7PLR2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Mechanized Tower" |
| `FIELD/MDS7PLR2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Mechanized Tower" |
| `FIELD/MDS7ST1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Train Graveyard" |
| `FIELD/MDS7ST1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Train Graveyard"; músicas nº 10, 8 |
| `FIELD/MDS7ST1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Train Graveyard" |
| `FIELD/MDS7ST2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Train Graveyard" |
| `FIELD/MDS7ST2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Train Graveyard"; músicas nº 34, 10, 8 |
| `FIELD/MDS7ST2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Train Graveyard" |
| `FIELD/MDS7ST3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Station" |
| `FIELD/MDS7ST3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Station"; música nº 13 |
| `FIELD/MDS7ST3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Station" |
| `FIELD/MDS7ST32.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 7¹ |
| `FIELD/MDS7ST32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 7¹ |
| `FIELD/MDS7ST32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 7¹. Idêntico a `FIELD/MDS7ST33.MIM` |
| `FIELD/MDS7ST33.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, Setor 7¹ |
| `FIELD/MDS7ST33.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, Setor 7¹; música nº 34 |
| `FIELD/MDS7ST33.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, Setor 7¹. Idêntico a `FIELD/MDS7ST32.MIM` |
| `FIELD/MDS7_IM.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Item Store" |
| `FIELD/MDS7_IM.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Item Store" |
| `FIELD/MDS7_IM.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Item Store" |
| `FIELD/MDS7_W1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Weapon Shop" |
| `FIELD/MDS7_W1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Weapon Shop" |
| `FIELD/MDS7_W1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Weapon Shop" |
| `FIELD/MDS7_W2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Beginner's Hall" |
| `FIELD/MDS7_W2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Beginner's Hall"; música nº 42 |
| `FIELD/MDS7_W2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Beginner's Hall" |
| `FIELD/MDS7_W3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sector 7 Slums" |
| `FIELD/MDS7_W3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sector 7 Slums"; músicas nº 8, 42, 35, 34, 58 |
| `FIELD/MDS7_W3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sector 7 Slums" |

</details>

<details>
<summary><b>MKT</b> – Wall Market, lojas e interiores (27 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MKTINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inn" |
| `FIELD/MKTINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inn"; músicas nº 37, 58 |
| `FIELD/MKTINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inn" |
| `FIELD/MKTPB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bar" |
| `FIELD/MKTPB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bar"; música nº 37 |
| `FIELD/MKTPB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bar" |
| `FIELD/MKT_IA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/MKT_IA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; música nº 37 |
| `FIELD/MKT_IA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/MKT_M.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Store" |
| `FIELD/MKT_M.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Store"; música nº 37 |
| `FIELD/MKT_M.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Store" |
| `FIELD/MKT_MENS.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Men's Hall" |
| `FIELD/MKT_MENS.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Men's Hall"; música nº 37 |
| `FIELD/MKT_MENS.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Men's Hall" |
| `FIELD/MKT_S1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Boutique" |
| `FIELD/MKT_S1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Boutique"; música nº 37 |
| `FIELD/MKT_S1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Boutique" |
| `FIELD/MKT_S2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Diner" |
| `FIELD/MKT_S2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Diner"; música nº 37 |
| `FIELD/MKT_S2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Diner" |
| `FIELD/MKT_S3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Pharmacy" |
| `FIELD/MKT_S3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Pharmacy"; música nº 37 |
| `FIELD/MKT_S3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Pharmacy" |
| `FIELD/MKT_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/MKT_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store"; música nº 37 |
| `FIELD/MKT_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>MOVE_</b> – Grande Geleira, telas de passagem (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MOVE_D.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier" |
| `FIELD/MOVE_D.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_D.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/MOVE_F.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/MOVE_F.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_F.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/MOVE_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/MOVE_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/MOVE_R.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/MOVE_R.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_R.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/MOVE_S.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/MOVE_S.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_S.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |
| `FIELD/MOVE_U.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Glacier". Idêntico a `FIELD/HYOU11.BSX` e mais 5 |
| `FIELD/MOVE_U.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Glacier"; músicas nº 78, 8 |
| `FIELD/MOVE_U.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Glacier" |

</details>

<details>
<summary><b>MRKT</b> – Wall Market (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MRKT1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wall Market" |
| `FIELD/MRKT1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wall Market"; música nº 37 |
| `FIELD/MRKT1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wall Market" |
| `FIELD/MRKT2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wall Market" |
| `FIELD/MRKT2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wall Market"; música nº 37 |
| `FIELD/MRKT2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wall Market" |
| `FIELD/MRKT3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Honey Bee Inn" |
| `FIELD/MRKT3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Honey Bee Inn"; música nº 37 |
| `FIELD/MRKT3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Honey Bee Inn" |
| `FIELD/MRKT4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wall Market" |
| `FIELD/MRKT4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wall Market"; músicas nº 83, 37 |
| `FIELD/MRKT4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wall Market" |

</details>

<details>
<summary><b>MTCRL</b> – Monte Corel (30 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MTCRL_0.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_0.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_0.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corel Reactor" |
| `FIELD/MTCRL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corel Reactor"; músicas nº 7, 8, 55 |
| `FIELD/MTCRL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corel Reactor" |
| `FIELD/MTCRL_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 70, 65 |
| `FIELD/MTCRL_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 66 |
| `FIELD/MTCRL_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |
| `FIELD/MTCRL_8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Monte Corel¹ |
| `FIELD/MTCRL_8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Monte Corel¹; músicas nº 8, 65 |
| `FIELD/MTCRL_8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Monte Corel¹ |
| `FIELD/MTCRL_9.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Corel" |
| `FIELD/MTCRL_9.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Corel"; músicas nº 8, 65 |
| `FIELD/MTCRL_9.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Corel" |

</details>

<details>
<summary><b>MTNVL</b> – Monte Nibel (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/MTNVL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel" |
| `FIELD/MTNVL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel"; músicas nº 10, 5, 32, 8 |
| `FIELD/MTNVL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel" |
| `FIELD/MTNVL3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel" |
| `FIELD/MTNVL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel"; músicas nº 32, 8 |
| `FIELD/MTNVL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel" |
| `FIELD/MTNVL4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel" |
| `FIELD/MTNVL4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel"; músicas nº 32, 8 |
| `FIELD/MTNVL4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel" |
| `FIELD/MTNVL5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel" |
| `FIELD/MTNVL5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel"; músicas nº 32, 8 |
| `FIELD/MTNVL5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel" |
| `FIELD/MTNVL6.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Nibel Reactor" |
| `FIELD/MTNVL6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor"; músicas nº 32, 8 |
| `FIELD/MTNVL6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor" |
| `FIELD/MTNVL6B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor" |
| `FIELD/MTNVL6B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor"; músicas nº 32, 8 |
| `FIELD/MTNVL6B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor" |

</details>

<details>
<summary><b>NCO</b> – North Corel (21 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NCOIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel" |
| `FIELD/NCOIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel" |
| `FIELD/NCOIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel" |
| `FIELD/NCOIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel" |
| `FIELD/NCOIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel" |
| `FIELD/NCOIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel" |
| `FIELD/NCOINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel Inn" |
| `FIELD/NCOINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel Inn"; músicas nº 70, 58 |
| `FIELD/NCOINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel Inn" |
| `FIELD/NCOREL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOREL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel"; música nº 70 |
| `FIELD/NCOREL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel". Idêntico a `FIELD/NCOREL3.MIM` |
| `FIELD/NCOREL2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOREL2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel"; música nº 70 |
| `FIELD/NCOREL2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel" |
| `FIELD/NCOREL3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "North Corel" |
| `FIELD/NCOREL3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "North Corel"; músicas nº 70, 58 |
| `FIELD/NCOREL3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "North Corel". Idêntico a `FIELD/NCOREL.MIM` |

</details>

<details>
<summary><b>NIV</b> – Nibelheim (72 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NIVGATE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVGATE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹; música nº 10 |
| `FIELD/NIVGATE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVGATE4.MIM` |
| `FIELD/NIVGATE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVGATE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVGATE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVGATE3.MIM` |
| `FIELD/NIVGATE3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVGATE3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVGATE3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVGATE2.MIM` |
| `FIELD/NIVGATE4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVGATE4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVGATE4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVGATE.MIM` |
| `FIELD/NIVINN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim Inn" |
| `FIELD/NIVINN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim Inn"; músicas nº 58, 10 |
| `FIELD/NIVINN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim Inn" |
| `FIELD/NIVINN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim Inn" |
| `FIELD/NIVINN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim Inn" |
| `FIELD/NIVINN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim Inn" |
| `FIELD/NIVINN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVINN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVINN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIVL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim"; músicas nº 34, 10 |
| `FIELD/NIVL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim". Idêntico a `FIELD/NIVL_2.MIM` e mais 1 |
| `FIELD/NIVL_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVL.MIM` e mais 1 |
| `FIELD/NIVL_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim"; música nº 10 |
| `FIELD/NIVL_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim" |
| `FIELD/NIVL_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVL_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVL_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹. Idêntico a `FIELD/NIVL.MIM` e mais 1 |
| `FIELD/NIVL_B1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL_B1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim" |
| `FIELD/NIVL_B1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim". Idêntico a `FIELD/NIVL_B12.MIM` |
| `FIELD/NIVL_B12.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL_B12.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim" |
| `FIELD/NIVL_B12.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim". Idêntico a `FIELD/NIVL_B1.MIM` |
| `FIELD/NIVL_B2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL_B2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim" |
| `FIELD/NIVL_B2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim". Idêntico a `FIELD/NIVL_B22.MIM` |
| `FIELD/NIVL_B22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim" |
| `FIELD/NIVL_B22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim"; música nº 51 |
| `FIELD/NIVL_B22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim". Idêntico a `FIELD/NIVL_B2.MIM` |
| `FIELD/NIVL_E1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVL_E1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVL_E1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIVL_E2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIVL_E2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIVL_E2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIVL_E3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Nibelheim" |
| `FIELD/NIVL_E3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim" |
| `FIELD/NIVL_E3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim" |
| `FIELD/NIV_CL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIV_CL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIV_CL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIV_TI1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIV_TI1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIV_TI1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIV_TI2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIV_TI2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹; música nº 10 |
| `FIELD/NIV_TI2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIV_TI3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIV_TI3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹ |
| `FIELD/NIV_TI3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIV_TI4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Nibelheim¹ |
| `FIELD/NIV_TI4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibelheim¹; música nº 5 |
| `FIELD/NIV_TI4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibelheim¹ |
| `FIELD/NIV_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim Item Store" |
| `FIELD/NIV_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim Item Store" |
| `FIELD/NIV_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim Item Store" |

</details>

<details>
<summary><b>NMKIN</b> – Interior dos reatores nº 1 e nº 5 (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NMKIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.1 Reactor" |
| `FIELD/NMKIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.1 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/NMKIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.1 Reactor" |
| `FIELD/NMKIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/NMKIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/NMKIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/NMKIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/NMKIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/NMKIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/NMKIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/NMKIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/NMKIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/NMKIN_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/NMKIN_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/NMKIN_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |

</details>

<details>
<summary><b>NVDUN</b> – Monte Nibel, cavernas (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NVDUN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel" |
| `FIELD/NVDUN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel"; músicas nº 32, 8, 11 |
| `FIELD/NVDUN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel" |
| `FIELD/NVDUN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel Cave"; músicas nº 32, 8 |
| `FIELD/NVDUN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel Cave"; músicas nº 32, 8 |
| `FIELD/NVDUN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN31.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN31.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel Cave"; músicas nº 32, 8 |
| `FIELD/NVDUN31.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mt. Nibel Cave" |
| `FIELD/NVDUN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mt. Nibel Cave"; músicas nº 32, 8 |
| `FIELD/NVDUN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mt. Nibel Cave" |

</details>

<details>
<summary><b>NVMIN</b> – Nibelheim, casas (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NVMIN1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim House" |
| `FIELD/NVMIN1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim House" |
| `FIELD/NVMIN1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim House" |
| `FIELD/NVMIN1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibelheim House" |
| `FIELD/NVMIN1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibelheim House" |
| `FIELD/NVMIN1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibelheim House" |

</details>

<details>
<summary><b>NVMKIN</b> – Reator de Nibel, interior (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/NVMKIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor(Int.)"; música nº 7 |
| `FIELD/NVMKIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN21.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN21.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor(Int.)"; música nº 7 |
| `FIELD/NVMKIN21.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN22.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN23.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Nibel Reactor(Int.) |
| `FIELD/NVMKIN23.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Nibel Reactor(Int.) |
| `FIELD/NVMKIN23.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Nibel Reactor(Int.) |
| `FIELD/NVMKIN31.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN31.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor(Int.)"; música nº 41 |
| `FIELD/NVMKIN31.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN32.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Nibel Reactor(Int.)" |
| `FIELD/NVMKIN32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Nibel Reactor(Int.)"; música nº 15 |
| `FIELD/NVMKIN32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Nibel Reactor(Int.)" |

</details>

<details>
<summary><b>ONNA</b> – Honey Bee Inn (21 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ONNA_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Honey Bee Inn¹ |
| `FIELD/ONNA_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Honey Bee Inn¹; sem imagem de fundo |
| `FIELD/ONNA_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Honey Bee Inn¹ (sem fundo montável) |
| `FIELD/ONNA_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Honey Bee Inn" |
| `FIELD/ONNA_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Honey Bee Inn" |
| `FIELD/ONNA_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Honey Bee Inn" |
| `FIELD/ONNA_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Honey Bee Inn¹ |
| `FIELD/ONNA_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Honey Bee Inn¹; sem imagem de fundo |
| `FIELD/ONNA_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Honey Bee Inn¹ (sem fundo montável) |
| `FIELD/ONNA_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Honey Bee Inn" |
| `FIELD/ONNA_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Honey Bee Inn"; música nº 68 |
| `FIELD/ONNA_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Honey Bee Inn" |
| `FIELD/ONNA_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Honey Bee Inn" |
| `FIELD/ONNA_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Honey Bee Inn"; músicas nº 25, 12 |
| `FIELD/ONNA_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Honey Bee Inn" |
| `FIELD/ONNA_52.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Honey Bee Inn" |
| `FIELD/ONNA_52.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Honey Bee Inn"; músicas nº 68, 19 |
| `FIELD/ONNA_52.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Honey Bee Inn" |
| `FIELD/ONNA_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Honey Bee Inn¹ |
| `FIELD/ONNA_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Honey Bee Inn¹; sem imagem de fundo |
| `FIELD/ONNA_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Honey Bee Inn¹ (sem fundo montável) |

</details>

<details>
<summary><b>PILLAR</b> – Midgar, pilar do Setor 7¹ (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/PILLAR_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, pilar do Setor 7¹ |
| `FIELD/PILLAR_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, pilar do Setor 7¹; música nº 8 |
| `FIELD/PILLAR_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, pilar do Setor 7¹ |
| `FIELD/PILLAR_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, pilar do Setor 7¹ |
| `FIELD/PILLAR_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, pilar do Setor 7¹; música nº 8 |
| `FIELD/PILLAR_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, pilar do Setor 7¹ |
| `FIELD/PILLAR_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar, pilar do Setor 7¹ |
| `FIELD/PILLAR_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar, pilar do Setor 7¹; músicas nº 8, 46, 55, 11 |
| `FIELD/PILLAR_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar, pilar do Setor 7¹ |

</details>

<details>
<summary><b>PSDUN</b> – Mythril Mine (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/PSDUN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mythril Mine" |
| `FIELD/PSDUN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mythril Mine"; músicas nº 4, 8, 46 |
| `FIELD/PSDUN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mythril Mine" |
| `FIELD/PSDUN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mythril Mine" |
| `FIELD/PSDUN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mythril Mine"; músicas nº 4, 8 |
| `FIELD/PSDUN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mythril Mine" |
| `FIELD/PSDUN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mythril Mine" |
| `FIELD/PSDUN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mythril Mine"; músicas nº 4, 8 |
| `FIELD/PSDUN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mythril Mine" |
| `FIELD/PSDUN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mythril Mine" |
| `FIELD/PSDUN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mythril Mine"; músicas nº 4, 8 |
| `FIELD/PSDUN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mythril Mine" |

</details>

<details>
<summary><b>Q_</b> – Avião Gelnika¹ (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/Q_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hallway" |
| `FIELD/Q_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hallway"; músicas nº 32, 8 |
| `FIELD/Q_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hallway" |
| `FIELD/Q_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hallway" |
| `FIELD/Q_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hallway"; músicas nº 32, 8, 46, 11 |
| `FIELD/Q_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hallway" |
| `FIELD/Q_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Research Room" |
| `FIELD/Q_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Research Room"; músicas nº 32, 8 |
| `FIELD/Q_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Research Room" |
| `FIELD/Q_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cargo Room" |
| `FIELD/Q_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cargo Room"; músicas nº 32, 8 |
| `FIELD/Q_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cargo Room" |
| `FIELD/Q_5.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/Q_5.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/Q_5.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |

</details>

<details>
<summary><b>RCKT</b> – Rocket Town e foguete (42 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/RCKT.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rocket Town" |
| `FIELD/RCKT.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rocket Town"; músicas nº 64, 37 |
| `FIELD/RCKT.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rocket Town" |
| `FIELD/RCKT2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rocket Town" |
| `FIELD/RCKT2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rocket Town"; música nº 64 |
| `FIELD/RCKT2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rocket Town" |
| `FIELD/RCKT3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Rocket Town¹ |
| `FIELD/RCKT3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Rocket Town¹; músicas nº 11, 37 |
| `FIELD/RCKT3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Rocket Town¹. Idêntico a `FIELD/RCKT32.MIM` |
| `FIELD/RCKT32.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Rocket Town¹ |
| `FIELD/RCKT32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Rocket Town¹; músicas nº 11, 37, 91 |
| `FIELD/RCKT32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Rocket Town¹. Idêntico a `FIELD/RCKT3.MIM` |
| `FIELD/RCKTBAS1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rocket Launching Pad" |
| `FIELD/RCKTBAS1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rocket Launching Pad"; músicas nº 64, 37, 71 |
| `FIELD/RCKTBAS1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rocket Launching Pad" |
| `FIELD/RCKTBAS2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rocket Launching Pad" |
| `FIELD/RCKTBAS2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rocket Launching Pad"; músicas nº 64, 37, 71 |
| `FIELD/RCKTBAS2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rocket Launching Pad" |
| `FIELD/RCKTIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Duct". Idêntico a `FIELD/RCKTIN8.BSX` |
| `FIELD/RCKTIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Duct"; músicas nº 22, 73 |
| `FIELD/RCKTIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Duct" |
| `FIELD/RCKTIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ship Hallway" |
| `FIELD/RCKTIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ship Hallway"; músicas nº 22, 73, 74, 71 |
| `FIELD/RCKTIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ship Hallway" |
| `FIELD/RCKTIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ship Hallway" |
| `FIELD/RCKTIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ship Hallway"; músicas nº 22, 73 |
| `FIELD/RCKTIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ship Hallway" |
| `FIELD/RCKTIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Room" |
| `FIELD/RCKTIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Room"; músicas nº 22, 73 |
| `FIELD/RCKTIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Room" |
| `FIELD/RCKTIN5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cockpit" |
| `FIELD/RCKTIN5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cockpit"; músicas nº 22, 73, 74, 71, 90 |
| `FIELD/RCKTIN5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cockpit" |
| `FIELD/RCKTIN6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Engine Room" |
| `FIELD/RCKTIN6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Engine Room"; músicas nº 22, 73, 74 |
| `FIELD/RCKTIN6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Engine Room" |
| `FIELD/RCKTIN7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Escape Pod" |
| `FIELD/RCKTIN7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Escape Pod" |
| `FIELD/RCKTIN7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Escape Pod" |
| `FIELD/RCKTIN8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Duct". Idêntico a `FIELD/RCKTIN1.BSX` |
| `FIELD/RCKTIN8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Duct"; músicas nº 22, 73 |
| `FIELD/RCKTIN8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Duct" |

</details>

<details>
<summary><b>RKT</b> – Rocket Town, casas e lojas (21 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/RKTINN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Rocket Town" |
| `FIELD/RKTINN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Rocket Town"; músicas nº 64, 37, 58 |
| `FIELD/RKTINN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Rocket Town" |
| `FIELD/RKTINN2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shanghai Inn" |
| `FIELD/RKTINN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shanghai Inn"; músicas nº 64, 37 |
| `FIELD/RKTINN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shanghai Inn" |
| `FIELD/RKTMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House" |
| `FIELD/RKTMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House"; músicas nº 64, 37 |
| `FIELD/RKTMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House" |
| `FIELD/RKTMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House" |
| `FIELD/RKTMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House"; músicas nº 64, 37 |
| `FIELD/RKTMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House" |
| `FIELD/RKTSID.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "House" |
| `FIELD/RKTSID.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "House"; músicas nº 64, 37, 74 |
| `FIELD/RKTSID.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "House" |
| `FIELD/RKT_I.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/RKT_I.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; músicas nº 64, 37 |
| `FIELD/RKT_I.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/RKT_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapons Store" |
| `FIELD/RKT_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapons Store"; músicas nº 64, 37 |
| `FIELD/RKT_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapons Store" |

</details>

<details>
<summary><b>SANDUN</b> – Corral Valley, caverna (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SANDUN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corral Valley Cave" |
| `FIELD/SANDUN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corral Valley Cave"; músicas nº 4, 8 |
| `FIELD/SANDUN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corral Valley Cave" |
| `FIELD/SANDUN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corral Valley Cave" |
| `FIELD/SANDUN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corral Valley Cave"; músicas nº 4, 8 |
| `FIELD/SANDUN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corral Valley Cave" |

</details>

<details>
<summary><b>SANGO</b> – Corral Valley (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SANGO1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Corral Valley" |
| `FIELD/SANGO1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corral Valley"; músicas nº 8, 4 |
| `FIELD/SANGO1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corral Valley" |
| `FIELD/SANGO2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Corral Valley" |
| `FIELD/SANGO2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Corral Valley"; músicas nº 4, 8 |
| `FIELD/SANGO2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Corral Valley" |
| `FIELD/SANGO3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Forgotten City" |
| `FIELD/SANGO3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 75, 8 |
| `FIELD/SANGO3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |

</details>

<details>
<summary><b>SEMKIN</b> – Reator submarino (24 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SEMKIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; música nº 8 |
| `FIELD/SEMKIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 55, 7, 8 |
| `FIELD/SEMKIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 55, 7, 8 |
| `FIELD/SEMKIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 55, 7, 8 |
| `FIELD/SEMKIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 55, 11 |
| `FIELD/SEMKIN_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; música nº 71 |
| `FIELD/SEMKIN_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_7.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; música nº 71 |
| `FIELD/SEMKIN_7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_8.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SEMKIN_8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 55, 7, 8 |
| `FIELD/SEMKIN_8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |

</details>

<details>
<summary><b>SHIP</b> – Navio cargueiro (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SHIP_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cargo Ship" |
| `FIELD/SHIP_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cargo Ship"; músicas nº 25, 8, 21 |
| `FIELD/SHIP_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cargo Ship" |
| `FIELD/SHIP_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cargo Ship" |
| `FIELD/SHIP_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cargo Ship"; músicas nº 25, 8, 21 |
| `FIELD/SHIP_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cargo Ship" |

</details>

<details>
<summary><b>SHPIN</b> – Navio cargueiro, interior (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SHPIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cargo Ship" |
| `FIELD/SHPIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cargo Ship"; músicas nº 25, 8, 21 |
| `FIELD/SHPIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cargo Ship" |
| `FIELD/SHPIN_22.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário Navio cargueiro¹. Idêntico a `FIELD/SINBIL_2.BSX` |
| `FIELD/SHPIN_22.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Navio cargueiro¹ |
| `FIELD/SHPIN_22.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Navio cargueiro¹ |
| `FIELD/SHPIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cargo Ship" |
| `FIELD/SHPIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cargo Ship"; músicas nº 25, 8, 53 |
| `FIELD/SHPIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cargo Ship" |

</details>

<details>
<summary><b>SINBIL</b> – Prédio da Shinra, exterior (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SINBIL_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Shinra Bldg." |
| `FIELD/SINBIL_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg."; músicas nº 30, 8 |
| `FIELD/SINBIL_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg." |
| `FIELD/SINBIL_2.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Shinra Bldg.". Idêntico a `FIELD/SHPIN_22.BSX` |
| `FIELD/SINBIL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Shinra Bldg."; músicas nº 30, 8 |
| `FIELD/SINBIL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Shinra Bldg." |

</details>

<details>
<summary><b>SININ</b> – Mansão Shinra (51 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SININ1_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, 1f." |
| `FIELD/SININ1_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, 1f."; músicas nº 8, 51 |
| `FIELD/SININ1_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, 1f." |
| `FIELD/SININ1_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, 1f." |
| `FIELD/SININ1_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, 1f."; músicas nº 8, 51 |
| `FIELD/SININ1_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, 1f." |
| `FIELD/SININ2_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, 2f." |
| `FIELD/SININ2_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, 2f."; músicas nº 51, 8, 11 |
| `FIELD/SININ2_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, 2f." |
| `FIELD/SININ2_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, 2f." |
| `FIELD/SININ2_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, 2f."; músicas nº 8, 51 |
| `FIELD/SININ2_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, 2f." |
| `FIELD/SININ3.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Mansion, Hidden Steps" |
| `FIELD/SININ3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Hidden Steps"; músicas nº 8, 51 |
| `FIELD/SININ3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Hidden Steps" |
| `FIELD/SININB1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 67 |
| `FIELD/SININB1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 67 |
| `FIELD/SININB2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB31.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB31.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 51 |
| `FIELD/SININB31.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement". Idêntico a `FIELD/SININB33.MIM` |
| `FIELD/SININB32.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Mansion, Basement" |
| `FIELD/SININB32.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 67 |
| `FIELD/SININB32.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB33.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB33.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB33.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mansão Shinra, porão¹. Idêntico a `FIELD/SININB31.MIM` |
| `FIELD/SININB34.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB34.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB34.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB35.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB35.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB35.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB36.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB36.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB36.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Mansão Shinra, porão¹ |
| `FIELD/SININB41.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB41.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 51, 92 |
| `FIELD/SININB41.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB42.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB42.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 67, 41 |
| `FIELD/SININB42.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB51.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mansion, Basement" |
| `FIELD/SININB51.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 51 |
| `FIELD/SININB51.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |
| `FIELD/SININB52.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Mansion, Basement". Idêntico a `FIELD/WHITEIN.BSX` |
| `FIELD/SININB52.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mansion, Basement"; músicas nº 8, 67 |
| `FIELD/SININB52.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mansion, Basement" |

</details>

<details>
<summary><b>SLFRST</b> – Sleeping Forest (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SLFRST_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sleeping Forest" |
| `FIELD/SLFRST_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sleeping Forest"; músicas nº 4, 38 |
| `FIELD/SLFRST_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sleeping Forest" |
| `FIELD/SLFRST_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Sleeping Forest" |
| `FIELD/SLFRST_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Sleeping Forest"; música nº 4 |
| `FIELD/SLFRST_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Sleeping Forest" |

</details>

<details>
<summary><b>SMKIN</b> – Reator nº 5 (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SMKIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Reator nº 5¹ |
| `FIELD/SMKIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Reator nº 5¹; músicas nº 8, 7 |
| `FIELD/SMKIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Reator nº 5¹ |
| `FIELD/SMKIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/SMKIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 7, 8 |
| `FIELD/SMKIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/SMKIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/SMKIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 7, 8 |
| `FIELD/SMKIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/SMKIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/SMKIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 3, 7, 8 |
| `FIELD/SMKIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/SMKIN_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/SMKIN_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 7, 8, 3 |
| `FIELD/SMKIN_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |

</details>

<details>
<summary><b>SN</b> – Icicle Inn (24 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SNINN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn" |
| `FIELD/SNINN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn"; músicas nº 78, 58 |
| `FIELD/SNINN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn" |
| `FIELD/SNINN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn" |
| `FIELD/SNINN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn"; música nº 78 |
| `FIELD/SNINN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn" |
| `FIELD/SNINN_B1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn Bar" |
| `FIELD/SNINN_B1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn Bar"; música nº 20 |
| `FIELD/SNINN_B1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn Bar" |
| `FIELD/SNMAYOR.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Gast's House" |
| `FIELD/SNMAYOR.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Gast's House"; músicas nº 78, 66 |
| `FIELD/SNMAYOR.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Gast's House" |
| `FIELD/SNMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn" |
| `FIELD/SNMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn"; música nº 78 |
| `FIELD/SNMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn" |
| `FIELD/SNMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn" |
| `FIELD/SNMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn"; música nº 78 |
| `FIELD/SNMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn" |
| `FIELD/SNOW.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Icicle Inn" |
| `FIELD/SNOW.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Icicle Inn"; música nº 78 |
| `FIELD/SNOW.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Icicle Inn" |
| `FIELD/SNW_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/SNW_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store"; música nº 78 |
| `FIELD/SNW_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>SOUTHMK</b> – Reator nº 5 (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SOUTHMK1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/SOUTHMK1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor"; músicas nº 7, 8 |
| `FIELD/SOUTHMK1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/SOUTHMK2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Reator nº 5¹ |
| `FIELD/SOUTHMK2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Reator nº 5¹; músicas nº 7, 11, 30, 55 |
| `FIELD/SOUTHMK2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Reator nº 5¹ |

</details>

<details>
<summary><b>SPIPE</b> – Reator submarino, túneis (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SPIPE_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SPIPE_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 4, 8 |
| `FIELD/SPIPE_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/SPIPE_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Underwater Reactor" |
| `FIELD/SPIPE_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; músicas nº 4, 8 |
| `FIELD/SPIPE_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |

</details>

<details>
<summary><b>SUBIN</b> – Submarino (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/SUBIN_1A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Submarine Bridge" |
| `FIELD/SUBIN_1A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Submarine Bridge"; músicas nº 6, 86, 55 |
| `FIELD/SUBIN_1A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Submarine Bridge" |
| `FIELD/SUBIN_1B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Submarine Bridge" |
| `FIELD/SUBIN_1B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Submarine Bridge"; músicas nº 86, 6, 71, 8, 17 |
| `FIELD/SUBIN_1B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Submarine Bridge" |
| `FIELD/SUBIN_2A.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Submarine" |
| `FIELD/SUBIN_2A.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Submarine"; músicas nº 55, 8 |
| `FIELD/SUBIN_2A.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Submarine" |
| `FIELD/SUBIN_2B.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Submarine" |
| `FIELD/SUBIN_2B.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Submarine"; músicas nº 86, 71, 8 |
| `FIELD/SUBIN_2B.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Submarine" |
| `FIELD/SUBIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Submarine" |
| `FIELD/SUBIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Submarine"; músicas nº 59, 71 |
| `FIELD/SUBIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Submarine" |
| `FIELD/SUBIN_4.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/SUBIN_4.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/SUBIN_4.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |

</details>

<details>
<summary><b>TIN_</b> – Interior do trem (12 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/TIN_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Train" |
| `FIELD/TIN_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Train"; músicas nº 34, 42, 55 |
| `FIELD/TIN_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Train" |
| `FIELD/TIN_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Train" |
| `FIELD/TIN_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Train" |
| `FIELD/TIN_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Train" |
| `FIELD/TIN_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Train" |
| `FIELD/TIN_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Train" |
| `FIELD/TIN_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Train" |
| `FIELD/TIN_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Train" |
| `FIELD/TIN_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Train" |
| `FIELD/TIN_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Train" |

</details>

<details>
<summary><b>TRACKIN</b> – Interior de um caminhão¹ (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/TRACKIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário do interior de um caminhão¹ |
| `FIELD/TRACKIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário do interior de um caminhão¹; música nº 51 |
| `FIELD/TRACKIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário do interior de um caminhão¹ |
| `FIELD/TRACKIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário do interior de um caminhão¹ |
| `FIELD/TRACKIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário do interior de um caminhão¹ |
| `FIELD/TRACKIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário do interior de um caminhão¹ |

</details>

<details>
<summary><b>TRNAD</b> – Whirlwind Maze (21 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/TRNAD_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 66, 80 |
| `FIELD/TRNAD_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 72, 8 |
| `FIELD/TRNAD_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 72, 8 |
| `FIELD/TRNAD_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 66, 8, 53 |
| `FIELD/TRNAD_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/TRNAD_51.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inside Northern Cave" |
| `FIELD/TRNAD_51.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inside Northern Cave"; músicas nº 80, 92 |
| `FIELD/TRNAD_51.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inside Northern Cave" |
| `FIELD/TRNAD_52.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Whirlwind Maze¹ |
| `FIELD/TRNAD_52.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Whirlwind Maze¹ |
| `FIELD/TRNAD_52.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Whirlwind Maze¹ |
| `FIELD/TRNAD_53.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Great Cave" |
| `FIELD/TRNAD_53.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Great Cave"; música nº 13 |
| `FIELD/TRNAD_53.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Great Cave" |

</details>

<details>
<summary><b>TUNNEL</b> – Túnel dos trens (Winding Tunnel) (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/TUNNEL_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; músicas nº 29, 8 |
| `FIELD/TUNNEL_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; música nº 29 |
| `FIELD/TUNNEL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; músicas nº 29, 8 |
| `FIELD/TUNNEL_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; músicas nº 3, 8 |
| `FIELD/TUNNEL_4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; músicas nº 3, 8 |
| `FIELD/TUNNEL_5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Winding Tunnel" |
| `FIELD/TUNNEL_6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Winding Tunnel"; músicas nº 3, 8, 46, 11 |
| `FIELD/TUNNEL_6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Winding Tunnel" |

</details>

<details>
<summary><b>UJUN</b> – Junon inferior (18 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/UJUNON1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Under Junon" |
| `FIELD/UJUNON1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Under Junon"; músicas nº 17, 20, 72 |
| `FIELD/UJUNON1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Under Junon" |
| `FIELD/UJUNON2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Dolphin Offing" |
| `FIELD/UJUNON2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Dolphin Offing"; músicas nº 17, 20, 72, 11 |
| `FIELD/UJUNON2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Dolphin Offing" |
| `FIELD/UJUNON3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Junon inferior¹ |
| `FIELD/UJUNON3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Junon inferior¹ |
| `FIELD/UJUNON3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Junon inferior¹ |
| `FIELD/UJUNON4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Dolphin Offing" |
| `FIELD/UJUNON4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Dolphin Offing"; música nº 20 |
| `FIELD/UJUNON4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Dolphin Offing". Idêntico a `FIELD/UJUNON5.MIM` |
| `FIELD/UJUNON5.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Junon inferior¹ |
| `FIELD/UJUNON5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Junon inferior¹; música nº 59 |
| `FIELD/UJUNON5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Junon inferior¹. Idêntico a `FIELD/UJUNON4.MIM` |
| `FIELD/UJUN_W.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon Store" |
| `FIELD/UJUN_W.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon Store" |
| `FIELD/UJUN_W.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon Store" |

</details>

<details>
<summary><b>UT</b> – Wutai, casas, lojas e montanha (27 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/UTAPB.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bar [Turtle Paradise]" |
| `FIELD/UTAPB.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bar [Turtle Paradise]"; músicas nº 77, 46 |
| `FIELD/UTAPB.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bar [Turtle Paradise]" |
| `FIELD/UTA_IM.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Item Store" |
| `FIELD/UTA_IM.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Item Store"; música nº 77 |
| `FIELD/UTA_IM.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Item Store" |
| `FIELD/UTA_WA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Wutai¹ |
| `FIELD/UTA_WA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Wutai¹ |
| `FIELD/UTA_WA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Wutai¹ |
| `FIELD/UTMIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Cat's House" |
| `FIELD/UTMIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Cat's House"; música nº 77 |
| `FIELD/UTMIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Cat's House" |
| `FIELD/UTMIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Old Man's House" |
| `FIELD/UTMIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Old Man's House"; música nº 77 |
| `FIELD/UTMIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Old Man's House" |
| `FIELD/UTTMPIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Main Mtn."; músicas nº 77, 58 |
| `FIELD/UTTMPIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Main Mtn."; música nº 77 |
| `FIELD/UTTMPIN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Main Mtn."; músicas nº 77, 24, 8 |
| `FIELD/UTTMPIN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Main Mtn." |
| `FIELD/UTTMPIN4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Hidden Room" |
| `FIELD/UTTMPIN4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Hidden Room"; músicas nº 77, 24, 30 |
| `FIELD/UTTMPIN4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Hidden Room" |

</details>

<details>
<summary><b>UUTAI</b> – Wutai (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/UUTAI1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai" |
| `FIELD/UUTAI1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai"; música nº 77 |
| `FIELD/UUTAI1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai" |
| `FIELD/UUTAI2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Pagoda" |
| `FIELD/UUTAI2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Pagoda"; músicas nº 77, 46 |
| `FIELD/UUTAI2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Pagoda" |

</details>

<details>
<summary><b>WCRIMB</b> – Midgar, subida pela placa (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/WCRIMB_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Plate Section" |
| `FIELD/WCRIMB_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Plate Section"; música nº 83 |
| `FIELD/WCRIMB_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Plate Section" |
| `FIELD/WCRIMB_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Plate Section" |
| `FIELD/WCRIMB_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Plate Section"; música nº 83 |
| `FIELD/WCRIMB_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Plate Section" |

</details>

<details>
<summary><b>WHITE</b> – Telas brancas (transições e eventos) (15 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/WHITE1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITE1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITE1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITE2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITE2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela branca (transição ou evento)¹; música nº 38 |
| `FIELD/WHITE2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITEBG1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITEBG1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela branca (transição ou evento)¹; sem imagem de fundo |
| `FIELD/WHITEBG1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela branca (transição ou evento)¹ (sem fundo montável). Idêntico a `FIELD/WHITEBG2.MIM` e mais 1 |
| `FIELD/WHITEBG2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITEBG2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela branca (transição ou evento)¹; sem imagem de fundo |
| `FIELD/WHITEBG2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela branca (transição ou evento)¹ (sem fundo montável). Idêntico a `FIELD/WHITEBG1.MIM` e mais 1 |
| `FIELD/WHITEBG3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITEBG3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de tela branca (transição ou evento)¹ |
| `FIELD/WHITEBG3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de tela branca (transição ou evento)¹. Idêntico a `FIELD/WHITEBG1.MIM` e mais 1 |

</details>

<details>
<summary><b>WM</b> – Sem conteúdo útil; reservados para o mapa-múndi (192 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/WM0.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM0.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM0.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM1.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM1.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM1.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM10.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM10.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM10.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM11.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM11.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM11.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM12.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM12.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM12.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM13.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM13.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM13.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM14.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM14.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM14.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM15.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM15.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM15.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM16.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM16.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM16.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM17.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM17.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM17.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM18.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM18.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM18.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM19.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM19.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM19.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM2.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM2.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM2.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM20.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM20.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM20.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM21.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM21.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM21.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM22.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM22.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM22.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM23.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM23.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM23.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM24.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM24.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM24.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM25.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM25.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM25.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM26.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM26.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM26.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM27.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM27.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM27.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM28.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM28.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM28.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM29.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM29.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM29.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM3.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM3.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM3.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM30.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM30.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM30.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM31.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM31.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM31.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM32.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM32.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM32.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM33.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM33.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM33.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM34.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM34.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM34.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM35.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM35.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM35.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM36.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM36.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM36.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM37.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM37.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM37.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM38.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM38.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM38.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM39.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM39.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM39.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM4.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM4.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM4.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM40.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM40.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM40.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM41.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM41.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM41.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM42.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM42.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM42.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM43.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM43.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM43.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM44.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM44.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM44.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM45.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM45.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM45.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM46.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM46.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM46.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM47.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM47.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM47.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM48.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM48.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM48.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM49.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM49.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM49.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM5.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM5.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM5.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM50.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM50.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM50.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM51.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM51.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM51.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM52.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM52.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM52.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM53.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM53.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM53.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM54.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM54.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM54.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM55.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM55.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM55.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM56.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM56.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM56.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM57.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM57.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM57.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM58.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM58.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM58.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM59.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM59.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM59.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM6.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM6.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM6.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM60.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM60.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM60.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM61.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM61.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM61.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM62.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM62.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM62.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM63.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM63.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM63.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM7.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM7.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM7.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM8.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM8.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM8.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM9.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM9.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |
| `FIELD/WM9.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; reservado à ligação com o mapa-múndi |

</details>

<details>
<summary><b>WOA</b> – Whirlwind Maze (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/WOA_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/WOA_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 72, 8 |
| `FIELD/WOA_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/WOA_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/WOA_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 72, 8 |
| `FIELD/WOA_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |
| `FIELD/WOA_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Whirlwind Maze" |
| `FIELD/WOA_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Whirlwind Maze"; músicas nº 72, 8 |
| `FIELD/WOA_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Whirlwind Maze" |

</details>

<details>
<summary><b>YOUGAN</b> – Planícies e região selvagem (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/YOUGAN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wilderness". Idêntico a `FIELD/YOUGAN3.BSX` |
| `FIELD/YOUGAN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wilderness"; músicas nº 79, 71 |
| `FIELD/YOUGAN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wilderness" |
| `FIELD/YOUGAN2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Plains" |
| `FIELD/YOUGAN2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Plains"; música nº 54 |
| `FIELD/YOUGAN2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Plains". Idêntico a `FIELD/YOUGAN3.MIM` |
| `FIELD/YOUGAN3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Plains". Idêntico a `FIELD/YOUGAN.BSX` |
| `FIELD/YOUGAN3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Plains"; músicas nº 79, 71 |
| `FIELD/YOUGAN3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Plains". Idêntico a `FIELD/YOUGAN2.MIM` |

</details>

<details>
<summary><b>YUFY</b> – Eventos de Yuffie¹ (6 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/YUFY1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Eventos de Yuffie¹ |
| `FIELD/YUFY1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Eventos de Yuffie¹; música nº 77 |
| `FIELD/YUFY1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Eventos de Yuffie¹ |
| `FIELD/YUFY2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Eventos de Yuffie¹ |
| `FIELD/YUFY2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Eventos de Yuffie¹; músicas nº 77, 34, 79 |
| `FIELD/YUFY2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Eventos de Yuffie¹ |

</details>

<details>
<summary><b>ZCOAL</b> – Trem de carvão (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ZCOAL_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Coal Train" |
| `FIELD/ZCOAL_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Coal Train"; músicas nº 55, 8 |
| `FIELD/ZCOAL_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Coal Train" |
| `FIELD/ZCOAL_2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Coal Train" |
| `FIELD/ZCOAL_2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Coal Train"; música nº 55 |
| `FIELD/ZCOAL_2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Coal Train" |
| `FIELD/ZCOAL_3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Coal Train" |
| `FIELD/ZCOAL_3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Coal Train"; músicas nº 55, 71 |
| `FIELD/ZCOAL_3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Coal Train" |

</details>

<details>
<summary><b>ZMIND</b> – Local não identificado (9 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ZMIND1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/ZMIND1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); música nº 76 |
| `FIELD/ZMIND1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) |
| `FIELD/ZMIND2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/ZMIND2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); música nº 76 |
| `FIELD/ZMIND2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) |
| `FIELD/ZMIND3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/ZMIND3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); música nº 76 |
| `FIELD/ZMIND3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) |

</details>

<details>
<summary><b>ZZ</b> – Casas isoladas e cavernas de matéria (24 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/ZZ1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Old man's house" |
| `FIELD/ZZ1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Old man's house"; música nº 57 |
| `FIELD/ZZ1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Old man's house" |
| `FIELD/ZZ2.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Weapon seller" |
| `FIELD/ZZ2.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Weapon seller"; músicas nº 20, 58 |
| `FIELD/ZZ2.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Weapon seller" |
| `FIELD/ZZ3.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mystery House" |
| `FIELD/ZZ3.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mystery House"; música nº 52 |
| `FIELD/ZZ3.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mystery House" |
| `FIELD/ZZ4.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/ZZ4.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); música nº 67 |
| `FIELD/ZZ4.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) |
| `FIELD/ZZ5.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Materia Cave". Idêntico a `FIELD/ZZ7.BSX` e mais 1 |
| `FIELD/ZZ5.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Cave"; música nº 22 |
| `FIELD/ZZ5.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Cave" |
| `FIELD/ZZ6.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Materia Cave" |
| `FIELD/ZZ6.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Cave"; música nº 22 |
| `FIELD/ZZ6.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Cave" |
| `FIELD/ZZ7.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Materia Cave". Idêntico a `FIELD/ZZ5.BSX` e mais 1 |
| `FIELD/ZZ7.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Cave"; música nº 22 |
| `FIELD/ZZ7.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Cave" |
| `FIELD/ZZ8.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Materia Cave". Idêntico a `FIELD/ZZ5.BSX` e mais 1 |
| `FIELD/ZZ8.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Materia Cave"; música nº 22 |
| `FIELD/ZZ8.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Materia Cave" |

</details>

<details>
<summary><b>Demais arquivos</b> – Nomes avulsos (124 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `FIELD/5TOWER.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Wutai, Godo's Pagoda" |
| `FIELD/5TOWER.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Wutai, Godo's Pagoda"; músicas nº 11, 77, 8, 54, 79 |
| `FIELD/5TOWER.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Wutai, Godo's Pagoda" |
| `FIELD/7MIN1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Johnny's Home" |
| `FIELD/7MIN1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Johnny's Home" |
| `FIELD/7MIN1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Johnny's Home" |
| `FIELD/BALLET.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Barret usado nos cenários |
| `FIELD/BIGWHEEL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Round Square" |
| `FIELD/BIGWHEEL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Round Square"; músicas nº 55, 42, 50, 56 |
| `FIELD/BIGWHEEL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Round Square" |
| `FIELD/CARGOIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Last Train from Midgar" |
| `FIELD/CARGOIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Last Train from Midgar"; músicas nº 34, 19 |
| `FIELD/CARGOIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Last Train from Midgar" |
| `FIELD/CHURCH.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Church" |
| `FIELD/CHURCH.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Church"; músicas nº 32, 38 |
| `FIELD/CHURCH.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Church" |
| `FIELD/CID.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Cid usado nos cenários |
| `FIELD/CLOUD.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Cloud usado nos cenários |
| `FIELD/DSCHANGE.X` | Programa | Código MIPS | Troca de disco¹ |
| `FIELD/DUMMY.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de teste, vazio¹ |
| `FIELD/DUMMY.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de teste, vazio¹ |
| `FIELD/DUMMY.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de teste, vazio¹. Idêntico a `FIELD/BLACKBG1.MIM` e mais 19 |
| `FIELD/DYNE.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Dyne" |
| `FIELD/DYNE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Dyne"; músicas nº 11, 66 |
| `FIELD/DYNE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Dyne" |
| `FIELD/EARITH.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Aerith usado nos cenários |
| `FIELD/ELEOUT.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Outside Elevator" |
| `FIELD/ELEOUT.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Outside Elevator"; músicas nº 3, 31, 8 |
| `FIELD/ELEOUT.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Outside Elevator" |
| `FIELD/ELEVTR1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.5 Reactor" |
| `FIELD/ELEVTR1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.5 Reactor" |
| `FIELD/ELEVTR1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.5 Reactor" |
| `FIELD/ENDING.X` | Programa | Código MIPS | Módulo que carrega a tela da Sony; o nome indica uso no encerramento |
| `FIELD/FALLP.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/FALLP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); sem imagem de fundo |
| `FIELD/FALLP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) (sem fundo montável) |
| `FIELD/FARM.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Chocobo farm" |
| `FIELD/FARM.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Chocobo farm"; músicas nº 33, 23 |
| `FIELD/FARM.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Chocobo farm" |
| `FIELD/FIELD.BIN` | Programa | Código MIPS, GZIP | Módulo principal dos cenários (exploração) |
| `FIELD/FIELD.TDB` | Imagem | Banco de texturas, LZS | Texturas comuns dos modelos de campo, como olhos e bocas |
| `FIELD/GNINN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inn" |
| `FIELD/GNINN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inn"; músicas nº 10, 25, 58 |
| `FIELD/GNINN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inn" |
| `FIELD/GOMIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Inn" |
| `FIELD/GOMIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Inn"; música nº 10 |
| `FIELD/GOMIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Inn" |
| `FIELD/GOSON.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Mayor's Home" |
| `FIELD/GOSON.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Mayor's Home"; música nº 10 |
| `FIELD/GOSON.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Mayor's Home" |
| `FIELD/HEKIGA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Bone Village" |
| `FIELD/HEKIGA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Bone Village" |
| `FIELD/HEKIGA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Bone Village" |
| `FIELD/JUMIN.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Under Junon" |
| `FIELD/JUMIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Under Junon"; músicas nº 17, 20, 72, 58, 19 |
| `FIELD/JUMIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Under Junon" |
| `FIELD/KETCY.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Cait Sith usado nos cenários |
| `FIELD/MD0.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "sector 0" |
| `FIELD/MD0.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "sector 0"; músicas nº 30, 8 |
| `FIELD/MD0.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "sector 0" |
| `FIELD/MD_E1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "sector  0" |
| `FIELD/MD_E1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "sector  0"; música nº 72 |
| `FIELD/MD_E1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "sector  0" |
| `FIELD/MIDGAL.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário Midgar¹ |
| `FIELD/MIDGAL.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário Midgar¹ |
| `FIELD/MIDGAL.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário Midgar¹ |
| `FIELD/MOGU_1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário do jogo do Mog (Gold Saucer)¹ |
| `FIELD/MOGU_1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário do jogo do Mog (Gold Saucer)¹; músicas nº 68, 59, 95, 58, 20 |
| `FIELD/MOGU_1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário do jogo do Mog (Gold Saucer)¹ |
| `FIELD/M_ENDO.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/M_ENDO.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/M_ENDO.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/NRTHMK.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "No.1 Reactor" |
| `FIELD/NRTHMK.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "No.1 Reactor"; música nº 3 |
| `FIELD/NRTHMK.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "No.1 Reactor" |
| `FIELD/PASS.BSX` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/PASS.DAT` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/PASS.MIM` | Outro | Arquivo fictício (2.048 bytes) | Sem conteúdo útil; cenário não usado neste formato |
| `FIELD/PRISILA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Priscilla's House" |
| `FIELD/PRISILA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Priscilla's House" |
| `FIELD/PRISILA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Priscilla's House" |
| `FIELD/RED.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Red XIII usado nos cenários |
| `FIELD/ROADEND.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Outside Plates" |
| `FIELD/ROADEND.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Outside Plates"; música nº 34 |
| `FIELD/ROADEND.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Outside Plates" |
| `FIELD/ROOTMAP.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Last Train from Midgar" |
| `FIELD/ROOTMAP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Last Train from Midgar" |
| `FIELD/ROOTMAP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Last Train from Midgar" |
| `FIELD/ROPEST.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Ropeway Station" |
| `FIELD/ROPEST.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Ropeway Station"; música nº 43 |
| `FIELD/ROPEST.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Ropeway Station" |
| `FIELD/SEA.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de mar¹ |
| `FIELD/SEA.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de mar¹; música nº 66 |
| `FIELD/SEA.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de mar¹ |
| `FIELD/SETO1.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Cet Wall" |
| `FIELD/SETO1.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Cet Wall"; música nº 28 |
| `FIELD/SETO1.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Cet Wall" |
| `FIELD/SICHI.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário "Marshes" |
| `FIELD/SICHI.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Marshes"; música nº 25 |
| `FIELD/SICHI.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Marshes" |
| `FIELD/SKY.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de céu¹ |
| `FIELD/SKY.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de céu¹ |
| `FIELD/SKY.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de céu¹ |
| `FIELD/SPGATE.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Underwater Reactor" |
| `FIELD/SPGATE.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Underwater Reactor"; música nº 8 |
| `FIELD/SPGATE.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Underwater Reactor" |
| `FIELD/STARTMAP.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário inicial de teste¹ |
| `FIELD/STARTMAP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário inicial de teste¹ |
| `FIELD/STARTMAP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário inicial de teste¹ |
| `FIELD/TIFA.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Tifa usado nos cenários |
| `FIELD/TRAP.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado). Idêntico a `FIELD/TRAP.DAT` |
| `FIELD/TRAP.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); sem imagem de fundo. Idêntico a `FIELD/TRAP.BSX` |
| `FIELD/TRAP.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) (sem fundo montável) |
| `FIELD/VINCENT.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Vincent usado nos cenários |
| `FIELD/WHITEIN.BSX` | Modelo 3D | BSX, LZS | Pacote de modelos quase vazio do cenário "Forgotten City". Idêntico a `FIELD/SININB52.BSX` |
| `FIELD/WHITEIN.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário "Forgotten City"; músicas nº 10, 38 |
| `FIELD/WHITEIN.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário "Forgotten City" |
| `FIELD/XMVTES.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário (local não identificado) |
| `FIELD/XMVTES.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário (local não identificado); sem imagem de fundo |
| `FIELD/XMVTES.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário (local não identificado) (sem fundo montável) |
| `FIELD/YUFI.BCX` | Modelo 3D | Modelo e animações, LZS | Modelo de Yuffie usado nos cenários |
| `FIELD/ZTRUCK.BSX` | Modelo 3D | BSX (modelos e animações), LZS | Personagens e objetos do cenário de um caminhão¹ |
| `FIELD/ZTRUCK.DAT` | Script e dados | DAT (script, textos, colisão, câmera), LZS | Eventos e textos do cenário de um caminhão¹; música nº 33 |
| `FIELD/ZTRUCK.MIM` | Imagem | MIM (paletas e blocos), LZS | Imagens de fundo do cenário de um caminhão¹ |

</details>

</details>

<details id="init">
<summary><b>INIT</b> – Dados centrais e fonte (3 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `INIT/KERNEL.BIN` | Dados | 27 seções GZIP | Dados centrais: comandos, ataques, itens, armas, armaduras, acessórios, matérias e seus textos |
| `INIT/WINDOW.BIN` | Imagem | 3 blocos GZIP (TIM) | Fonte de texto, ícones e molduras das janelas |
| `INIT/YAMADA.BIN` | Dados | Tabela binária | Tabela de setor e tamanho de arquivos no disco |

</details>

<details id="magic">
<summary><b>MAGIC</b> – Magias, invocações e ataques (318 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `MAGIC/AEROGA.BIN` | Efeito visual | Código e dados, sem textura TIM | Aero3 (vento)¹ |
| `MAGIC/ALEX.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Alexander¹ |
| `MAGIC/ALEX1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo da invocação Alexander¹ |
| `MAGIC/ALMIGHTY.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ALTEMA.BIN` | Efeito visual | Código MIPS e textura TIM | Ultima¹ |
| `MAGIC/ANGERMAX.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ANTLION.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/AQUA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ATOMIC.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de energia¹ |
| `MAGIC/AWA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/AYASII.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BACUME.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BARRIER.BIN` | Efeito visual | Código e dados, sem textura TIM | Barrier¹ |
| `MAGIC/BEAM.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de feixe¹ |
| `MAGIC/BEAST.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BEAT.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BEATA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BERSERK.BIN` | Efeito visual | Código MIPS e textura TIM | Berserk¹ |
| `MAGIC/BIO.BIN` | Efeito visual | Código MIPS e textura TIM | Bio (veneno)¹ |
| `MAGIC/BIOGA1.BIN` | Efeito visual | Código MIPS e textura TIM | Bio3 (veneno)¹ |
| `MAGIC/BIOGA2.BIN` | Efeito visual | Código MIPS e textura TIM | Bio3 (veneno)¹ |
| `MAGIC/BIORA.BIN` | Efeito visual | Código MIPS e textura TIM | Bio (veneno)¹ |
| `MAGIC/BLASTER.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de energia¹ |
| `MAGIC/BLAVER.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Braver (Cloud)¹ |
| `MAGIC/BOOST.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Boost Jump (Cid)¹ |
| `MAGIC/BRAND.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/BREAK.BIN` | Efeito visual | Código MIPS e textura TIM | Break (terra)¹ |
| `MAGIC/BRIZAD.BIN` | Efeito visual | Código e dados, sem textura TIM | Ice (gelo)¹ |
| `MAGIC/BRIZAG.BIN` | Efeito visual | Código MIPS e textura TIM | Ice3 (gelo)¹ |
| `MAGIC/BRIZAG2.BIN` | Efeito visual | Código MIPS e textura TIM | Ice3 (gelo)¹ |
| `MAGIC/BRIZARA.BIN` | Efeito visual | Código MIPS e textura TIM | Ice2 (gelo)¹ |
| `MAGIC/BUSHIN2.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Doom of the Living (Yuffie)¹ |
| `MAGIC/CAREL.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CATASTRO.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Catastrophe (Barret)¹ |
| `MAGIC/CBREATH.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CHI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CHIKASUI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CHOCO0.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Choco/Mog¹ |
| `MAGIC/CHO_KYU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CLIMB.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Climhazzard (Cloud)¹ |
| `MAGIC/CLUB1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/CLUB2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/COMET.BIN` | Efeito visual | Código MIPS e textura TIM | Comet¹ |
| `MAGIC/COMETEO.BIN` | Efeito visual | Código MIPS e textura TIM | Comet2¹ |
| `MAGIC/CONF.BIN` | Efeito visual | Código MIPS e textura TIM | Confu (confusão)¹ |
| `MAGIC/COSMO.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Cosmo Memory (Red XIII)¹ |
| `MAGIC/DAICHI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DAIONPA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DAISENP.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DEADSEF.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DEATH.BIN` | Efeito visual | Código MIPS e textura TIM | Death (morte)¹ |
| `MAGIC/DEBARIA.BIN` | Efeito visual | Código e dados, sem textura TIM | DeBarrier¹ |
| `MAGIC/DEBUCHO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DEJON.BIN` | Efeito visual | Código MIPS e textura TIM | Remoção do inimigo (Exit)¹ |
| `MAGIC/DETHFO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DETHPER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DIA.BIN` | Efeito visual | Código MIPS e textura TIM | Magia ou ataque de luz¹ |
| `MAGIC/DIA1.BIN` | Efeito visual | Código MIPS e textura TIM | Magia ou ataque de luz¹ |
| `MAGIC/DIA2.BIN` | Efeito visual | Código MIPS e textura TIM | Magia ou ataque de luz¹ |
| `MAGIC/DISE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DIVE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DOKUEKI.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de veneno¹ |
| `MAGIC/DOKUFUKI.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de veneno¹ |
| `MAGIC/DRAGONN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/DYNAMITE.BIN` | Efeito visual | Código MIPS e textura TIM | Dinamite¹ |
| `MAGIC/ECHOES.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ELECBALL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ELEVATOR.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ENERGY.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ERAVE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ESCAPE.BIN` | Efeito visual | Código e dados, sem textura TIM | Escape¹ |
| `MAGIC/ESNA.BIN` | Efeito visual | Código MIPS e textura TIM | Esuna¹ |
| `MAGIC/FAIGA.BIN` | Efeito visual | Código MIPS e textura TIM | Fire3 (fogo)¹ |
| `MAGIC/FAIGA2.BIN` | Efeito visual | Código MIPS e textura TIM | Fire3 (fogo)¹ |
| `MAGIC/FAIRA.BIN` | Efeito visual | Código MIPS e textura TIM | Fire2 (fogo)¹ |
| `MAGIC/FIRE.BIN` | Efeito visual | Código MIPS e textura TIM | Fire (fogo)¹ |
| `MAGIC/FLAME.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de chamas¹ |
| `MAGIC/FLEA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/FREEZE.BIN` | Efeito visual | Código MIPS e textura TIM | Freeze (gelo)¹ |
| `MAGIC/FROG.BIN` | Efeito visual | Código MIPS e textura TIM | Transformação em sapo¹ |
| `MAGIC/FUBUKI.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de nevasca¹ |
| `MAGIC/FULLCARE.BIN` | Efeito visual | Código MIPS e textura TIM | FullCure¹ |
| `MAGIC/GAISEI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GAISHU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GARYU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GAS.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de gás¹ |
| `MAGIC/GATTAI.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GEKI1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GEKI2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GESUI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GOBLINP.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/GOSPEL.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Great Gospel (Aerith)¹ |
| `MAGIC/GRAVIDE.BIN` | Efeito visual | Código MIPS e textura TIM | Demi (gravidade)¹ |
| `MAGIC/GRAVIGA1.BIN` | Efeito visual | Código MIPS e textura TIM | Demi3 (gravidade)¹ |
| `MAGIC/GRAVIGA2.BIN` | Efeito visual | Código MIPS e textura TIM | Demi3 (gravidade)¹ |
| `MAGIC/GRAVIRA.BIN` | Efeito visual | Código MIPS e textura TIM | Demi2 (gravidade)¹ |
| `MAGIC/GRENADE.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de granada¹ |
| `MAGIC/HADES.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Hades¹ |
| `MAGIC/HADO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HADOHO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HAKAI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HAKOU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HAKUGEK1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HAKUGEK2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HANMMER.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HARI1000.BIN` | Efeito visual | Código MIPS e textura TIM | 1000 Needles (mil agulhas)¹ |
| `MAGIC/HARRIER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HATENA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HEART1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HEART2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HEATBU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HEIST.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HIKARI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HIKARI2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HIKARI3.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HIWIND.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Highwind (Cid)¹ |
| `MAGIC/HMOON.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Howling Moon (Red XIII)¹ |
| `MAGIC/HO_DEN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HVSHOT.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/HYPER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/H_BLOW.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/IFLEET.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Ifrit¹ |
| `MAGIC/ITO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/IYASHI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JAKI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JAMMER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JAMMER2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JIBAKU1.BIN` | Efeito visual | Código MIPS e textura TIM | Autodestruição¹ |
| `MAGIC/JIBAKU2.BIN` | Efeito visual | Código MIPS e textura TIM | Autodestruição¹ |
| `MAGIC/JIBASIRI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JINRAI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JOKER1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/JOKER2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KAEN.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de labaredas¹ |
| `MAGIC/KAEN2.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de labaredas¹ |
| `MAGIC/KAERU.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque relacionado a sapo¹ |
| `MAGIC/KAFUN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KAKUSAN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KAMA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KAMA2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KIEN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KINZAN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KNIGHT1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 1 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT10.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 10 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT11.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 11 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT12.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 12 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT13.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 13 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT14.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 14 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT15.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 15 da invocação Knights of the Round¹. Idêntico a `ENEMY6/SEFFECT.LZS` |
| `MAGIC/KNIGHT2.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 2 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT3.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 3 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT4.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 4 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT5.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 5 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT6.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 6 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT7.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 7 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT8.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 8 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHT9.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo do cavaleiro nº 9 da invocação Knights of the Round¹ |
| `MAGIC/KNIGHTS.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Knights of the Round¹ |
| `MAGIC/KONA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KONOHA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KOROSI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KOUDAN1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KOUDAN2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KUJATA.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Kjata¹ |
| `MAGIC/KUJATA1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo da invocação Kjata¹ |
| `MAGIC/KUSAI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/KYOGIRI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/LAMU.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Ramuh¹ |
| `MAGIC/LASBOSS.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque do chefe final¹ |
| `MAGIC/LASBOSS2.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque do chefe final¹ |
| `MAGIC/LASER.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de laser¹ |
| `MAGIC/LASER2.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de laser¹ |
| `MAGIC/LASTBOSS.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo ligado ao chefe final¹ |
| `MAGIC/LGIRL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/LUNATIC.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/LV4JIBAK.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/LV5DETH.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MABARIA.BIN` | Efeito visual | Código e dados, sem textura TIM | MBarrier¹ |
| `MAGIC/MAGEND.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MAGIKAL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MAGMA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MAGMA2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MATRA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MDANCE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MEIKYO.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Clear Tranquil (Yuffie)¹ |
| `MAGIC/MGBEAM.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de feixe¹ |
| `MAGIC/MINIMAM.BIN` | Efeito visual | Código MIPS e textura TIM | Mini¹ |
| `MAGIC/MISSILE.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de mísseis¹ |
| `MAGIC/MIZU.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de água¹ |
| `MAGIC/MIZUFUKI.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de água¹ |
| `MAGIC/MOD.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MRAIN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/MYTYG.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/M_BREAK.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/NADARE.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de avalanche¹ |
| `MAGIC/NANNTOKA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/NAPALM.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de napalm¹ |
| `MAGIC/NETSU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/NIGHT.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/NONOSHI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/NORTHERN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ODIN1.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Odin¹ |
| `MAGIC/ODIN1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo da invocação Odin¹ |
| `MAGIC/ODIN2.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Odin¹ |
| `MAGIC/OIL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ONPA.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ONSEN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/OSEN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/OTSUNAMI.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de onda gigante¹ |
| `MAGIC/PHOENIX.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Phoenix¹ |
| `MAGIC/PINK.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/PUNCH.BIN` | Efeito visual | Código e dados, sem textura TIM | Ataque de soco¹ |
| `MAGIC/QUASAR.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de energia¹ |
| `MAGIC/QUEIG.BIN` | Efeito visual | Código MIPS e textura TIM | Quake3 (terra)¹ |
| `MAGIC/QUEIK.BIN` | Efeito visual | Código MIPS e textura TIM | Quake (terra)¹ |
| `MAGIC/QUEIR.BIN` | Efeito visual | Código MIPS e textura TIM | Quake2 (terra)¹ |
| `MAGIC/Q_KETSU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/Q_SHU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/RAISE.BIN` | Efeito visual | Código MIPS e textura TIM | Life (ressurreição)¹ |
| `MAGIC/RAKUSEKI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/RANTO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/REAZER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/REFREC.BIN` | Efeito visual | Código e dados, sem textura TIM | Reflect¹ |
| `MAGIC/REIKI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/REITO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/RENBAKU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/RESIST.BIN` | Efeito visual | Código MIPS e textura TIM | Resist¹ |
| `MAGIC/RE_DO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/RIVA.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Leviathan¹ |
| `MAGIC/RMISSILE.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de mísseis¹ |
| `MAGIC/ROCKET.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de foguete¹ |
| `MAGIC/ROLLFIRE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SAIKYO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SAILESS.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SATAN.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Satan Slam (Vincent)¹ |
| `MAGIC/SCOPE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SDUST.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Stardust Ray (Red XIII)¹ |
| `MAGIC/SEALD.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SEARCH.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SEED.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SEIJA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SEKIKA.BIN` | Efeito visual | Código MIPS e textura TIM | Petrificação¹ |
| `MAGIC/SENNKOKU.BIN` | Efeito visual | Código MIPS e textura TIM | Sentença de morte¹ |
| `MAGIC/SFLEA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SHAKU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SHIELD.BIN` | Efeito visual | Código e dados, sem textura TIM | Shield¹ |
| `MAGIC/SHINRA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SHOWER.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SIVA.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Shiva¹ |
| `MAGIC/SLDFANG.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Sled Fang (Red XIII)¹ |
| `MAGIC/SLIPL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SLOW.BIN` | Efeito visual | Código MIPS e textura TIM | Slow¹ |
| `MAGIC/SMKBALL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SMOG2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SOUTHERN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SPADE1.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SPADE2.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SPARK.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/STING.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/STOP.BIN` | Efeito visual | Código MIPS e textura TIM | Stop¹ |
| `MAGIC/SUMI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/SUNA.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de areia¹ |
| `MAGIC/S_BEAM.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de feixe¹ |
| `MAGIC/S_GUARD.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TAIL.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque com a cauda¹ |
| `MAGIC/TAN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TBREATH.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TEARS.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/THREAT.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/THUNDER.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de raio¹ |
| `MAGIC/THUNDER2.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de raio¹ |
| `MAGIC/THUNDERA.BIN` | Efeito visual | Código MIPS e textura TIM | Bolt2 (raio)¹ |
| `MAGIC/THUNDG1.BIN` | Efeito visual | Código MIPS e textura TIM | Bolt3 (raio)¹ |
| `MAGIC/THUNDG2.BIN` | Efeito visual | Código MIPS e textura TIM | Bolt3 (raio)¹ |
| `MAGIC/TIFA.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TIFATIFA.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo ligado a Tifa¹ |
| `MAGIC/TIMEDMG.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TITAN.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Titan¹ |
| `MAGIC/TOBOE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TODO.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TORNADO.BIN` | Efeito visual | Código MIPS e textura TIM | Tornado¹ |
| `MAGIC/TOYBOX.BIN` | Efeito visual | Código MIPS e textura TIM | Limit Break Toy Box (Cait Sith)¹ |
| `MAGIC/TO_SEKI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TRAINN.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TRIANGLE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TSOL.BIN` | Efeito visual | Código e dados, sem textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/TSURARA.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de pingentes de gelo¹ |
| `MAGIC/TUPON.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Typoon¹ |
| `MAGIC/TUPON1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo da invocação Typoon¹. Idêntico a `MAGIC/VAHA0_5.LZS` |
| `MAGIC/UTAGOE.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/VAHA0_1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHA0_2.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHA0_3.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHA0_4.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHA0_5.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹. Idêntico a `MAGIC/TUPON1.LZS` |
| `MAGIC/VAHA2_1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHA2_2.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHAMUT.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Bahamut¹ |
| `MAGIC/VAHAMUT0.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Bahamut ZERO¹ |
| `MAGIC/VAHAMUT1.LZS` | Modelo 3D | Modelo e animações, LZS | Modelo usado em uma invocação Bahamut¹ |
| `MAGIC/VAHAMUT2.BIN` | Efeito visual | Código MIPS e textura TIM | Invocação Neo Bahamut¹ |
| `MAGIC/VEGET.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/WALL.BIN` | Efeito visual | Código e dados, sem textura TIM | Wall¹ |
| `MAGIC/WEP3.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/WEP4.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/WHIRL.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/WLASER.BIN` | Efeito visual | Código MIPS e textura TIM | Ataque de laser¹ |
| `MAGIC/WPBA.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Barret¹ |
| `MAGIC/WPBI.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Vincent¹ |
| `MAGIC/WPCU.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Cloud¹ |
| `MAGIC/WPEA.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Aerith¹ |
| `MAGIC/WPKE.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Cait Sith¹ |
| `MAGIC/WPSI.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Cid¹ |
| `MAGIC/WPYU.BIN` | Efeito visual | Código e dados, sem textura TIM | Efeito das armas de Yuffie¹ |
| `MAGIC/W_WIND.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/YAMI.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/YU_WAKU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |
| `MAGIC/ZENBAKU.BIN` | Efeito visual | Código MIPS e textura TIM | Animação de magia ou ataque; qual, não identificado |

</details>

<details id="menu">
<summary><b>MENU</b> – Menus e retratos (26 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `MENU/BARRE.TIM` | Imagem | TIM | Retrato: Barret |
| `MENU/BGINMENU.MNU` | Programa | Código MIPS | Tela inicial (novo jogo ou continuar) |
| `MENU/BINS.TIM` | Imagem | TIM | Retrato: Vincent |
| `MENU/CHNGMENU.MNU` | Programa | Código MIPS | Troca de disco ou de grupo¹ |
| `MENU/CHOCO.TIM` | Imagem | TIM | Retrato: Chocobo |
| `MENU/CIDO.TIM` | Imagem | TIM | Retrato: Cid |
| `MENU/CLOUD.TIM` | Imagem | TIM | Retrato: Cloud |
| `MENU/CNFGMENU.MNU` | Programa | Código MIPS | Tela de configurações |
| `MENU/EARITH.TIM` | Imagem | TIM | Retrato: Aerith |
| `MENU/EQIPMENU.MNU` | Programa | Código MIPS | Tela de equipamento |
| `MENU/FORMMENU.MNU` | Programa | Código MIPS | Tela de formação do grupo |
| `MENU/ITEMMENU.MNU` | Programa | Código MIPS e TIM | Tela de itens |
| `MENU/KALI.TIM` | Imagem | TIM | Imagem provisória com texto em japonês, no lugar de um retrato |
| `MENU/KETC.TIM` | Imagem | TIM | Retrato: Cait Sith |
| `MENU/LIMTMENU.MNU` | Programa | Código MIPS | Tela de Limit Break |
| `MENU/MGICMENU.MNU` | Programa | Código MIPS | Tela de magias |
| `MENU/NAMEMENU.MNU` | Programa | Código MIPS e TIM | Tela de escolha de nome dos personagens |
| `MENU/PATYMENU.MNU` | Programa | Código MIPS | Tela de seleção do grupo |
| `MENU/PCEFI.TIM` | Imagem | TIM | Retrato: Sephiroth |
| `MENU/PCLOUD.TIM` | Imagem | TIM | Retrato: Cloud jovem |
| `MENU/RED.TIM` | Imagem | TIM | Retrato: Red XIII |
| `MENU/SAVEMENU.MNU` | Programa | Código MIPS e TIM | Tela de salvar e carregar |
| `MENU/SHOPMENU.MNU` | Programa | Código MIPS | Tela de loja |
| `MENU/STATMENU.MNU` | Programa | Código MIPS | Tela de status |
| `MENU/TIFA.TIM` | Imagem | TIM | Retrato: Tifa |
| `MENU/YUFI.TIM` | Imagem | TIM | Retrato: Yuffie |

</details>

<details id="mini">
<summary><b>MINI</b> – Minigames (38 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `MINI/ASERI2.SND` | Áudio | Sequência AKAO | Música nº 71, Hurry Faster! |
| `MINI/BGM.LZS` | Áudio | Sequências AKAO, LZS | Silêncio e som de vento (nº 1 e 66) do snowboard¹ |
| `MINI/BGM2.LZS` | Áudio | Sequências AKAO, LZS | Músicas nº 45 (Electric de Chocobo) e 47 (Fanfare) para minigame |
| `MINI/CDREND.BIN` | Outro | Texto | Arquivo fictício para teste de tamanho de setor, segundo o próprio texto |
| `MINI/CHOCOBO.BIN` | Programa | Código MIPS, GZIP | Minigame da corrida de chocobos |
| `MINI/CHOCOBO.DAT` | Dados | Pacote com blocos LZS | Pistas, modelos, gráficos e 4 músicas da corrida de chocobos |
| `MINI/CONDOR.BIN` | Programa | Código MIPS, GZIP | Minigame de batalha do Fort Condor |
| `MINI/CONDOR0.LZS` | Modelo 3D | Pacote binário, LZS | Relevo da encosta do Fort Condor e outros dados, provavelmente os modelos das tropas |
| `MINI/CONDOR1.LZS` | Imagem | TIM (1ª parte), LZS | Imagem de fundo do Fort Condor; continua em CONDOR2 |
| `MINI/CONDOR2.LZS` | Imagem | TIM (2ª parte), LZS | Continuação da imagem de CONDOR1 |
| `MINI/CONDOR3.LZS` | Imagem | Pacote TIM e AKAO, LZS | Painéis e textos do Fort Condor; inclui a música nº 81 |
| `MINI/CONDOR4.LZS` | Imagem | TIM, LZS | Tela de instruções do minigame do Fort Condor |
| `MINI/DATA.BIN` | Dados | Binário | Dados de minigame; função não identificada |
| `MINI/HIGHWAY.BIN` | Programa | Código MIPS, GZIP | Minigame da moto na rodovia |
| `MINI/H_KAWAI.BIN` | Modelo 3D | Modelos e animações | Cloud, motos, inimigos e caminhonete do minigame da moto |
| `MINI/H_TEX.BIN` | Imagem | 51 TIM | Texturas do minigame da moto |
| `MINI/H_XBIN.BIN` | Modelo 3D | Pacote binário com AKAO | Peças do cenário e dados do minigame da moto; inclui a música nº 39, Crazy Motorcycle |
| `MINI/INITDAT0.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 0; função não identificada |
| `MINI/INITDAT1.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 1; função não identificada |
| `MINI/INITDAT2.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 2; função não identificada |
| `MINI/INITDAT3.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 3; função não identificada |
| `MINI/INITDAT4.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 4; função não identificada |
| `MINI/INITDAT5.BIN` | Dados | Binário (10.240 bytes) | Dados iniciais de minigame, conjunto 5; função não identificada |
| `MINI/JET.BIN` | Programa | Código MIPS, GZIP | Minigame da montanha-russa (Speed Square) |
| `MINI/SEN003E.TIZ` | Imagem | TIM, LZS | Painel e instrumentos do minigame do submarino |
| `MINI/SEN013E.TIZ` | Imagem | TIM, LZS | Letras e quadros de ajuda do minigame do submarino |
| `MINI/SENSUI.SND` | Áudio | Sequência AKAO | Sequência nº 89, trecho de cerca de 1 segundo do minigame do submarino |
| `MINI/SNOBO.BIN` | Programa | Código MIPS, GZIP | Minigame de snowboard |
| `MINI/SNOBO2.BIN` | Programa | Código MIPS, GZIP | Minigame de snowboard, segunda versão |
| `MINI/SUBMAR.BIN` | Programa | Código MIPS, GZIP | Minigame do submarino, com os modelos dos submarinos |
| `MINI/TEX.BIN` | Imagem | 10 TIM | Texturas da montanha-russa, com a mira de tiro |
| `MINI/TEXADR.BIN` | Dados | Tabela de endereços | Endereços das texturas de TEX.BIN |
| `MINI/TIM.LZS` | Imagem | 7 TIM, LZS | Texturas do snowboard (árvores, balões) |
| `MINI/TIM2.LZS` | Imagem | 18 TIM, LZS | Texturas do snowboard, segunda versão |
| `MINI/TMD.LZS` | Modelo 3D | TMD, LZS | Modelos do snowboard |
| `MINI/TMD2.LZS` | Modelo 3D | TMD, LZS | Modelos do snowboard, segunda versão |
| `MINI/XBIN2.BIN` | Modelo 3D | Pacote com AKAO, LZS | Cenário, trilho e objetos da montanha-russa; inclui a música nº 56, Gold Saucer |
| `MINI/XBINADR.BIN` | Dados | Tabela de endereços | Endereços dos dados de XBIN2.BIN¹ |

</details>

<details id="mint">
<summary><b>MINT</b> – Identificação do disco (2 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `MINT/DISKINFO.CNF` | Configuração | Texto (Shift-JIS) | Identifica o disco (DISK0001) e traz um aviso em japonês sobre cuidados com o CD |
| `MINT/MOVIE_ID.BIN` | Dados | Tabela binária | Tabela de localização dos filmes¹ |

</details>

<details id="movie">
<summary><b>MOVIE</b> – Filmes e telas (72 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `MOVIE/BIKEGET.MOV` | Vídeo | STR (MDEC) com áudio XA | Fuga do prédio da Shinra: Cloud pega a moto e sai para a rodovia |
| `MOVIE/BISKDEAD.STR` | Vídeo | STR (MDEC), sem áudio | Câmera desce do céu ao entardecer até um desfiladeiro de rocha |
| `MOVIE/BOOGDEMO.STR` | Vídeo | STR (MDEC), sem áudio | Planetário de Bugenhagen: demonstração com cometa e planetas |
| `MOVIE/BOOGDOWN.STR` | Vídeo | STR (MDEC), sem áudio | Planetário de Bugenhagen: plataforma em movimento (nome indica descida) |
| `MOVIE/BOOGSTAR.STR` | Vídeo | STR (MDEC), sem áudio | Planetário de Bugenhagen: sistema solar e explicação do Lifestream |
| `MOVIE/BOOGUP.STR` | Vídeo | STR (MDEC), sem áudio | Planetário de Bugenhagen: plataforma em movimento (nome indica subida) |
| `MOVIE/BRGNVL.MOV` | Vídeo | STR (MDEC) com áudio XA | Ponte de corda do Monte Nibel se rompendo |
| `MOVIE/CAR_1209.STR` | Vídeo | STR (MDEC), sem áudio | Apresentação de um veículo da Shin-Ra Motor Mobiles |
| `MOVIE/CHANGE0.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Personagem diante de uma aeronave |
| `MOVIE/CHANGE1.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Aerith na igreja |
| `MOVIE/CHANGE2.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Red XIII ao luar |
| `MOVIE/CHANGE3.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Sephiroth sob luz verde |
| `MOVIE/CHANGE4.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Cloud diante de Midgar |
| `MOVIE/CHANGE5.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Cait Sith no Gold Saucer |
| `MOVIE/CHANGE6.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Personagem sentado sobre uma aeronave, foguete ao fundo |
| `MOVIE/CHANGE7.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Vincent sob relâmpagos |
| `MOVIE/CHANGE8.LZS` | Imagem | Imagem 16 bits, LZS | Ilustração da troca de disco: Yuffie ao pôr do sol |
| `MOVIE/DISK1.LZS` | Imagem | Imagem 16 bits, LZS | Aviso "Please insert DISC 1" |
| `MOVIE/DISK2.LZS` | Imagem | Imagem 16 bits, LZS | Aviso "Please insert DISC 2" |
| `MOVIE/DISK3.LZS` | Imagem | Imagem 16 bits, LZS | Aviso "Please insert DISC 3" |
| `MOVIE/D_ROPEGO.MOV` | Vídeo | STR (MDEC) com áudio XA | Bondinho na estação inferior do Gold Saucer (partida) |
| `MOVIE/D_ROPEIN.MOV` | Vídeo | STR (MDEC) com áudio XA | Bondinho na estação inferior do Gold Saucer (chegada) |
| `MOVIE/EARITHDD.MOV` | Vídeo | STR (MDEC) com áudio XA | Morte de Aerith |
| `MOVIE/FALLPL.MOV` | Vídeo | STR (MDEC) com áudio XA | Queda da placa do Setor 7, com a fuga pelo cabo |
| `MOVIE/FSHIP2.BIN` | Imagem | 45 quadros MDEC | Animação de céu nublado (tons escuros), vista do dirigível |
| `MOVIE/FSHIP2N.BIN` | Imagem | 45 quadros MDEC | Animação de céu nublado (variação de cor), vista do dirigível |
| `MOVIE/FUNERAL.STR` | Vídeo | STR (MDEC), sem áudio | Cloud deposita Aerith no lago |
| `MOVIE/GOLD1.MOV` | Vídeo | STR (MDEC) com áudio XA | Chegada ao Gold Saucer |
| `MOVIE/GOLD2.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: vista da montanha-russa e da lua |
| `MOVIE/GOLD3.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: passeio visto pela janela da gôndola |
| `MOVIE/GOLD4.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: vista aérea e estátua dourada |
| `MOVIE/GOLD5.STR` | Vídeo | STR (MDEC), sem áudio | Gold Saucer: balões coloridos |
| `MOVIE/GOLD6.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: hotel fantasma sob nuvens |
| `MOVIE/GOLD7.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: fogos de artifício |
| `MOVIE/GOLD7_2.MOV` | Vídeo | STR (MDEC) com áudio XA | Gold Saucer: fogos de artifício, vista externa |
| `MOVIE/HIWIND0.MOV` | Vídeo | STR (MDEC) com áudio XA | Dirigível Highwind em Junon |
| `MOVIE/JAIROFAL.MOV` | Vídeo | STR (MDEC) com áudio XA | Avião Tiny Bronco cai no mar |
| `MOVIE/JAIROFLY.MOV` | Vídeo | STR (MDEC) com áudio XA | Avião Tiny Bronco decola em Rocket Town |
| `MOVIE/JENOVA_E.MOV` | Vídeo | STR (MDEC) com áudio XA | Sephiroth e Jenova no reator de Nibelheim (com legendas em inglês) |
| `MOVIE/JUNAIRD.STR` | Vídeo | STR (MDEC), sem áudio | Plataforma do aeroporto de Junon (nome indica descida) |
| `MOVIE/JUNAIRU.STR` | Vídeo | STR (MDEC), sem áudio | Plataforma do aeroporto de Junon (nome indica subida) |
| `MOVIE/JUNELEGO.STR` | Vídeo | STR (MDEC), sem áudio | Elevador industrial de Junon (nome indica partida) |
| `MOVIE/JUNELEIN.STR` | Vídeo | STR (MDEC), sem áudio | Elevador industrial de Junon (nome indica chegada) |
| `MOVIE/JUNIN_GO.STR` | Vídeo | STR (MDEC), sem áudio | Elevador industrial de Junon, com aviso "Caution" (partida) |
| `MOVIE/JUNIN_IN.STR` | Vídeo | STR (MDEC), sem áudio | Elevador industrial de Junon, com aviso "Caution" (chegada) |
| `MOVIE/JUNON.STR` | Vídeo | STR (MDEC), sem áudio | Vista de Junon e do canhão |
| `MOVIE/MAINPLR.MOV` | Vídeo | STR (MDEC) com áudio XA | Câmera pela estrutura de sustentação da placa de Midgar |
| `MOVIE/MK8.STR` | Vídeo | STR (MDEC), sem áudio | Explosão e fogo em uma área de Midgar |
| `MOVIE/MKUP.STR` | Vídeo | STR (MDEC), sem áudio | Subida da câmera até o reator Mako |
| `MOVIE/MONITOR.STR` | Vídeo | STR (MDEC), sem áudio | Sala de monitores de vigilância e corredor de elevadores |
| `MOVIE/MTCRL.STR` | Vídeo | STR (MDEC), sem áudio | Trilhos do Monte Corel vistos em túnel de vigas |
| `MOVIE/MTNVL.STR` | Vídeo | STR (MDEC), sem áudio | Vista do Monte Nibel |
| `MOVIE/MTNVL2.STR` | Vídeo | STR (MDEC), sem áudio | Monte Nibel até o reator |
| `MOVIE/NIVLSFS.MOV` | Vídeo | STR (MDEC) com áudio XA | Sephiroth entre as chamas em Nibelheim |
| `MOVIE/NORTHMK.MOV` | Vídeo | STR (MDEC) com áudio XA | Explosão do reator nº 1 |
| `MOVIE/NULL1MIN.DAT` | Outro | Bytes zerados | Preenchimento sem conteúdo; o nome indica 1 minuto nulo |
| `MOVIE/NVLMK.MOV` | Vídeo | STR (MDEC) com áudio XA | Interior do reator de Nibelheim (cápsulas) |
| `MOVIE/ONTRAIN.MOV` | Vídeo | STR (MDEC) com áudio XA | Trem entrando no túnel de Midgar |
| `MOVIE/OPENING.BIN` | Imagem | Pacote de imagens, código e AKAO | Créditos de abertura; inclui a música The Prelude |
| `MOVIE/OPENINGE.MOV` | Vídeo | STR (MDEC) com áudio XA | Abertura do jogo: estrelas, Aerith e Midgar |
| `MOVIE/OPENMV.BIN` | Imagem | 30 quadros MDEC | Animação azul luminosa usada em telas de abertura¹ |
| `MOVIE/OVER.LZS` | Imagem | Imagem, LZS | Tela de Game Over |
| `MOVIE/OVER2.SND` | Áudio | Sequência AKAO | Música nº 59, Continue (Game Over). Idêntico a `ENEMY6/OVER2.SND` |
| `MOVIE/PLREXP.MOV` | Vídeo | STR (MDEC) com áudio XA | Explosão do pilar do Setor 7 |
| `MOVIE/RCKTFAIL.MOV` | Vídeo | STR (MDEC) com áudio XA | Lançamento cancelado do foguete em Rocket Town |
| `MOVIE/SETO.STR` | Vídeo | STR (MDEC), sem áudio | Seto petrificado, ao luar |
| `MOVIE/SMK.STR` | Vídeo | STR (MDEC), sem áudio | Descarga elétrica destrói uma passarela do reator |
| `MOVIE/SOUTHMK.MOV` | Vídeo | STR (MDEC) com áudio XA | Explosão do reator nº 5 |
| `MOVIE/STAFF.BIN` | Imagem | Pacote de imagens, dados e AKAO | Créditos finais; inclui músicas do encerramento |
| `MOVIE/STAFF2.BIN` | Imagem | Pacote de imagens, dados e AKAO | Segunda parte dos créditos finais (listas de nomes); inclui músicas |
| `MOVIE/U_ROPEGO.MOV` | Vídeo | STR (MDEC) com áudio XA | Bondinho na estação superior do Gold Saucer (partida) |
| `MOVIE/U_ROPEIN.MOV` | Vídeo | STR (MDEC) com áudio XA | Bondinho na estação superior do Gold Saucer (chegada) |

</details>

<details id="raiz">
<summary><b>Raiz</b> – Arquivos de partida (2 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `SCUS_941.63` | Programa | Executável PSX (PS-X EXE) | Executável principal do jogo; inclui o driver de som AKAO |
| `SYSTEM.CNF` | Configuração | Texto | Arquivo de partida do console: indica o executável a carregar |

</details>

<details id="sound">
<summary><b>SOUND</b> – Instrumentos e efeitos sonoros (5 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `SOUND/EFFECT.ALL` | Áudio | Sequências AKAO | Partituras dos 721 efeitos sonoros |
| `SOUND/INSTR.ALL` | Áudio | ADPCM do PSX | Amostras do banco principal de instrumentos |
| `SOUND/INSTR.DAT` | Dados | Tabela binária | Afinação, volume e loop dos instrumentos do banco principal |
| `SOUND/INSTR2.ALL` | Áudio | ADPCM do PSX | Amostras do segundo banco, usado em One-Winged Angel |
| `SOUND/INSTR2.DAT` | Dados | Tabela binária | Afinação, volume e loop dos instrumentos do segundo banco |

</details>

<details id="stage1">
<summary><b>STAGE1</b> – Cenários de batalha 0 a 49 (53 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `STAGE1/CAMDAT0.LZS` | Dados | Binário, LZS | Movimentos de câmera das batalhas, conjunto 0 |
| `STAGE1/CAMDAT1.LZS` | Dados | Binário, LZS | Movimentos de câmera das batalhas, conjunto 1 |
| `STAGE1/CAMDAT2.LZS` | Dados | Binário, LZS | Movimentos de câmera das batalhas, conjunto 2 |
| `STAGE1/STAGE00.LZS` | Outro | Cenário mínimo, LZS | Cenário de batalha nº 00, praticamente vazio |
| `STAGE1/STAGE01.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 01 |
| `STAGE1/STAGE02.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 02 |
| `STAGE1/STAGE03.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 03 |
| `STAGE1/STAGE04.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 04 |
| `STAGE1/STAGE05.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 05 |
| `STAGE1/STAGE06.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 06 |
| `STAGE1/STAGE07.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 07 |
| `STAGE1/STAGE08.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 08 |
| `STAGE1/STAGE09.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 09 |
| `STAGE1/STAGE10.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 10 |
| `STAGE1/STAGE11.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 11 |
| `STAGE1/STAGE12.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 12 |
| `STAGE1/STAGE13.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 13 |
| `STAGE1/STAGE14.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 14 |
| `STAGE1/STAGE15.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 15 |
| `STAGE1/STAGE16.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 16 |
| `STAGE1/STAGE17.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 17 |
| `STAGE1/STAGE18.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 18 |
| `STAGE1/STAGE19.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 19 |
| `STAGE1/STAGE20.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 20 |
| `STAGE1/STAGE21.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 21 |
| `STAGE1/STAGE22.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 22 |
| `STAGE1/STAGE23.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 23 |
| `STAGE1/STAGE24.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 24 |
| `STAGE1/STAGE25.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 25 |
| `STAGE1/STAGE26.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 26 |
| `STAGE1/STAGE27.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 27 |
| `STAGE1/STAGE28.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 28 |
| `STAGE1/STAGE29.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 29 |
| `STAGE1/STAGE30.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 30 |
| `STAGE1/STAGE31.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 31 |
| `STAGE1/STAGE32.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 32 |
| `STAGE1/STAGE33.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 33 |
| `STAGE1/STAGE34.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 34 |
| `STAGE1/STAGE35.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 35 |
| `STAGE1/STAGE36.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 36 |
| `STAGE1/STAGE37.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 37 |
| `STAGE1/STAGE38.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 38 |
| `STAGE1/STAGE39.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 39 |
| `STAGE1/STAGE40.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 40 |
| `STAGE1/STAGE41.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 41 |
| `STAGE1/STAGE42.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 42 |
| `STAGE1/STAGE43.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 43 |
| `STAGE1/STAGE44.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 44 |
| `STAGE1/STAGE45.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 45 |
| `STAGE1/STAGE46.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 46 |
| `STAGE1/STAGE47.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 47 |
| `STAGE1/STAGE48.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 48 |
| `STAGE1/STAGE49.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 49 |

</details>

<details id="stage2">
<summary><b>STAGE2</b> – Cenários de batalha 50 a 89 (40 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `STAGE2/STAGE50.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 50 |
| `STAGE2/STAGE51.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 51 |
| `STAGE2/STAGE52.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 52 |
| `STAGE2/STAGE53.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 53 |
| `STAGE2/STAGE54.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 54 |
| `STAGE2/STAGE55.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 55 |
| `STAGE2/STAGE56.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 56 |
| `STAGE2/STAGE57.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 57 |
| `STAGE2/STAGE58.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 58 |
| `STAGE2/STAGE59.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 59 |
| `STAGE2/STAGE60.LZS` | Outro | Cenário mínimo, LZS | Cenário de batalha nº 60, praticamente vazio |
| `STAGE2/STAGE61.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 61 |
| `STAGE2/STAGE62.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 62 |
| `STAGE2/STAGE63.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 63 |
| `STAGE2/STAGE64.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 64 |
| `STAGE2/STAGE65.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 65 |
| `STAGE2/STAGE66.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 66 |
| `STAGE2/STAGE67.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 67 |
| `STAGE2/STAGE68.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 68 |
| `STAGE2/STAGE69.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 69 |
| `STAGE2/STAGE70.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 70 |
| `STAGE2/STAGE71.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 71 |
| `STAGE2/STAGE72.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 72 |
| `STAGE2/STAGE73.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 73 |
| `STAGE2/STAGE74.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 74 |
| `STAGE2/STAGE75.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 75 |
| `STAGE2/STAGE76.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 76 |
| `STAGE2/STAGE77.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 77 |
| `STAGE2/STAGE78.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 78 |
| `STAGE2/STAGE79.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 79 |
| `STAGE2/STAGE80.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 80 |
| `STAGE2/STAGE81.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 81 |
| `STAGE2/STAGE82.LZS` | Outro | Cenário mínimo, LZS | Cenário de batalha nº 82, praticamente vazio |
| `STAGE2/STAGE83.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 83 |
| `STAGE2/STAGE84.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 84 |
| `STAGE2/STAGE85.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 85 |
| `STAGE2/STAGE86.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 86 |
| `STAGE2/STAGE87.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 87 |
| `STAGE2/STAGE88.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 88 |
| `STAGE2/STAGE89.LZS` | Modelo 3D | Modelo com texturas TIM, LZS | Cenário de batalha nº 89 |

</details>

<details id="startup">
<summary><b>STARTUP</b> – Tela inicial da Sony (1 arquivo)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `STARTUP/SCEAP.LZS` | Imagem | Imagem 16 bits, LZS | Tela "Sony Computer Entertainment America Presents" |

</details>

<details id="world">
<summary><b>WORLD</b> – Mapa-múndi (43 arquivos)</summary>

| Arquivo | Categoria | Formato | Descrição |
|---|---|---|---|
| `WORLD/FIELD.TBL` | Dados | Tabela binária | Pontos de entrada do mapa-múndi para os cenários |
| `WORLD/WM.PRE` | Dados | Binário, LZS | Dados pré-carregados do mapa-múndi¹ |
| `WORLD/WM0.BOT` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi em outra organização de blocos: superfície |
| `WORLD/WM0.BSZ` | Modelo 3D | Modelos, LZS | Personagens e veículos do mapa-múndi: superfície |
| `WORLD/WM0.EV` | Script e dados | Script de eventos | Eventos do mapa-múndi: superfície |
| `WORLD/WM0.MAP` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi: superfície |
| `WORLD/WM0.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 0 |
| `WORLD/WM0S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 0 (versão reduzida) |
| `WORLD/WM1.BOT` | Outro | Arquivo fictício (2 bytes) | Sem conteúdo útil |
| `WORLD/WM1.BSZ` | Modelo 3D | Modelos, LZS | Personagens e veículos do mapa-múndi: conjunto 1 |
| `WORLD/WM1.EV` | Script e dados | Script de eventos | Eventos do mapa-múndi: conjunto 1 |
| `WORLD/WM1.MAP` | Outro | Arquivo fictício (2 bytes) | Sem conteúdo útil |
| `WORLD/WM1.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 1 |
| `WORLD/WM1S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 1 (versão reduzida) |
| `WORLD/WM2.BOT` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi em outra organização de blocos: mundo submarino |
| `WORLD/WM2.BSZ` | Modelo 3D | Modelos, LZS | Personagens e veículos do mapa-múndi: mundo submarino |
| `WORLD/WM2.EV` | Script e dados | Script de eventos | Eventos do mapa-múndi: mundo submarino |
| `WORLD/WM2.MAP` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi: mundo submarino |
| `WORLD/WM2.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 2 |
| `WORLD/WM2S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 2 (versão reduzida) |
| `WORLD/WM3.BOT` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi em outra organização de blocos: mapa da Grande Geleira |
| `WORLD/WM3.BSZ` | Modelo 3D | Modelos, LZS | Personagens e veículos do mapa-múndi: mapa da Grande Geleira |
| `WORLD/WM3.EV` | Script e dados | Script de eventos | Eventos do mapa-múndi: mapa da Grande Geleira |
| `WORLD/WM3.MAP` | Modelo 3D | Malha do terreno, blocos LZS | Terreno do mapa-múndi: mapa da Grande Geleira |
| `WORLD/WM3.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 3 |
| `WORLD/WM3S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 3 (versão reduzida) |
| `WORLD/WM4.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 4 |
| `WORLD/WM4S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 4 (versão reduzida) |
| `WORLD/WM5.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 5 |
| `WORLD/WM5S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 5 (versão reduzida) |
| `WORLD/WM6.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 6 |
| `WORLD/WM6S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 6 (versão reduzida) |
| `WORLD/WM7.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 7 |
| `WORLD/WM7S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 7 (versão reduzida) |
| `WORLD/WM8.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 8 |
| `WORLD/WM8S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 8 (versão reduzida) |
| `WORLD/WM9.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 9 |
| `WORLD/WM9S.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação 9 (versão reduzida) |
| `WORLD/WMA.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação A |
| `WORLD/WMAS.TXZ` | Imagem | Pacote de texturas, dados e AKAO, LZS | Texturas, dados e músicas do mapa-múndi, variação A (versão reduzida) |
| `WORLD/WMB.TXZ` | Imagem | Pacote de texturas e modelos, LZS | Texturas e modelos do mundo submarino |
| `WORLD/WMC.TXZ` | Imagem | Pacote de texturas e modelos, LZS | Texturas e modelos do mapa da Grande Geleira |
| `WORLD/WORLD.BIN` | Programa | Código MIPS, GZIP | Módulo principal do mapa-múndi |

</details>
