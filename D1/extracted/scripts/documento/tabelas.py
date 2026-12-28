"""Classifica cada arquivo e escreve as tabelas. As descricoes ficam aqui.  Uso interno: tabelas.py ORIGINAL SAIDA.md NOMES.json PASTA_CENARIOS"""
import sys,os,glob,json,hashlib,collections,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from ff7 import *
O,OUT,NOMES,FUNDOS=sys.argv[1:5];J=json.load(open(NOMES));EN,FN=J['E'],J['F']
Q='¹' # descricao deduzida do nome
def D(s):
    r={}
    for l in s.strip().split('\n'):
        k,v=l.split('=',1)
        for x in k.split(','): r[x.strip()]=v.strip()
    return r
MOV=D('''BIKEGET=Fuga do prédio da Shinra: Cloud pega a moto e sai para a rodovia
BISKDEAD=Câmera desce do céu ao entardecer até um desfiladeiro de rocha
BOOGDEMO=Planetário de Bugenhagen: demonstração com cometa e planetas
BOOGDOWN=Planetário de Bugenhagen: plataforma em movimento (nome indica descida)
BOOGSTAR=Planetário de Bugenhagen: sistema solar e explicação do Lifestream
BOOGUP=Planetário de Bugenhagen: plataforma em movimento (nome indica subida)
BRGNVL=Ponte de corda do Monte Nibel se rompendo
CAR_1209=Apresentação de um veículo da Shin-Ra Motor Mobiles
D_ROPEGO=Bondinho na estação inferior do Gold Saucer (partida)
D_ROPEIN=Bondinho na estação inferior do Gold Saucer (chegada)
EARITHDD=Morte de Aerith
FALLPL=Queda da placa do Setor 7, com a fuga pelo cabo
FUNERAL=Cloud deposita Aerith no lago
GOLD1=Chegada ao Gold Saucer
GOLD2=Gold Saucer: vista da montanha-russa e da lua
GOLD3=Gold Saucer: passeio visto pela janela da gôndola
GOLD4=Gold Saucer: vista aérea e estátua dourada
GOLD5=Gold Saucer: balões coloridos
GOLD6=Gold Saucer: hotel fantasma sob nuvens
GOLD7=Gold Saucer: fogos de artifício
GOLD7_2=Gold Saucer: fogos de artifício, vista externa
HIWIND0=Dirigível Highwind em Junon
JAIROFAL=Avião Tiny Bronco cai no mar
JAIROFLY=Avião Tiny Bronco decola em Rocket Town
JENOVA_E=Sephiroth e Jenova no reator de Nibelheim (com legendas em inglês)
JUNAIRD=Plataforma do aeroporto de Junon (nome indica descida)
JUNAIRU=Plataforma do aeroporto de Junon (nome indica subida)
JUNELEGO=Elevador industrial de Junon (nome indica partida)
JUNELEIN=Elevador industrial de Junon (nome indica chegada)
JUNIN_GO=Elevador industrial de Junon, com aviso "Caution" (partida)
JUNIN_IN=Elevador industrial de Junon, com aviso "Caution" (chegada)
JUNON=Vista de Junon e do canhão
MAINPLR=Câmera pela estrutura de sustentação da placa de Midgar
MK8=Explosão e fogo em uma área de Midgar
MKUP=Subida da câmera até o reator Mako
MONITOR=Sala de monitores de vigilância e corredor de elevadores
MTCRL=Trilhos do Monte Corel vistos em túnel de vigas
MTNVL=Vista do Monte Nibel
MTNVL2=Monte Nibel até o reator
NIVLSFS=Sephiroth entre as chamas em Nibelheim
NORTHMK=Explosão do reator nº 1
NVLMK=Interior do reator de Nibelheim (cápsulas)
ONTRAIN=Trem entrando no túnel de Midgar
OPENINGE=Abertura do jogo: estrelas, Aerith e Midgar
PLREXP=Explosão do pilar do Setor 7
RCKTFAIL=Lançamento cancelado do foguete em Rocket Town
SETO=Seto petrificado, ao luar
SMK=Descarga elétrica destrói uma passarela do reator
SOUTHMK=Explosão do reator nº 5
U_ROPEGO=Bondinho na estação superior do Gold Saucer (partida)
U_ROPEIN=Bondinho na estação superior do Gold Saucer (chegada)''')
PORT=D('''BARRE=Barret
BINS=Vincent
CHOCO=Chocobo
CIDO=Cid
CLOUD=Cloud
EARITH=Aerith
KALI=Personagem não confirmado
KETC=Cait Sith
PCEFI=Sephiroth
PCLOUD=Cloud jovem
RED=Red XIII
TIFA=Tifa
YUFI=Yuffie''')
CHG=D('''0=Mulher diante de um avião
1=Aerith na igreja
2=Red XIII ao luar
3=Sephiroth sob luz verde
4=Cloud diante de Midgar
5=Cait Sith no Gold Saucer
6=Barret e um avião, com foguete ao fundo
7=Vincent sob relâmpagos
8=Yuffie ao pôr do sol''')
CHG['0']='Personagem diante de uma aeronave';CHG['6']='Personagem sentado sobre uma aeronave, foguete ao fundo'
MNU=D('''BGINMENU=Tela inicial (novo jogo ou continuar)
CHNGMENU=Troca de disco ou de grupo
CNFGMENU=Tela de configurações
EQIPMENU=Tela de equipamento
FORMMENU=Tela de formação do grupo
ITEMMENU=Tela de itens
LIMTMENU=Tela de Limit Break
MGICMENU=Tela de magias
NAMEMENU=Tela de escolha de nome dos personagens
PATYMENU=Tela de seleção do grupo
SAVEMENU=Tela de salvar e carregar
SHOPMENU=Tela de loja
STATMENU=Tela de status''')
MAG=D('''AEROGA=Aero3 (vento)
ALEX=Invocação Alexander
ALTEMA=Ultima
BARRIER=Barrier
BERSERK=Berserk
BIO,BIORA=Bio (veneno)
BIOGA1,BIOGA2=Bio3 (veneno)
BRIZAD=Ice (gelo)
BRIZARA=Ice2 (gelo)
BRIZAG,BRIZAG2=Ice3 (gelo)
BREAK=Break (terra)
CHOCO0=Invocação Choco/Mog
COMET=Comet
COMETEO=Comet2
CONF=Confu (confusão)
DEATH=Death (morte)
DEBARIA=DeBarrier
DEJON=Remoção do inimigo (Exit)
DIA,DIA1,DIA2=Magia ou ataque de luz
ESCAPE=Escape
ESNA=Esuna
FAIGA,FAIGA2=Fire3 (fogo)
FAIRA=Fire2 (fogo)
FIRE=Fire (fogo)
FLAME=Ataque de chamas
FREEZE=Freeze (gelo)
FROG=Transformação em sapo
KAERU=Ataque relacionado a sapo
FULLCARE=FullCure
GRAVIDE=Demi (gravidade)
GRAVIRA=Demi2 (gravidade)
GRAVIGA1,GRAVIGA2=Demi3 (gravidade)
GRENADE=Ataque de granada
HADES=Invocação Hades
IFLEET=Invocação Ifrit
KNIGHTS=Invocação Knights of the Round
KUJATA=Invocação Kjata
LAMU=Invocação Ramuh
RIVA=Invocação Leviathan
SIVA=Invocação Shiva
TITAN=Invocação Titan
TUPON=Invocação Typoon
PHOENIX=Invocação Phoenix
ODIN1,ODIN2=Invocação Odin
VAHAMUT=Invocação Bahamut
VAHAMUT0=Invocação Bahamut ZERO
VAHAMUT2=Invocação Neo Bahamut
MABARIA=MBarrier
MINIMAM=Mini
QUEIK=Quake (terra)
QUEIR=Quake2 (terra)
QUEIG=Quake3 (terra)
RAISE=Life (ressurreição)
REFREC=Reflect
RESIST=Resist
SHIELD=Shield
SLOW=Slow
STOP=Stop
THUNDER,THUNDER2=Ataque de raio
THUNDERA=Bolt2 (raio)
THUNDG1,THUNDG2=Bolt3 (raio)
TORNADO=Tornado
WALL=Wall
LASER,LASER2,WLASER=Ataque de laser
BEAM,S_BEAM,MGBEAM=Ataque de feixe
MISSILE,RMISSILE=Ataque de mísseis
NAPALM=Ataque de napalm
DYNAMITE=Dinamite
ROCKET=Ataque de foguete
CATASTRO=Limit Break Catastrophe (Barret)
CLIMB=Limit Break Climhazzard (Cloud)
BLAVER=Limit Break Braver (Cloud)
COSMO=Limit Break Cosmo Memory (Red XIII)
HMOON=Limit Break Howling Moon (Red XIII)
SDUST=Limit Break Stardust Ray (Red XIII)
SLDFANG=Limit Break Sled Fang (Red XIII)
HIWIND=Limit Break Highwind (Cid)
GOSPEL=Limit Break Great Gospel (Aerith)
SATAN=Limit Break Satan Slam (Vincent)
BLASTER,ATOMIC,QUASAR=Ataque de energia
TOYBOX=Limit Break Toy Box (Cait Sith)
BOOST=Limit Break Boost Jump (Cid)
MEIKYO=Limit Break Clear Tranquil (Yuffie)
BUSHIN2=Limit Break Doom of the Living (Yuffie)
LASBOSS,LASBOSS2=Ataque do chefe final
SUNA=Ataque de areia
MIZU,MIZUFUKI=Ataque de água
OTSUNAMI=Ataque de onda gigante
KAEN,KAEN2=Ataque de labaredas
DOKUEKI,DOKUFUKI=Ataque de veneno
GAS=Ataque de gás
TAIL=Ataque com a cauda
FUBUKI=Ataque de nevasca
NADARE=Ataque de avalanche
TSURARA=Ataque de pingentes de gelo
JIBAKU1,JIBAKU2=Autodestruição
HARI1000=1000 Needles (mil agulhas)
PUNCH=Ataque de soco
SENNKOKU=Sentença de morte
SEKIKA=Petrificação
WPBA=Efeito das armas de Barret
WPBI=Efeito das armas de Vincent
WPCU=Efeito das armas de Cloud
WPEA=Efeito das armas de Aerith
WPKE=Efeito das armas de Cait Sith
WPSI=Efeito das armas de Cid
WPYU=Efeito das armas de Yuffie''')
MAGL=[(r'KNIGHT(\d+)','modelo do cavaleiro nº {} da invocação Knights of the Round'),(r'VAHA','modelo usado em uma invocação Bahamut'),(r'ODIN','modelo da invocação Odin'),(r'ALEX','modelo da invocação Alexander'),(r'KUJATA','modelo da invocação Kjata'),(r'TUPON','modelo da invocação Typoon'),(r'TIFATIFA','modelo ligado a Tifa'),(r'LASTBOSS','modelo ligado ao chefe final')]
BLK=D('''ANCNT=Capital Esquecida
ASTAGE_B=Gold Saucer, Event Square
BLACKBG=de tela preta (transição, evento ou teste)
WHITEBG,WHITE=de tela branca (transição ou evento)
BLIN62=Prédio da Shinra, 62º andar
BLIN66=Prédio da Shinra, 66º andar
BLIN67=Prédio da Shinra, 67º andar
BLIN68=Prédio da Shinra, 68º andar
BLIN69=Prédio da Shinra, 69º andar
BUGIN3=Observatório de Bugenhagen
CLSIN2=Gold Saucer, arena
CONVIL=Fort Condor
COREL=Corel
DESERT=Deserto de Corel
EALIN,EALS=Casa de Aerith
FSHIP=Dirigível Highwind
GLD=Gold Saucer
HYOU=Grande Geleira
HYOUMAP=Mapa da Grande Geleira
ITHILL,ITOWN=Mideel
JAILIN=Prisão de Corel
JUN=Junon
KURO=Templo dos Anciões
LAS4=Cratera do Norte, fundo
LIFE=Lifestream
LOSIN,LOSLAKE=Capital Esquecida
MD8=Midgar, Setor 8
MDS7=Midgar, Setor 7
MIDGAL=Midgar
MTCRL=Monte Corel
NIV=Nibelheim
ONNA=Honey Bee Inn
PILLAR=Midgar, pilar do Setor 7
RCKT=Rocket Town
SHPIN=Navio cargueiro
SININB=Mansão Shinra, porão
SOUTHMK,SMKIN=Reator nº 5
SUBIN=Submarino
STARTMAP=inicial de teste
TRNAD=Whirlwind Maze
UJUNON=Junon inferior
UTA=Wutai
YUFY=Eventos de Yuffie
DUMMY=de teste, vazio
FR_E=Fazenda de chocobos
M_ENDO=de evento
Q_=Submarino/avião Gelnika''')
LOC=D('''HILL,HILL2=de uma colina
LASTMAP=da batalha final
MOGU_1=do jogo do Mog (Gold Saucer)
SEA=de mar
SKY=de céu
TRACKIN,TRACKIN2=do interior de um caminhão
ZTRUCK=de um caminhão''')
BLK['Q_']='Avião Gelnika'
OV={'NVMKIN23':'Nibel Reactor(Int.)','CANON_2':'Mako Cannon'}
BCX=D('''BALLET=Barret
CID=Cid
CLOUD=Cloud
EARITH=Aerith
KETCY=Cait Sith
RED=Red XIII
TIFA=Tifa
VINCENT=Vincent
YUFI=Yuffie''')
CH=D('''BARRETT,BARRETT2,BARRETT3,BARRETT4=Barret
CHAOS=Chaos (transformação de Vincent)
CID=Cid
CLOUD=Cloud
DEATHGIG=Death Gigas (transformação de Vincent)
EARITH=Aerith
GALL=Galian Beast (transformação de Vincent)
HELLMASK=Hellmasker (transformação de Vincent)
HICLOUD=Cloud em alta resolução
KETCY=Cait Sith
RED13=Red XIII
SEFIROS=Sephiroth
TIFA=Tifa
VINSENT,VINSENT2,VINSENT3=Vincent
YUFI=Yuffie
SEFFECT=Modelo ligado a Sephiroth ou a efeito''')
X=lambda c,f,d:(c,f,d)
FIX={
'SYSTEM.CNF':X('Configuração','Texto','Arquivo de partida do console: indica o executável a carregar'),
'SCUS_941.63':X('Programa','Executável PSX (PS-X EXE)','Executável principal do jogo; inclui o driver de som AKAO'),
'BATTLE/BATINI.X':X('Programa','Código MIPS, GZIP','Inicialização da batalha'+Q),
'BATTLE/BATRES.X':X('Programa','Código MIPS, GZIP','Resultado e fim da batalha'+Q),
'BATTLE/BATTLE.X':X('Programa','Código MIPS, GZIP','Módulo principal do sistema de batalha'),
'BATTLE/BROM.X':X('Programa','Código MIPS, GZIP','Módulo auxiliar da batalha; função exata não identificada'),
'BATTLE/CO.BIN':X('Imagem','Blocos GZIP (textura e dados)','Texturas gerais de batalha, com 14 paletas'),
'BATTLE/SCENE.BIN':X('Dados','256 blocos GZIP','Formações de batalha: atributos, nomes, ataques e IA dos inimigos'),
'BATTLE/TITLE.BIN':X('Imagem','Imagem, GZIP','Tela de título com o logotipo Final Fantasy VII'),
'INIT/KERNEL.BIN':X('Dados','27 seções GZIP','Dados centrais: comandos, ataques, itens, armas, armaduras, acessórios, matérias e seus textos'),
'INIT/WINDOW.BIN':X('Imagem','3 blocos GZIP (TIM)','Fonte de texto, ícones e molduras das janelas'),
'INIT/YAMADA.BIN':X('Dados','Tabela binária','Tabela de setor e tamanho de arquivos no disco'),
'MINT/DISKINFO.CNF':X('Configuração','Texto (Shift-JIS)','Identifica o disco (DISK0001) e traz um aviso em japonês sobre cuidados com o CD'),
'MINT/MOVIE_ID.BIN':X('Dados','Tabela binária','Tabela de localização dos filmes'+Q),
'STARTUP/SCEAP.LZS':X('Imagem','Imagem 16 bits, LZS','Tela "Sony Computer Entertainment America Presents"'),
'SOUND/EFFECT.ALL':X('Áudio','Sequências AKAO','Partituras dos 721 efeitos sonoros'),
'SOUND/INSTR.ALL':X('Áudio','ADPCM do PSX','Amostras do banco principal de instrumentos'),
'SOUND/INSTR.DAT':X('Dados','Tabela binária','Afinação, volume e loop dos instrumentos do banco principal'),
'SOUND/INSTR2.ALL':X('Áudio','ADPCM do PSX','Amostras do segundo banco, usado em One-Winged Angel'),
'SOUND/INSTR2.DAT':X('Dados','Tabela binária','Afinação, volume e loop dos instrumentos do segundo banco'),
'FIELD/FIELD.BIN':X('Programa','Código MIPS, GZIP','Módulo principal dos cenários (exploração)'),
'FIELD/FIELD.TDB':X('Imagem','Banco de texturas, LZS','Texturas comuns dos modelos de campo, como olhos e bocas'),
'FIELD/ENDING.X':X('Programa','Código MIPS','Módulo que carrega a tela da Sony; o nome indica uso no encerramento'),
'FIELD/DSCHANGE.X':X('Programa','Código MIPS','Troca de disco'+Q),
'MOVIE/FSHIP2.BIN':X('Imagem','45 quadros MDEC','Animação de céu nublado (tons escuros), vista do dirigível'),
'MOVIE/FSHIP2N.BIN':X('Imagem','45 quadros MDEC','Animação de céu nublado (variação de cor), vista do dirigível'),
'MOVIE/OPENMV.BIN':X('Imagem','30 quadros MDEC','Animação azul luminosa usada em telas de abertura'+Q),
'MOVIE/OPENING.BIN':X('Imagem','Pacote de imagens, código e AKAO','Créditos de abertura; inclui a música The Prelude'),
'MOVIE/STAFF.BIN':X('Imagem','Pacote de imagens, dados e AKAO','Créditos finais; inclui músicas do encerramento'),
'MOVIE/STAFF2.BIN':X('Imagem','Pacote de imagens, dados e AKAO','Segunda parte dos créditos finais (listas de nomes); inclui músicas'),
'MOVIE/OVER.LZS':X('Imagem','Imagem, LZS','Tela de Game Over'),
'MOVIE/OVER2.SND':X('Áudio','Sequência AKAO','Música nº 59, Continue (Game Over)'),
'ENEMY6/OVER2.SND':X('Áudio','Sequência AKAO','Música nº 59, Continue (Game Over)'),
'ENEMY6/FAN2.SND':X('Áudio','Sequência AKAO','Música nº 47, Fanfare (vitória)'),
'MINI/ASERI2.SND':X('Áudio','Sequência AKAO','Música nº 71, Hurry Faster!'),
'MINI/SENSUI.SND':X('Áudio','Sequência AKAO','Sequência nº 89, trecho de cerca de 1 segundo do minigame do submarino'),
'MINI/BGM.LZS':X('Áudio','Sequências AKAO, LZS','Silêncio e som de vento (nº 1 e 66) do snowboard'+Q),
'MINI/BGM2.LZS':X('Áudio','Sequências AKAO, LZS','Músicas nº 45 (Electric de Chocobo) e 47 (Fanfare) para minigame'),
'MINI/CDREND.BIN':X('Outro','Texto','Arquivo fictício para teste de tamanho de setor, segundo o próprio texto'),
'MINI/CHOCOBO.BIN':X('Programa','Código MIPS, GZIP','Minigame da corrida de chocobos'),
'MINI/CHOCOBO.DAT':X('Dados','Pacote com blocos LZS','Pistas, modelos, gráficos e 4 músicas da corrida de chocobos'),
'MINI/CONDOR.BIN':X('Programa','Código MIPS, GZIP','Minigame de batalha do Fort Condor'),
'MINI/CONDOR0.LZS':X('Modelo 3D','Pacote binário, LZS','Relevo da encosta do Fort Condor e outros dados, provavelmente os modelos das tropas'),
'MINI/CONDOR1.LZS':X('Imagem','TIM (1ª parte), LZS','Imagem de fundo do Fort Condor; continua em CONDOR2'),
'MINI/CONDOR2.LZS':X('Imagem','TIM (2ª parte), LZS','Continuação da imagem de CONDOR1'),
'MINI/CONDOR3.LZS':X('Imagem','Pacote TIM e AKAO, LZS','Painéis e textos do Fort Condor; inclui a música nº 81'),
'MINI/CONDOR4.LZS':X('Imagem','TIM, LZS','Tela de instruções do minigame do Fort Condor'),
'MINI/HIGHWAY.BIN':X('Programa','Código MIPS, GZIP','Minigame da moto na rodovia'),
'MINI/H_KAWAI.BIN':X('Modelo 3D','Modelos e animações','Cloud, motos, inimigos e caminhonete do minigame da moto'),
'MINI/H_TEX.BIN':X('Imagem','51 TIM','Texturas do minigame da moto'),
'MINI/H_XBIN.BIN':X('Modelo 3D','Pacote binário com AKAO','Peças do cenário e dados do minigame da moto; inclui a música nº 39, Crazy Motorcycle'),
'MINI/JET.BIN':X('Programa','Código MIPS, GZIP','Minigame da montanha-russa (Speed Square)'),
'MINI/TEX.BIN':X('Imagem','10 TIM','Texturas da montanha-russa, com a mira de tiro'),
'MINI/TEXADR.BIN':X('Dados','Tabela de endereços','Endereços das texturas de TEX.BIN'),
'MINI/XBIN2.BIN':X('Modelo 3D','Pacote com AKAO, LZS','Cenário, trilho e objetos da montanha-russa; inclui a música nº 56, Gold Saucer'),
'MINI/XBINADR.BIN':X('Dados','Tabela de endereços','Endereços dos dados de XBIN2.BIN'+Q),
'MINI/DATA.BIN':X('Dados','Binário','Dados de minigame; função não identificada'),
'MINI/SEN003E.TIZ':X('Imagem','TIM, LZS','Painel e instrumentos do minigame do submarino'),
'MINI/SEN013E.TIZ':X('Imagem','TIM, LZS','Letras e quadros de ajuda do minigame do submarino'),
'MINI/SNOBO.BIN':X('Programa','Código MIPS, GZIP','Minigame de snowboard'),
'MINI/SNOBO2.BIN':X('Programa','Código MIPS, GZIP','Minigame de snowboard, segunda versão'),
'MINI/SUBMAR.BIN':X('Programa','Código MIPS, GZIP','Minigame do submarino, com os modelos dos submarinos'),
'MINI/TIM.LZS':X('Imagem','7 TIM, LZS','Texturas do snowboard (árvores, balões)'),
'MINI/TIM2.LZS':X('Imagem','18 TIM, LZS','Texturas do snowboard, segunda versão'),
'MINI/TMD.LZS':X('Modelo 3D','TMD, LZS','Modelos do snowboard'),
'MINI/TMD2.LZS':X('Modelo 3D','TMD, LZS','Modelos do snowboard, segunda versão'),
'WORLD/WORLD.BIN':X('Programa','Código MIPS, GZIP','Módulo principal do mapa-múndi'),
'WORLD/FIELD.TBL':X('Dados','Tabela binária','Pontos de entrada do mapa-múndi para os cenários'),
'WORLD/WM.PRE':X('Dados','Binário, LZS','Dados pré-carregados do mapa-múndi'+Q),
'WORLD/WM1.BOT':X('Outro','Arquivo fictício (2 bytes)','Sem conteúdo útil'),
'WORLD/WM1.MAP':X('Outro','Arquivo fictício (2 bytes)','Sem conteúdo útil'),
'WORLD/WMB.TXZ':X('Imagem','Pacote de texturas e modelos, LZS','Texturas e modelos do mundo submarino'),
'WORLD/WMC.TXZ':X('Imagem','Pacote de texturas e modelos, LZS','Texturas e modelos do mapa da Grande Geleira')}
for i in range(6): FIX[f'MINI/INITDAT{i}.BIN']=X('Dados','Binário (10.240 bytes)',f'Dados iniciais de minigame, conjunto {i}; função não identificada')
WMN={'0':'superfície','2':'mundo submarino','3':'mapa da Grande Geleira'}
songs={int(k):v[1] for k,v in json.load(open(H+'/musicas.json')).items()}
files=sorted(os.path.relpath(os.path.join(r,f),O).replace(os.sep,'/') for r,_,fs in os.walk(O) for f in fs)
files=[f for f in files if f!='iso-files-here.txt']  # marcador do repositorio, nao e do jogo
hs=collections.defaultdict(list);meta={}
for f in files:
    p=O+'/'+f
    if os.path.getsize(p)<3e6:
        d=open(p,'rb').read();hs[hashlib.md5(d).digest()].append(f);meta[f]=(d,)
same={f:v for v in hs.values() if len(v)>1 for f in v}
hasbg={os.path.basename(f)[:-4] for f in glob.glob(FUNDOS+'/*.png')}
def place(k):
    if re.fullmatch(r'WM\d+',k): return 'ligação com o mapa-múndi',''
    n=OV.get(k) or (FN.get(k) or [''])[0]
    if not k.startswith(('BLACKBG','WHITEBG')) and n and not re.fullmatch(r'\?+|\d+',n): return n,''
    if k in LOC: return LOC[k],Q
    b=[x for x in BLK if k.startswith(x)]
    if b: return BLK[max(b,key=len)],Q
    return '(local não identificado)',''
def song(d):
    b=lzs(d);p=-1;r=[]
    while (p:=b.find(b'AKAO',p+1))>=0:
        if p+20<len(b) and b[p+10]==0x96:
            i=u16(b,p+4)
            if 1<i<100 and i not in r: r.append(i)
    return r
def row(f):
    if f in FIX: return FIX[f]
    di,_,b=f.rpartition('/');s,_,e=b.rpartition('.');d=meta.get(f,(b'',))[0]
    if di=='FIELD':
        if e=='BCX': return 'Modelo 3D','Modelo e animações, LZS',f'Modelo de {BCX[s]} usado nos cenários'
        if len(d)<=2048 and not is_lzs(d): return 'Outro','Arquivo fictício (2.048 bytes)','Sem conteúdo útil; '+('reservado à ligação com o mapa-múndi' if re.fullmatch(r'WM\d+',s) else f'cenário não usado neste formato')
        n,q=place(s);n=f'"{n}"' if (FN.get(s) or [''])[0]==n and n else n
        if e=='DAT':
            m=song(d);x=('; músicas nº ' if len(m)>1 else '; música nº ')+', '.join(map(str,m)) if m else ''
            return 'Script e dados','DAT (script, textos, colisão, câmera), LZS',f'Eventos e textos do cenário {n}{q}{x}'+('' if s in hasbg else '; sem imagem de fundo')
        if e=='MIM': return 'Imagem','MIM (paletas e blocos), LZS',f'Imagens de fundo do cenário {n}{q}'+('' if s in hasbg else ' (sem fundo montável)')
        if len(lzs(d))<600: return 'Modelo 3D','BSX, LZS',f'Pacote de modelos quase vazio do cenário {n}{q}'
        return 'Modelo 3D','BSX (modelos e animações), LZS',f'Personagens e objetos do cenário {n}{q}'
    if di.startswith('ENEMY'):
        t=' Tem textura TIM.' if tims(lzs(d)) else ''
        if s in CH: return 'Modelo 3D','Modelo e animações de batalha, LZS',(CH[s] if s=='SEFFECT' else CH[s]+' em batalha'+(', variação' if s[-1] in '234' and s!='RED13' else ''))+(Q if s in('SEFFECT','HICLOUD') else '')+'.'+t
        i=int(s[5:])
        if len(d)<1000: return 'Outro','LZS (conteúdo mínimo)','Sem modelo útil; número reservado'+(' aos personagens do grupo' if i<10 else '')
        n=[x.replace('~c1','•') for x in EN.get(str(i),[]) if x and x[0]!='~']
        if n: return 'Modelo 3D','Modelo e animações de batalha, LZS',f'Inimigo: {n[0].rstrip(".")}.{t}'
        for o in same.get(f,[]):
            m=re.search(r'ENEMY(\d+)\.',o)
            if m and any(EN.get(str(int(m[1])),[])): return 'Modelo 3D','Modelo e animações de batalha, LZS',f'Mesmo modelo de {EN[str(int(m[1]))][0]}.{t}'
        return 'Modelo 3D','Modelo e animações de batalha, LZS',('Aparece nas batalhas, mas sem nome no jogo.' if str(i) in EN else 'Não aparece nas formações de SCENE.BIN; inimigo não identificado.')+t
    if di.startswith('STAGE'):
        if s[:3]=='CAM': return 'Dados','Binário, LZS',f'Movimentos de câmera das batalhas, conjunto {s[-1]}'
        if len(d)<1000: return 'Outro','Cenário mínimo, LZS',f'Cenário de batalha nº {s[5:]}, praticamente vazio'
        return 'Modelo 3D','Modelo com texturas TIM, LZS',f'Cenário de batalha nº {s[5:]}'
    if di=='MAGIC':
        if e=='LZS':
            for r,t in MAGL:
                m=re.match(r,s)
                if m: t=t.format(*m.groups());return 'Modelo 3D','Modelo e animações, LZS',t[0].upper()+t[1:]+Q
        t=tims(d);fm='Código MIPS e textura TIM' if t else 'Código e dados, sem textura TIM'
        return 'Efeito visual',fm,(MAG[s]+Q if s in MAG else 'Animação de magia ou ataque; qual, não identificado')
    if di=='MENU':
        if e=='TIM': return 'Imagem','TIM',('Imagem provisória com texto em japonês, no lugar de um retrato' if s=='KALI' else 'Retrato: '+PORT[s])
        return 'Programa','Código MIPS'+(' e TIM' if tims(d) else ''),MNU[s]+(Q if s=='CHNGMENU' else '')
    if di=='MOVIE':
        if s.startswith('CHANGE'): return 'Imagem','Imagem 16 bits, LZS','Ilustração da troca de disco: '+CHG[s[-1]]
        if s.startswith('DISK'): return 'Imagem','Imagem 16 bits, LZS',f'Aviso "Please insert DISC {s[-1]}"'
        if s in MOV: return 'Vídeo','STR (MDEC)'+(' com áudio XA' if e=='MOV' else ', sem áudio'),MOV[s]
        if s=='NULL1MIN':
            z=not open(O+'/'+f,'rb').read().strip(b'\0');return 'Outro','Bytes zerados' if z else 'Binário','Preenchimento sem conteúdo; o nome indica 1 minuto nulo'
    if di=='WORLD':
        k=s[2];w=WMN.get(k,'variação '+k)
        if e=='TXZ': return 'Imagem','Pacote de texturas, dados e AKAO, LZS',f'Texturas, dados e músicas do mapa-múndi, variação {k}'+(' (versão reduzida)' if s.endswith('S') else '')
        if e=='MAP': return 'Modelo 3D','Malha do terreno, blocos LZS',f'Terreno do mapa-múndi: {w}'
        if e=='BOT': return 'Modelo 3D','Malha do terreno, blocos LZS',f'Terreno do mapa-múndi em outra organização de blocos: {w}'
        if e=='EV': return 'Script e dados','Script de eventos',f'Eventos do mapa-múndi: {w if k in WMN else "conjunto "+k}'
        if e=='BSZ': return 'Modelo 3D','Modelos, LZS',f'Personagens e veículos do mapa-múndi: {w if k in WMN else "conjunto "+k}'
    raise SystemExit('sem regra '+f)
R=[]
for f in files:
    c,fm,ds=row(f);v=same.get(f)
    if v and c!='Outro':
        o=[x for x in v if x!=f];ds=ds.rstrip('.')+f'. Idêntico a `{o[0]}`'+(f' e mais {len(o)-1}' if len(o)>1 else '')
    R.append((f,c,fm,ds.rstrip('.').replace('|','/')))
G=collections.OrderedDict()
for r in R: G.setdefault(r[0].split('/')[0] if '/' in r[0] else 'Raiz',[]).append(r)
W={'Raiz':'Arquivos de partida','BATTLE':'Sistema de batalha','ENEMY1':'Modelos de inimigos 0 a 59','ENEMY2':'Modelos de inimigos 60 a 119','ENEMY3':'Modelos de inimigos 120 a 179','ENEMY4':'Modelos de inimigos 180 a 239','ENEMY5':'Modelos de inimigos 240 a 299','ENEMY6':'Inimigos 300 a 369 e personagens do grupo','FIELD':'Cenários de exploração','INIT':'Dados centrais e fonte','MAGIC':'Magias, invocações e ataques','MENU':'Menus e retratos','MINI':'Minigames','MINT':'Identificação do disco','MOVIE':'Filmes e telas','SOUND':'Instrumentos e efeitos sonoros','STAGE1':'Cenários de batalha 0 a 49','STAGE2':'Cenários de batalha 50 a 89','STARTUP':'Tela inicial da Sony','WORLD':'Mapa-múndi'}
C=collections.Counter(r[1] for r in R);n=lambda x:f'{x:,}'.replace(',','.')
o=['# Arquivos originais do Final Fantasy VII (PSX) – Disco 1','',f'Classificação dos {n(len(R))} arquivos da pasta `original/`. Para o que foi extraído deles, veja o [README](README.md).','','## Como ler','',
'- **Formato:** "LZS" e "GZIP" são compactações; o restante indica o tipo de conteúdo.',
'- **¹** marca descrições deduzidas do nome do arquivo, sem confirmação no conteúdo.',
'- **Nomes de inimigos** vêm de `BATTLE/SCENE.BIN`, e os **nomes de cenários entre aspas** vêm dos textos do próprio arquivo, em inglês e com a grafia do jogo.',
'- **Músicas nº** é o número usado em `audio/musica/`.','- Onde o conteúdo não foi reconhecido, a descrição diz "não identificado".','','## Resumo por categoria','','| Categoria | Arquivos |','|---|---:|']
o+=[f'| {k} | {n(v)} |' for k,v in C.most_common()]+[f'| **Total** | **{n(len(R))}** |','','## Resumo por pasta','','| Pasta | Conteúdo | Arquivos |','|---|---|---:|']
o+=[f'| [{k}](#{k.lower()}) | {W[k]} | {n(len(v))} |' for k,v in G.items()]
o+=['','A categoria indica o conteúdo principal. Muitos arquivos misturam tipos: os `.DAT` de `FIELD`, por exemplo, também guardam músicas.']
for k,v in G.items():
    o+=['',f'## {k}','',W[k]+'.','','| Arquivo | Categoria | Formato | Descrição |','|---|---|---|---|']+[f'| `{a}` | {b} | {c} | {d} |' for a,b,c,d in v]
open(OUT,'w').write('\n'.join(o)+'\n')
