# ff7-recomp

Extração dos arquivos de Final Fantasy VII (PSX): imagens, vídeos, áudio e modelos 3D.
O repositório tem só os scripts e a documentação. **Nenhum arquivo do jogo está incluído**: é preciso ter a imagem do CD.

## Como gerar os arquivos do Disco 1

Precisa de Linux ou WSL, com `git`, Python 3 e `gcc`, e de cerca de 4 GB livres.
No Ubuntu ou Debian: `sudo apt install git gcc python3-venv`.

1. Copie a imagem do CD (`.bin`, versão americana SCUS-94163) para a pasta `D1/`.
2. Prepare o Python e gere tudo:

```bash
cd D1/extracted/scripts
python3 -m venv ~/ff7-venv
~/ff7-venv/bin/pip install -r requirements.txt
~/ff7-venv/bin/python gerar_tudo.py
```

No fim, o programa confere cada arquivo gerado com a lista de referência.

## Pastas

| Pasta | Conteúdo |
|---|---|
| `D1/original/` | Arquivos do CD, gerados a partir da imagem. Não versionados. |
| `D1/extracted/` | Arquivos convertidos. Só os `.md` e os scripts são versionados. |
| `D1/extracted/scripts/` | Programas de extração. |

## Documentação

- [O que foi extraído e como](D1/extracted/README.md)
- [Classificação de cada arquivo do CD](D1/extracted/ARQUIVOS_ORIGINAIS.md)
- [Modelos 3D](D1/extracted/modelos_3d/README.md)
- [Scripts](D1/extracted/scripts/README.md)
- [Pendências](PENDENCIAS.md)
