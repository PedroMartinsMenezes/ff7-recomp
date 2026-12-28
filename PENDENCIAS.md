# Pendências

Situação em 27/12/2026. Marque com `[x]` o que for concluído.

## O que ainda não foi testado

- [ ] **Geração completa em um clone com a versão atual.** O processo inteiro foi testado antes de incluir a visualização 3D do catálogo. Depois disso, só a etapa dos modelos, que foi a que mudou, foi testada de novo.
- [ ] **Modelos no Blender.** Uma amostra foi aberta só no Babylon.js Sandbox.
- [ ] **Catálogo no Firefox.** A visualização 3D foi testada no Chrome e no Edge. O Firefox pode ter um limite menor para o tamanho do endereço.
- [ ] **MIDI com o SoundFont `FF7_PSX.sf2`.** A estrutura do arquivo foi conferida, mas ele não foi testado tocando os MIDIs.
- [ ] **Nomes dos modelos do mapa-múndi e dos minigames.** Foram dados pela aparência. O das rochas submersas (`33`) é o menos certo.

## O que ficou de fora da extração

- [x] **Modelos 3D** de magias, invocações, mapa-múndi e minigames. Ficaram faltando os itens abaixo.
- [ ] **Unidades do Forte Condor:** o formato dos modelos das tropas não foi decifrado. Do minigame, só saiu o relevo da encosta.
- [ ] **Personagens do snowboard:** Cloud, Tifa e Cid saíram em peças separadas. Falta descobrir como o jogo as une.
- [ ] **Estrada do minigame da moto:** as peças do cenário saíram, mas não a posição de cada uma ao longo do percurso.
- [ ] **Animação dos efeitos de magias:** as peças saíram paradas. O movimento é feito por código do jogo.
- [ ] **Texturas do fundo do mar e da Grande Geleira em PNG:** estão em `WMB.TXZ` e `WMC.TXZ`. Já aparecem nos modelos 3D desses mapas, mas não foram salvas em `imagens/mapa_mundi/`.
- [ ] **Músicas 16, 18 e 98:** não foram encontradas no Disco 1.
- [ ] **Discos 2 e 3.** Os scripts foram feitos e testados só com o Disco 1.
