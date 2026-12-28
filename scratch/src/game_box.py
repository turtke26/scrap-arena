"""段ボールバトラー スクラッチ版。段ボール・タイヤ・銃（100種ずつ）を組み合わせて、自動で1対1で戦う。
部品と会場の絵(box-art.zip)は、ブラウザ版の絵を そのまま写したもの。部品の強さ・100人の相手も同じデータ。"""
from kit import *
H=os.path.dirname(os.path.abspath(__file__))
Z=zipfile.ZipFile(H+'/box-art.zip');M=json.loads(Z.read('meta.json'));PM=M['pics'];BD,TR,GN,LG=M['BD'],M['TR'],M['GN'],M['LG']
for k in PM:
  if k[:2]=='bg' or k=='mat':PM[k][2],PM[k][3]=PM[k][0]/2,PM[k][1]/2
def ph(k):x=PM[k];return (Z.read(k+'.png'),x[2],x[3])
INK='#2b2420';PAPER='#fbf4e3';KRAFT='#d9ae78';RED='#d8432e'
st=lambda c=INK,w=2.5:f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'
big=lambda t,z,c,w=440:pic(w,z*1.6,txt(t,w/2,z*1.15,z,c,INK,ow=z*.22))
bt=lambda t,w,h,c='#ffd23f',z=14,y=0:pic(w,h+4,rect(1.5,4,w-3,h-2,INK,5)+rect(1.5,1.5,w-3,h-4,c,5,st())+txt(t,w/2,h/2+z*.33-1+y,z,INK,None))
GC=[('#e0b880','#a87843'),('#fffaf0','#c9bb9f'),('#d8b088','#7a4d26'),('#d8e0e4','#77838a'),('#ffe28a','#c08d18')]
pn=lambda x,y,w,h,c=PAPER,r=7:rect(x,y+3,w,h,'#123f35',r,'fill-opacity=".5"')+rect(x,y,w,h,c,r,st())
HELP=[('あそびかた',22),('段ボール・タイヤ・銃を えらんで、自分の マシンを 作ろう。',13),('「バトル！」を おすと、自動で 1対1で 戦う。',13),('勝つと 部品が もらえる。同じ部品が 出たら レベルが 上がる。',13),('コインで 部品を 強くしたり、箱を あけたりできる。',13),('22秒 たつと、両がわから シュレッダーが せまってくる。',13),('近くが得意な銃には 速いタイヤ、遠くが得意な銃には 重い箱が 合うよ。',13),
 ('← → ↑ ↓ 部品をえらぶ　スペース つける　U 強くする',13),('1・2・3 部品のしゅるい　G 銃1と銃2　B バトル　N 箱をあける',13),('戦いの中: スペース 速さ　S 結果まで とばす',13),('クリックだけでも 遊べる。　　スペースで もどる',13)]
def table():
  o=rect(0,0,480,28,'#123f35',0,'fill-opacity=".75"')+txt('段ボールバトラー',10,20,16,'#ffd23f',INK,'start')+circ(458,14,8,'#ffd23f',st('#a07800',1.5))
  o+=pn(6,34,168,150,KRAFT)+pn(306,34,168,150,'#e4c49a')+rect(6,34,168,16,'#a87843',6,st())+rect(306,34,168,16,'#7a4d26',6,st())+txt('きみの マシン',90,46,10,'#fff',None)+txt('つぎの 相手',390,46,10,'#fff',None)
  o+=pn(178,34,124,38,'#1c5a4b')
  b=lambda x,y,w,h,t,c,z,yy=0:rect(x,y+3,w,h,INK,5)+rect(x,y,w,h,c,5,st())+txt(t,x+w/2,y+h/2+z*.35+yy,z,INK,None)
  o+=b(178,77,124,34,'バトル！','#ffd23f',21)+b(178,147,124,21,'','#fbf4e3',12)+txt('箱をあける',214,161.5,11,INK,None)+b(178,174,60,19,'あいことば','#fbf4e3',10)+b(242,174,60,19,'あそびかた','#fbf4e3',10)
  o+=pn(6,204,468,46)+rect(0,254,480,106,'#123f35',0,'fill-opacity=".55"')
  o+=poly('12,308 4,317 12,326','#ffd23f',st())+poly('468,308 476,317 468,326','#ffd23f',st())
  return o
FX={'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),'shade':pic(188,20,elli(94,10,92,9,'#000')),
 'bar':pic(188,22,rect(1.5,1.5,185,19,'#5a3a20',4,st())),'clock':pic(40,28,rect(1.5,1.5,37,25,'#1c5a4b',6,st())),'clock2':pic(40,28,rect(1.5,1.5,37,25,RED,6,st())+txt('！',20,21,18,'#fff',None)),
 'skip':bt('とばす S',78,22,PAPER,11),'よーい':big('よーい…',52,'#ffffff'),'ファイト':big('ファイト！',58,'#ffd23f'),'かち':big('かち！',64,'#ffd23f'),'まけ':big('まけ…',64,'#bfe3ee'),'全国':big('全国せいは！',44,'#ffd23f'),'優勝':big('リーグ 優勝！',44,'#ffd23f'),
 'title':card([('段ボールバトラー',44,'#ffd23f'),('スクラッチ版',13,'#fff'),('段ボール・タイヤ・銃を くっつけて、自動で 1対1！',15),('部品300種　相手100人',14)],470),'start':big('スペースキーで はじめる',20,'#ffd23f',300),
 'help':pic(480,360,rect(0,0,480,360,'#1f6655')+pn(8,8,464,340)+''.join(txt(t,240,40+i*30,z,RED if i==0 else INK,None) for i,(t,z) in enumerate(HELP))),
 'table':None,'dot0':pic(10,10,circ(5,5,3.6,'#0f3a30',st('#5fa592',1))),'dot1':pic(10,10,circ(5,5,4,'#ffd23f',st(INK,1))),'dot2':pic(12,12,circ(6,6,4.6,'#fff',st(RED,2))),
 'btend':pic(124,28,rect(1.5,4,121,22,INK,5)+rect(1.5,1.5,121,22,'#f0a0b0',5,st())+txt('終わらない戦い',43,16,10,INK,None)),
 'bton':bt('つける',66,28),'btup':bt('強くする',62,36,'#8fd05a',11,-7),'btup0':bt('強くする',62,36,'#c8c0b0',11,-7),
 'tab':pic(52,20,rect(1,1,50,22,RED,5)),'cell0':pic(42,38,rect(1,1,40,36,'#7a9a90',5,st('#123f35',1.5))),
 'check':pic(14,14,circ(7,7,6,'#3f8f4f',st('#fff',1.5))+path('M4,7 L6.4,9.6 L10.4,4.6','none','stroke="#fff" stroke-width="2" stroke-linecap="round"')),'cursor':pic(48,44,rect(2,2,44,40,'none',7,'stroke="#ffd23f" stroke-width="3.5"')),
 'btnow':bt('すぐ つける（スペース）',170,34,'#ffd23f',13),'btback':bt('工作台へ（Q）',130,34,PAPER,14),'btback2':bt('工作台へ（スペース）',160,34,'#ffd23f',13),'btagain':bt('もう一度（スペース）',160,34,'#ffd23f',13),
 'result':pic(420,250,rect(1.5,1.5,417,247,'#14302a',12,'fill-opacity=".86" stroke="#fbf4e3" stroke-width="2.5"')),
 'nひらり':big('ひらり',24,'#fff',120),'nゴク':big('ゴクゴク！',24,'#fff',160),'nひっくり':big('ひっくり返し！',24,'#ffd23f',220),'nシュレ':big('シュレッダー 作動！',24,'#ff6a5a',300)}
FX['table']=pic(480,360,table())
for i in(1,2,3):FX[f'sp{i}']=bt(f'速さ ×{i}',84,22,'#ffd23f',11)
for i,(a,b) in enumerate(GC):FX[f'cell{i+1}']=pic(42,38,rect(1,1,40,36,a,5,st(b,2)));FX[f'card{i+1}']=pic(144,200,rect(2,5,140,193,INK,8)+rect(2,2,140,193,a,8,st(b,4)))
for c in '0123456789!':
  for k,q in(('w','#ffffff'),('y','#ffd23f')):FX[k+c]=pic(30,36,txt(c,15,26,24,q,INK,ow=6))
art=dict(FX)
for k in PM:
  assert k not in art,k;art[k]=ph(k)
from box_code import *
# ---- データ
r3=lambda v:round(v,3)
kind={'f':1.4,'p':3.6,'s':1.5,'r':1.6,'g':1.05};MUL=[1,1.5,2.2,3.2,4.6]
fx,fy,ico=[],[],[]
gp=[]
for b in BD:
  fx+=b[7][::2];fy+=b[7][1::2];g=b[3];gp+=[g[0],g[1] if len(g)>1 else g[0]]
n=[len(b[7])//2 for b in BD];off=[1+sum(n[:i]) for i in range(20)]
for t in 'btg':
  for i in range(20):
    w,h,cx,cy=PM[f'{t}{i*5+1}'][:4];f=min(37/w,(25 if t!='t' else 27)/h);ico.append((f*100,-(w/2-cx)*f,(h/2-cy)*f))
F_=M['foe']
V={'状態':'title','静か':1,'見本':1,'人数':0,'会場':1,'戦番':1,'勝数':0,'連敗':0,'金':120,'最高':0,'札':1,'カ':1,'銃口':1,'持レ':1,'強値':0,'箱値':90,'こま':0,'終なし':0,'速さ':1,'くじ札':1,'くじ番':1,'もら文':'','もうけ':0,'新記録':0,
 '時':0,'間':0,'終':0,'勝ち':0,'壁':640,'裁':0,'揺':0,'カメx':0,'カメ大':.5,'とばし':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '}
own=[0]*300;own[0]=own[100]=own[200]=1
L={'倍':MUL,'つけ':[1,1,1,1],'持ち':own,'並び':list(range(1,101)),'候補':[1,1,1],'人名':M['RN'],'会場名':[l['n'] for l in LG],'地形':[l['t'] for l in LG],'地色':[l['f'] for l in LG],
 '選b':[1,1],'選t':[1,1],'選g':[1,1,1,1],'選P':[0,1],'選王':[0,0],'選名':['きみ',''],
 '敵b':[f['b']+1 for f in F_],'敵t':[f['t']+1 for f in F_],'敵g1':[f['g'][0]+1 for f in F_],'敵g2':[f['g'][-1]+1 for f in F_],'敵P':[r3(f['P']) for f in F_],'敵名':[f['n'] for f in F_],
 '形命':[b[1] for b in BD],'形重':[b[2] for b in BD],'銃数2':[len(b[3]) for b in BD],'形銃x':[g[0] for g in gp],'形銃y':[g[1] for g in gp],'形輪1':[b[4][0] for b in BD],'形輪2':[b[4][1] for b in BD],'形輪3':[b[4][2] if len(b[4])>2 else -999 for b in BD],'形特':[b[5] or '-' for b in BD],
 '形X':fx,'形Y':fy,'形始':off,'形数':n,'形高':[-min(b[7][1::2]) for b in BD],'形前':[max(b[7][::2]) for b in BD],
 '足r':[t[1] for t in TR],'足速':[t[2] for t in TR],'足命':[t[3] for t in TR],'足特':[t[4] or '-' for t in TR],
 '銃種':[g[1] for g in GN],'銃待':[g[2] for g in GN],'銃威':[g[3] for g in GN],'銃速':[g[4] for g in GN],'銃好':[g[5] for g in GN],'銃届':[g[6] for g in GN],'銃数':[g[7] for g in GN],'銃散':[g[8] for g in GN],'銃力':[r3(g[3]*g[7]/g[2]*kind.get(g[1],1)*(.8 if g[7]==8 else 1)) for g in GN],
 '部名':[x[0] for q in(BD,TR,GN) for x in q],'級名':['茶色の','白い','二重の','鉄ばりの','黄金の','木の','ゴムの','鉄の','銀の','黄金の','手作りの','鉄の','銀の','黄金の','にじの'],'説文':[b[6] for b in BD]+[t[5] for t in TR]+[g[9] for g in GN],
 '図倍':[r3(q[0]) for q in ico],'図x':[r3(q[1]) for q in ico],'図y':[r3(q[2]) for q in ico],'札数':[1,1,1],
 '爆色':['#ffb03a','#ffe27a','#ffffff','#8a7a70','#ff8a3a','#ffd23f'],'弾押名':list('bwilpdnzgsrf'),'弾押':[14,34,40,40,40,40,150,40,7,40,40,3],'音名':['shot','heavy','boom','bigboom','hit','mis','slash','zap','hiss','get','warn'],'音時':[0]*11}
def shade(c):return '#%06x'%sum(int(int(c[1+i*2:3+i*2],16)*.84)<<(16-i*8) for i in range(3))
L['地影']=[shade(l['f']) for l in LG]
for q in '車形 車足 車色 車特 車足特 車向 車速 車体当 車大 車最 車命 車影命 車重 車r 車中 車x 車y 車a 車vx 車vy 車w 車回 車輪数 車輪前 車銃数 車好 車凍 車痺 車燃 車燃力 車毒 車毒力 車時 車光 車上 車急 車噴 車盾 車足待 車特待 車揺 車転 車与 車受 車数x 車数y 車数待 車数会 車死 車済 車噛 車返 車突'.split():L[q]=[0,0]
for q in '銃種番 銃倍 銃冷 銃向 銃世 銃反 銃熱'.split():L[q]=[0]*4
L['車輪x']=[0]*6;L['車輪y']=[8]*6
for q in '弾種 弾x 弾y 弾vx 弾vy 弾力 弾主 弾t 弾g 弾r 弾a 弾n 弾hc 弾年 弾印 粒x 粒y 粒vx 粒vy 粒r 粒t 粒T 粒色 粒a 粒w 字x 字y 字文 字大 字色 字t 爆x 爆y 爆r 爆t 線種 線x 線y 線X 線Y 線t 穴車 穴x 穴y 穴大 穴え 片え 片x 片y 片vx 片vy 片a 片w 片大 地表'.split():L[q]=[]
def strs(src):return ''.join(n.value for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Constant) and isinstance(n.value,str))
CH=set('0123456789:.+-/×→？！。、・ABCDEFGHIJKLMNOPQRSTUVWXYZ')
for x in [strs(DRAW),strs(FLOW)]+[str(v) for k in L for v in L[k] if isinstance(v,str)]:CH|=set(x)
CH=sorted(c for c in CH if not c.isspace())
for c in CH:art['じ'+c]=pic(26,26,txt(c,13,20.2,20,'#fff',None))
def assigned(src):
  o=[]
  for n in ast.walk(ast.parse(src)):
    for t in (n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,ast.AugAssign) else []):
      if isinstance(t,ast.Name) and t.id not in o:o.append(t.id)
  return o
loc=lambda src:{k:0 for k in assigned(src) if k not in V and k not in BVARS}
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
SFX=[one('shot',(880,0,.1,'square',.07,.3)),one('heavy',(190,0,.25,'sawtooth',.13,.3),('n',0,.18,.1)),one('boom',('n',0,.45,.28),(80,0,.3,'sine',.2,.5)),one('bigboom',('n',0,1.4,.4),(90,0,1.1,'sine',.4,.3)),one('hit',(140,0,.12,'square',.14,.5),('n',0,.09,.12)),
 one('mis',('n',0,.35,.12),(400,0,.35,'sine',.08,3)),one('slash',('n',0,.2,.2),(1300,0,.2,'sawtooth',.07,.2)),one('zap',(1500,0,.12,'square',.08,.2),('n',0,.12,.12)),one('hiss',('n',0,.16,.05)),
 one('form',(330,0,.2,'sawtooth',.08),(440,.06,.2,'sawtooth',.08),(587,.12,.2,'sawtooth',.08),(880,.18,.25,'sawtooth',.08)),one('get',(990,0,.08,'triangle',.18),(1480,.06,.14,'triangle',.18)),one('warn',(620,0,.18,'square',.09,.8),(620,.28,.18,'square',.09,.8),(620,.56,.18,'square',.09,.8)),
 one('win',*[(f,i*.13,.4,'triangle',.2) for i,f in enumerate([523,659,784,1047,784,1047,1319])]),one('lose',*[(f,i*.26,.5,'triangle',.2) for i,f in enumerate([392,349,311,262])]),one('ui',(740,0,.06,'triangle',.14))]
def song(n,bpm,m,ch,w):
  me=[]
  for b in range(8):
    c=ch[b%4];s=c-ch[0];s=s-12 if s>4 else s+12 if s<-6 else s;v=b>=4
    me+=[(m[(i+8)%16 if v else i]+s) if m[(i+8)%16 if v else i] else 0 for i in range(16)]
  return (n,bpm*2,me,[ch[b%4] for b in range(8)],w)
songs=[song('base',112,[72,0,76,0,79,76,0,74,72,0,74,0,76,0,67,0],[48,43,45,41],'triangle'),song('war',150,[69,0,72,0,76,0,74,72,74,0,71,0,67,0,69,71],[45,43,41,43],'square'),song('bossm',164,[64,0,67,64,71,0,70,71,0,67,64,0,65,64,62,59],[40,41,40,38],'square')]
k=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='工作台',cos=k('#ffd23f'),src=FLOW,vars=loc(FLOW),lists=['並力']),dict(name='戦い',cos=k(RED),src=LOGIC,vars=loc(LOGIC)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
bn={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))}
GAME=dict(vars=V,lists=L,sprites=SPR,banners=bn,backdrops={'工作マット':pic(480,360,rect(0,0,480,360,'#1f6655'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='段ボールバトラー スクラッチ版\n\n段ボール・タイヤ・銃を えらんで マシンを作り、自動で 1対1で 戦うゲーム。部品は 100種ずつ、相手は 100人。\n\n矢印 部品をえらぶ　スペース つける　U 強くする　1・2・3 しゅるい　G 銃1と銃2\nB バトル　E 終わらない戦い　N 箱をあける　C あいことば　H あそびかた\n戦いの中: スペース 速さ　S とばす')
if __name__=='__main__':build(H+'/../box-battler.sb3',GAME);print('字',len(CH))
