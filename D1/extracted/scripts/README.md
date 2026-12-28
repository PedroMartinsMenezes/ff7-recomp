# Scripts de extração

Programas que geraram as imagens, os vídeos, o áudio, os modelos 3D e o `ARQUIVOS_ORIGINAIS.md` a partir da pasta `original/`.
A própria pasta `original/` também pode ser gerada, a partir da imagem do CD.

| Pasta | O que gera |
|---|---|
| `iso/` | A pasta `original/`, a partir da imagem do CD (`.bin`). |
| `imagens/` | Tudo o que está em `extracted/imagens/`. |
| `video/` | Os filmes em MP4 e a trilha original em WAV. |
| `audio/` | Músicas, efeitos, MIDI, amostras e SoundFont. |
| `modelos_3d/` | Os modelos em GLB, as prévias, o catálogo e as cópias para vê-los em 3D. |
| `documento/` | O `ARQUIVOS_ORIGINAIS.md`. |

## Preparação

Precisa de Linux ou WSL, com Python 3 e `gcc`. No Ubuntu ou Debian: `sudo apt install gcc python3-venv`.

Uma vez só, a partir da pasta `scripts/`:

```bash
python3 -m venv ~/ff7-venv
~/ff7-venv/bin/pip install -r requirements.txt
```

O `imageio-ffmpeg` traz o `ffmpeg`. Para usar outro, informe com `FFMPEG=/caminho/ffmpeg` antes do comando.

As versões em `requirements.txt` são fixas. Com outras, as imagens e os vídeos continuam corretos, mas os arquivos podem não sair idênticos byte a byte.

## Gerar tudo

Deixe a imagem do CD (`.bin`) na pasta acima de `extracted/` e rode, a partir da pasta `scripts/`:

```bash
~/ff7-venv/bin/python gerar_tudo.py
```

- Também aceita o caminho da imagem: `gerar_tudo.py "/caminho/Final Fantasy VII (Disc 1).bin"`.
- Extrai a imagem para `original/`, gera `extracted/` e confere cada arquivo com `manifesto.sha256`.
- Precisa de cerca de 4 GB livres, além da imagem.
- O que já existe é mantido. Se for interrompido, rode de novo: as etapas concluídas são puladas.
- Para só conferir os arquivos, use `conferir.py`.

Depois de um `git pull` que mude os scripts, os arquivos já gerados não são refeitos sozinhos. Apague a pasta da parte que mudou e rode o `gerar_tudo.py` de novo. Exemplo com os modelos 3D, a partir da raiz do repositório:

```bash
rm -r D1/extracted/modelos_3d
git restore D1/extracted/modelos_3d    # traz de volta o README.md da pasta
```

A imagem usada é a versão americana (SCUS-94163), com SHA-256
`385d416b651f8ab2a9dee78718e6dd7ae5d83af37507395b990c4d7923d9e5bd`.

## Gerar uma parte

A partir da pasta `scripts/`. A pasta de saída precisa estar vazia, para nada ser sobrescrito.

```bash
~/ff7-venv/bin/python imagens/gerar.py    /caminho/saida_imagens
~/ff7-venv/bin/python video/gerar.py      /caminho/saida_video
~/ff7-venv/bin/python audio/gerar.py      /caminho/saida_audio
~/ff7-venv/bin/python modelos_3d/gerar.py /caminho/saida_modelos
~/ff7-venv/bin/python documento/gerar.py  /caminho/novo_documento.md
```

Para gerar só uma parte:

```bash
~/ff7-venv/bin/python video/gerar.py saida OPENINGE FALLPL     # só esses filmes
~/ff7-venv/bin/python audio/gerar.py saida --musicas 6,8       # só essas músicas
~/ff7-venv/bin/python audio/gerar.py saida --efeitos 0:50      # só os efeitos 0 a 49
```

- O documento usa as imagens de `extracted/imagens/cenarios/` para saber quais cenários têm fundo. Se elas estiverem em outro lugar, informe a pasta depois do nome do documento.
- O áudio é o mais demorado e ocupa cerca de 2,1 GB.
- Se `original/` estiver em outro lugar, informe com `FF7_ORIGINAL=/caminho/original` antes do comando.

## Prévias dos modelos 3D

A partir da pasta `scripts/modelos_3d/`:

```bash
# todos os inimigos, 800 x 800, fundo transparente
~/ff7-venv/bin/python previas.py ../../modelos_3d/inimigos -o fotos --tamanho 800 --transparente

# um modelo em outra pose e outro ângulo
~/ff7-venv/bin/python previas.py ../../modelos_3d/personagens_batalha/CLOUD.glb -o fotos --animacao anim_02 --quadro 10 --giro 60
```

| Opção | Efeito | Padrão |
|---|---|---|
| `-o` | Pasta das imagens (obrigatória). Imagens de mesmo nome são substituídas. | |
| `--tamanho` | Lado da imagem, em pixels. | 320 |
| `--giro` | Rotação horizontal, em graus. | 25 |
| `--inclinacao` | Quanto a câmera olha de cima, em graus. | 8 |
| `--fundo` | Cor hexadecimal. | `5a6473` |
| `--transparente` | Fundo transparente. | |
| `--animacao`, `--quadro` | Nome ou número da animação e o quadro. | primeira, 0 |
| `--sem-ceu` | Oculta o céu e o chão gigantes das arenas. | |

Para repetir o visual do catálogo: arenas com `--giro 20 --inclinacao 28 --sem-ceu` e armas com `--giro 65`.

## Arquivos

Comuns: `caminhos.py` (localização das pastas e dos programas auxiliares), `ff7.py` e `lzs.c` (descompactação e leitura de texturas).
Cada pasta tem a cópia do que precisa e funciona sozinha.

### imagens

| Arquivo | Função |
|---|---|
| `gerar.py` | Executa os dois programas abaixo. |
| `cenarios.py` | Cenários completos e suas camadas. |
| `texturas.py` | Todas as demais imagens. |
| `img.py` | Conversão de cores e gravação em PNG. |

### video

| Arquivo | Função |
|---|---|
| `gerar.py` | Remonta os filmes e converte para MP4 e WAV. |

### audio

| Arquivo | Função |
|---|---|
| `gerar.py` | Executa todas as etapas. |
| `snd.py` | Lê instrumentos e partituras; grava amostras, SoundFont e MIDI. |
| `synth.py` | Sintetizador que imita o chip de som do PlayStation; grava FLAC e WAV. |
| `verificar.py` | Procura áudio mudo ou estourado. |
| `musicas.json` | Nomes e títulos das músicas, do projeto [ff7-decomp](https://github.com/Xeeynamo/ff7-decomp). |

### modelos_3d

| Arquivo | Função |
|---|---|
| `gerar.py` | Executa todas as etapas. |
| `previas.py` | Gera imagens com as opções acima. |
| `indexar.py` | Lista os modelos dos cenários. |
| `converter.py` | Converte tudo para GLB e faz as prévias. |
| `extras.py` | Gera as pastas de invocações, magias, mapa-múndi e minigames. |
| `magias.py`, `mundo.py`, `minigames.py` | Leitura desses modelos. |
| `catalogo.py` | Monta o `catalogo.html`. |
| `visualizar.py` | Prepara os modelos para o catálogo abri-los no Babylon.js Sandbox. |
| `verificar.py` | Confere a estrutura dos GLB. |
| `bm.py`, `batalha.py` | Leitura e conversão dos modelos e arenas de batalha. |
| `fm.py`, `campo.py` | Leitura e conversão dos modelos dos cenários. |
| `glb.py` | Gravação do formato GLB. |
| `rend.py`, `ras.c` | Renderizador das prévias. |
| `names.json` | Nomes dos inimigos e cenários, lidos do jogo. |

### documento

| Arquivo | Função |
|---|---|
| `gerar.py` | Executa todas as etapas. |
| `nomes.py` | Lê do jogo os nomes dos inimigos e dos cenários. |
| `tabelas.py` | Classifica cada arquivo. **As descrições em português ficam aqui**, para quem quiser corrigi-las. |
| `secoes.py` | Torna as seções colapsáveis. |
| `subsecoes.py` | Divide a seção FIELD pelos prefixos dos nomes. |
| `musicas.json` | Títulos das músicas. |
