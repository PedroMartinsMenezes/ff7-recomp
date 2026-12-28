# Final Fantasy VII (PSX) – Disco 1: arquivos extraídos

Imagens, sons, vídeos e modelos 3D extraídos da pasta `original/` e convertidos para formatos comuns.
A pasta `original/` foi apenas lida.

Total: cerca de 15.750 arquivos, 3,4 GB.

## Conteúdo

### Vídeo

| Pasta | Arquivos | Tamanho | Conteúdo |
|---|---:|---:|---|
| `video/` | 51 | 193 MB | Filmes em MP4 (H.264, 320x224, 15 quadros/s). 28 têm áudio. |

### Áudio

| Pasta ou arquivo | Arquivos | Tamanho | Conteúdo |
|---|---:|---:|---|
| `audio/musica/` | 99 | 1,6 GB | Músicas em FLAC (cerca de 5 horas). **Use estes para ouvir.** |
| `audio/efeitos/` | 721 | 494 MB | Efeitos sonoros em WAV. |
| `audio/filmes_xa/` | 28 | 122 MB | Trilha original dos filmes em WAV (37.800 Hz, estéreo). |
| `audio/musica_midi/` | 101 | 4,9 MB | Partituras das músicas em MIDI. Opcional. |
| `audio/efeitos_midi/` | 721 | 1,9 MB | Efeitos em MIDI. Opcional. |
| `audio/amostras/` | 99 | 2,7 MB | Instrumentos originais em WAV, com ponto de loop. |
| `audio/FF7_PSX.sf2` | 1 | 2,6 MB | SoundFont com esses instrumentos, para tocar os MIDIs. |

### Imagens

Todas em PNG, com transparência onde o jogo a usa. Em `cenarios/`, as áreas vazias são pretas.

| Pasta | Arquivos | Conteúdo |
|---|---:|---|
| `imagens/cenarios/` | 703 | Cenários pré-renderizados completos. |
| `imagens/cenarios_camadas/` | 5.535 | Os mesmos cenários separados por camada e estado de animação, uma pasta por cenário. |
| `imagens/cenarios_de_batalha/` | 589 | Texturas dos cenários de batalha. |
| `imagens/inimigos_e_personagens/` | 226 | Texturas de inimigos e personagens em batalha. |
| `imagens/magias/` | 1.131 | Texturas de magias, invocações e efeitos visuais. |
| `imagens/batalha/` | 14 | Texturas gerais de batalha. |
| `imagens/modelos_de_campo/` | 102 | Texturas dos modelos vistos nos cenários. |
| `imagens/mapa_mundi/` | 282 | Texturas do mapa-múndi. |
| `imagens/minigames/` | 141 | Gráficos dos minigames. |
| `imagens/menu/` | 65 | Retratos, fontes, ícones e janelas. |
| `imagens/telas/` | 217 | Abertura, créditos, game over e outras telas. |

### Modelos 3D

| Pasta | Arquivos | Conteúdo |
|---|---:|---|
| `modelos_3d/` | 1.641 modelos | Personagens, inimigos, armas, cenários de batalha, objetos, invocações, magias, mapa-múndi e minigames em GLB. Veja o [README](modelos_3d/README.md) e o [catálogo](modelos_3d/catalogo.html), que abre cada modelo em 3D no navegador. |

## Como ler os nomes

| Padrão | Significado |
|---|---|
| `06_fanfare.flac` | Número e nome interno da música. O título está na tag do arquivo. |
| `_v1`, `_v2` | O disco traz duas versões da mesma música. |
| `efeito_123` | Número interno do efeito. O disco não traz nomes. |
| `_t00`, `_t01` | Número da textura dentro do arquivo original. |
| `_pal00`, `_pal01` | A mesma textura com outra paleta de cores. |
| `_gz0` | Número do bloco compactado dentro do arquivo original. |
| `camada1`, `camada2` | Camada do cenário. |
| `param01_estado002` | Parte animada ou alternável do cenário e seu estado. |

## Músicas e efeitos: como foram gerados

No disco, músicas e efeitos **não são gravações**: são sequências de notas mais um banco
de instrumentos. Os FLAC e WAV foram gerados por um sintetizador que imita o chip de som
do PSX, com os instrumentos originais.

- O resultado busca se aproximar do console, mas não é uma cópia exata e não foi comparado
  com um console real.
- A afinação bateu em 54 dos 58 instrumentos que puderam ser testados.
- Músicas em loop tocam o trecho repetido pelo menos duas vezes e terminam em fade.
- Efeitos sem fim são cortados em até 10 segundos, com fade.

O áudio dos filmes (`filmes_xa/`) é diferente: esse é gravação original, só decodificada.

## MIDI

Os MIDIs servem para editar, fazer arranjos ou estudar as notas. Para ouvir, prefira os FLAC.

**Por que soam diferentes:** o MIDI guarda só as notas e o número de cada instrumento. Os
números são os do FF7, não os do padrão General MIDI. Em um tocador comum, a melodia sai
certa, mas com instrumentos trocados.

**Para usar os instrumentos do jogo:** abra o MIDI em um programa que aceite SoundFont
(MuseScore ou FluidSynth, por exemplo) e carregue `audio/FF7_PSX.sf2`. A estrutura do
SoundFont foi conferida, mas ele ainda não foi testado tocando os MIDIs.

Os arquivos `01_nothing_v1.mid` e `01_nothing_v2.mid` são silêncio, como no jogo.

**O que pode ser apagado:** `musica_midi/`, `efeitos_midi/`, `amostras/` e `FF7_PSX.sf2`
são independentes. Removê-los não afeta os FLAC nem os WAV de efeitos.

## Limitações conhecidas

- **Modelos 3D:** faltam as tropas do Forte Condor. As demais limitações estão no [README dos modelos](modelos_3d/README.md#limitações).
- **Inimigos sem imagem:** a maioria é feita só de polígonos coloridos, sem textura.
- **Mapa-múndi:** as texturas do fundo do mar e da Grande Geleira estão só nos modelos 3D, não em PNG.
- **Músicas 16, 18 e 98** não foram encontradas neste disco.
- **`SMK.mp4`:** a velocidade (18,75 quadros/s) foi deduzida da estrutura do arquivo.
- **Texturas repetidas** em `modelos_de_campo/` foram salvas uma única vez.
- **Conferência:** todos os FLAC e WAV de músicas e efeitos passaram por checagem automática
  (nenhum mudo ou estourado). Imagens e vídeos foram conferidos visualmente por amostragem.

## Scripts

A pasta [scripts/](scripts/README.md) tem os programas que geraram as imagens, os vídeos, o áudio, os modelos 3D e o `ARQUIVOS_ORIGINAIS.md`.

## Arquivos de origem

A classificação de cada arquivo da pasta `original/` está em [ARQUIVOS_ORIGINAIS.md](ARQUIVOS_ORIGINAIS.md).
