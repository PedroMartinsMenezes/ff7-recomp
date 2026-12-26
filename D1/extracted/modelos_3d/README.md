# Modelos 3D

Modelos do Disco 1 em **GLB** (glTF 2.0), com cores, texturas, esqueleto e animações no próprio arquivo.

**Para escolher um modelo, abra [catalogo.html](catalogo.html) no navegador:** tem uma imagem de cada um e busca por nome ou cenário. Clique em um modelo para vê-lo em 3D.

## Conteúdo

| Pasta | Modelos | Conteúdo |
|---|---:|---|
| `personagens_batalha/` | 20 | Personagens do grupo em batalha, com a primeira arma na mão. |
| `armas/` | 115 | Cada arma em separado, sem repetições. |
| `inimigos/` | 309 | Inimigos e chefes, com os nomes do jogo em inglês. |
| `cenarios_de_batalha/` | 90 | Arenas de batalha. |
| `personagens_campo/` | 9 | Os nove personagens na versão simplificada usada nos cenários. |
| `personagens_secundarios/` | 205 | Demais personagens dos cenários e variações dos principais. |
| `objetos_de_campo/` | 193 | Baús, portas, veículos, animais e outros modelos dos cenários. |
| `previas/` | 941 | Imagens usadas pelo catálogo. |
| `visualizar/` | 941 | Cópias compactadas que o catálogo usa para abrir os modelos em 3D (108 MB). |

## Ver em 3D pelo catálogo

Ao clicar em um modelo, o catálogo abre o [Babylon.js Sandbox](https://sandbox.babylonjs.com) em outra aba, já com o modelo.

- Precisa de internet, para carregar a página da sandbox. O modelo não é enviado ao servidor dela: vai na parte do endereço que fica só no navegador.
- Os dados vêm da pasta `visualizar/`, que precisa ficar ao lado do `catalogo.html`.
- Seis personagens de cenário (BALLET, CID, CLOUD, EARITH, TIFA e YUFI) são grandes demais para caber no endereço. Neles, a sandbox mostra só parte das animações, e o catálogo informa quantas. O arquivo GLB tem todas.
- Testado no Chrome e no Edge. Outros navegadores podem ter um limite menor para o tamanho do endereço.

## Como abrir

- **Blender:** Arquivo > Importar > glTF 2.0. As cores aparecem no modo *Material Preview*.
- **Visualizador 3D do Windows** ou qualquer visualizador de glTF.

## Nomes

- `ENEMY022_Guard_Scorpion`: arquivo original e nome do inimigo. Sem nome quando o jogo não o informa.
- `BALLET` é Barret, `EARITH` é Aerith, `KETCY` é Cait Sith, `YUFI` é Yuffie, `VINSENT` é Vincent e `SEFIROS` é Sephiroth. São as grafias do disco.
- `HICLOUD` é o Cloud com mais polígonos. `GALL`, `DEATHGIG`, `HELLMASK` e `CHAOS` são as transformações de Vincent.
- `MD1STIN_m02`: primeiro cenário em que o modelo aparece e sua posição nele. O disco não traz o nome desses personagens.
- **Animações:** `anim_00` é a posição de espera em batalha. Nos modelos de cenário, o nome indica de onde a animação veio.
- **Cenários de batalha:** cada parte é um objeto separado. `ceu_` e `chao_` são as partes gigantes ao redor; oculte-as para enxergar melhor a arena.

## Limitações

- As proporções são as do jogo, mas a escala em metros é uma escolha minha (500 unidades = 1 m).
- As cores são as gravadas no modelo, sem a iluminação que o jogo aplica na hora.
- Os olhos dos personagens de cenário foram afastados cerca de 2 unidades da pele, para não piscarem nos visualizadores. Eles ficam abertos: o piscar não foi incluído.
- A transparência de vidros, luzes e efeitos é aproximada nos inimigos e não foi aplicada nos cenários de batalha.
- As velocidades (15 quadros/s em batalha e 30 nos cenários) são as usuais do jogo, não foram lidas dos arquivos.
- `ENEMY015` (Eye) não tem polígonos no disco e ficou de fora. `ENEMY000` é a pirâmide usada como modelo vazio.
- `STAGE00`, `STAGE60` e `STAGE82` são só um piso preto, como no disco.
- Não estão aqui os modelos de magias e invocações, do mapa-múndi e dos minigames.

## Conferência

Todos os GLB passaram por uma checagem automática de estrutura, e as malhas foram lidas do disco sem sobras nem falhas.
As imagens do catálogo foram geradas a partir dos próprios GLB. Abri uma amostra no Babylon.js Sandbox, com texturas e animações corretas. Não testei no Blender.

## Inimigos repetidos

Estes arquivos do disco são idênticos a outro e não foram duplicados:

| Modelo salvo | Arquivos iguais |
|---|---|
| `ENEMY000` | ENEMY001, ENEMY002, ENEMY003, ENEMY004, ENEMY005, ENEMY006, ENEMY007, ENEMY008, ENEMY009, ENEMY049 |
| `ENEMY035` | ENEMY036, ENEMY359, ENEMY360, ENEMY361 |
| `ENEMY048` | ENEMY127, ENEMY274, ENEMY297 |
| `ENEMY060` | ENEMY094, ENEMY249 |
| `ENEMY128` | ENEMY275, ENEMY281, ENEMY298 |
| `ENEMY129` | ENEMY179 |
| `ENEMY143` | ENEMY178 |
| `ENEMY159` | ENEMY180 |
| `ENEMY162` | ENEMY181 |
| `ENEMY173` | ENEMY250 |
| `ENEMY239` | ENEMY265 |
| `ENEMY269` | ENEMY363 |
| `ENEMY270` | ENEMY362 |
| `ENEMY282` | ENEMY283, ENEMY284 |
| `ENEMY325` | ENEMY328 |
| `ENEMY326` | ENEMY329 |
| `ENEMY327` | ENEMY330 |
| `ENEMY333` | ENEMY334 |
| `ENEMY335` | ENEMY336 |
| `ENEMY337` | ENEMY364 |
| `ENEMY339` | ENEMY340, ENEMY341, ENEMY342, ENEMY343, ENEMY344, ENEMY345, ENEMY346, ENEMY347, ENEMY348, ENEMY349, ENEMY350, ENEMY351, ENEMY352 |
| `ENEMY353` | ENEMY354, ENEMY355, ENEMY356, ENEMY357, ENEMY358 |
| `ENEMY365` | ENEMY366, ENEMY367, ENEMY368, ENEMY369 |
