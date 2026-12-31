"""ふっとばせ！天空ファイターズ スクラッチ版。写真(fight-art.zip)は ブラウザ版の 3D モデルを うつしたもの。数字も ブラウザ版と 同じ。"""
from common import *
H=os.path.dirname(os.path.abspath(__file__))
Z_=zipfile.ZipFile(H+'/fight-art.zip');META=json.loads(Z_.read('meta.json'));PM=META['pics'];TM=META['tm'];SD=META['sd'];WP=META['wp'];SPN=META['spn']
from fight_code import FLOW,LOGIC,DRAW,CH
GOLD='#ffd23f';NAVY='#1c2a4a';RED='#ff4a5a'
rn=random.Random(9);r3=lambda v:round(v,3)
tohex=lambda f:'#%02x%02x%02x'%tuple(int(min(1,v)*255) for v in f)
BR=lambda c=NAVY,w=2:f'stroke="{c}" stroke-width="{w}"'
# ---------------- 絵
art={k:(Z_.read(k+'.png'),x[2],x[3]) for k,x in PM.items()}
for i in range(12):art[f'st{i+1}']=(Z_.read(f'st{i+1}.jpg'),240,180)
art['title_bg']=(Z_.read('title.jpg'),240,180)
def glow(c,mid=None):return pic(100,100,f'<defs><radialGradient id="b" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{mid or mix(c,"#ffffff",.75)}"/><stop offset=".35" stop-color="{c}" stop-opacity=".9"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,50,'url(#b)'))
FC=[tohex(t['f']) for t in TM]+['#ffffff','#d8dce6','#ff7a1a']
for i,c in enumerate(FC):art[f'k{i+1}']=glow(c)
def brick(w,k):
  """k 1=こわれない岩 2=大きな石 3=レンガ 4=宝"""
  d=mix(w,'#1a1420',.34);l=mix(w,'#ffffff',.3);b=rect(0,0,41,41,d)
  if k==1:c=mix(w,'#2a2438',.42);b=rect(0,0,41,41,mix(c,'#000000',.3))+rect(1.2,1.2,38.6,38.6,c)+poly('4,6 18,4 14,16 5,14',mix(c,'#ffffff',.12))+poly('24,22 37,20 34,35 26,36',mix(c,'#000000',.14))
  if k==2:b+=rect(1,1,39,39,w,2)+rect(3,3,35,4,l,2)+rect(3,34,35,4,mix(w,'#1a1420',.16),2)
  if k==3:
    for y,x0 in((1,0),(14.3,1),(27.6,0)):
      for x in((1,21) if not x0 else(-9,11,31)):b+=rect(max(0,x),y,(18.6 if x>=0 else 9.6) if x<31 else 10,12,mix(w,'#ffffff' if (x+int(y))%3==0 else '#8a5a4a',.13),1.5)+rect(max(0,x)+1,y+1,8 if x<31 else 7,2,l,1)
  if k==4:b=rect(0,0,41,41,'#8a5a10')+rect(1.5,1.5,38,38,'#ffd23f',4)+rect(5,5,31,31,'#ffe88a',3)+txt('？',20.5,31,27,'#c9791a',None)
  return pic(41,41,b)
for i,q in enumerate(SD):
  w=q['w'];n=i+1
  for k in range(1,5):art[f'b{n}_{k}']=brick(w,k)
  c=q['c'];art[f'cap{n}']=pic(41,41,rect(0,-1,41,11,c)+rect(0,0,41,3,mix(c,'#ffffff',.4))+''.join(poly(f'{x},9 {x+8},9 {x+4},14',c) for x in range(0,41,8)))
  low=max(j for j in [-r_[0] for r_ in q['r'] if r_[0]<0]);W=max(len(r_[1]) for r_ in q['r'] if r_[0]==-low)*40
  g=mix(w,'#2a2438',.5);d=mix(g,'#000000',.25);H_=150;P_=[(0,0),(W,0),(W*.9,40),(W*.76,56),(W*.66,104),(W*.55,118),(W*.48,H_),(W*.4,110),(W*.27,92),(W*.17,48),(W*.06,34)]
  pt=lambda L:' '.join(f'{x:.0f},{y:.0f}' for x,y in L)
  art[f'rk{n}']=pic(W,H_,poly(pt(P_),g)+poly(pt([(W*.5,0),(W,0),(W*.9,40),(W*.76,56),(W*.66,104),(W*.55,118),(W*.48,H_),(W*.56,60)]),d)+poly(pt([(W*.12,6),(W*.4,6),(W*.3,40),(W*.2,30)]),mix(g,'#ffffff',.12)),W/2,1)
  for x in q['p']:
    wd=x[2]*20;a=mix(c,'#ffffff',.25);art[f'p{n}_{x[2]}']=pic(wd,16,rect(0,2,wd,12,mix(c,'#1a1420',.5),4)+rect(1,1,wd-2,7,c,3)+rect(3,1.8,wd-6,2.4,a,1)+''.join(rect(t,8,4,6,mix(c,'#1a1420',.3),1) for t in range(10,wd-8,24)),wd/2,1.5)
art['cr']=pic(41,41,path('M20 1 L16 12 L24 18 L14 28 L21 40 M24 18 L38 14 M14 28 L2 24 M16 12 L5 8','none','stroke="#1a1018" stroke-width="2.6"'))
twist=lambda s:pic(100,100,''.join(elli(50+s*(6 if k%2 else -6),6+k*12.4,46-k*5.4,6,'#ffffff',f'fill-opacity="{.75-k*.05}"')+elli(50+s*(8 if k%2 else -4),8+k*12.4,36-k*4.6,4,'#c8b080','fill-opacity=".7"') for k in range(8)))
art['tw1']=twist(1);art['tw2']=twist(-1)
sun=lambda n,r1,r2,c,e='':poly(' '.join(f'{20+math.cos(math.pi*k/n)*(r1 if k%2 else r2):.1f},{20+math.sin(math.pi*k/n)*(r1 if k%2 else r2):.1f}' for k in range(2*n)),c,e)
wst='stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"'
IC=['<g>'+circ(20,24,11,'#fff')+path('M20 13 Q22 5 30 6 Q28 14 20 13 Z','#8aff9a')+'</g>',
 path('M10 8 L19 8 L19 22 L33 26 L33 32 L10 32 Z','#fff')+poly('8,24 2,28 8,32','#ffd23f'),
 sun(5,7,17,'#fff'),path('M20 34 C2 20 8 6 20 14 C32 6 38 20 20 34 Z','#fff'),
 circ(19,24,11,'#fff')+path('M24 14 Q28 6 34 10','none','stroke="#ffd23f" stroke-width="3"'),
 ''.join(line(20+15*math.cos(a),20+15*math.sin(a),20-15*math.cos(a),20-15*math.sin(a),'#fff',3.4) for a in(0,1.05,2.1)),
 poly('23,2 9,22 19,22 15,38 32,16 21,16','#fff'),sun(9,9,17,'#fff')+circ(20,20,6,'#ffd23f')]
for i,(n,c) in enumerate(META['it']):art[f'i{i+1}']=pic(40,40,rect(1,1,38,38,c,10,BR('#ffffff',2))+IC[i])
art.update({'s_fire':pic(40,40,sun(8,12,19,'#ff7a1a')+circ(20,20,9,'#ffe88a')),'s_met':pic(40,40,circ(20,20,18,'#5a3a30')+circ(14,14,5,'#8a5a44')+circ(26,24,6,'#3a2420')+circ(20,20,18,'none','stroke="#ff8a2a" stroke-width="3"')),
 's_ice':pic(40,40,poly('20,1 36,12 36,28 20,39 4,28 4,12','#9fe4ff',wst)+poly('20,6 30,13 20,20 10,13','#ffffff')),'s_boom':pic(40,40,path('M4 34 Q6 6 36 6 L33 15 Q15 15 14 36 Z','#ffb02a','stroke="#6a3a10" stroke-width="2.5"')),
 's_star':pic(40,40,sun(4,7,19,'#c8d4e8','stroke="#3a4a6a" stroke-width="2"')+circ(20,20,4,'#3a4a6a')),'s_bomb':pic(40,40,circ(20,22,15,'#2a2c38',BR('#ffffff',1.5))+circ(15,17,4,'#7a8098')+path('M27 11 Q32 2 37 6','none','stroke="#ffb02a" stroke-width="3"')),
 's_ball':pic(40,40,circ(20,20,18,'#30343f')+circ(14,14,5,'#8a90a4')),'s_hook':pic(40,40,path('M8 20 L26 20 A9 9 0 1 1 18 30','none','stroke="#e8edf6" stroke-width="6" stroke-linecap="round"')+circ(8,20,4,'#ffd23f')),
 'ring':pic(100,100,circ(50,50,46,'none','stroke="#ffffff" stroke-width="7"')),'aim':pic(100,24,elli(50,12,48,10,RED,'fill-opacity=".45" stroke="#ffffff" stroke-width="2.5"')),
 'hole':pic(100,100,circ(50,50,48,'#2a0a4a','fill-opacity=".45"')+''.join(path(f'M50 50 Q{50+40*math.cos(a+.9):.0f} {50+40*math.sin(a+.9):.0f} {50+47*math.cos(a):.0f} {50+47*math.sin(a):.0f}','none','stroke="#b46aff" stroke-width="5" stroke-opacity=".8"') for a in(0,1.26,2.51,3.77,5.03))+circ(50,50,17,'#08020f')),
 'ice':pic(100,100,rect(4,2,92,96,'#a8e8ff',12,'stroke="#ffffff" stroke-width="4"')+poly('14,20 34,10 20,60','#ffffff','fill-opacity=".8"')),'shield':pic(100,100,circ(50,50,47,'#5ac8ff','stroke="#ffffff" stroke-width="5"')+elli(34,30,14,9,'#ffffff')),
 'dizzy':pic(100,36,''.join(f'<g transform="translate({x},{y})">'+sun(5,7,15,GOLD,'stroke="#a86a00" stroke-width="2"')+'</g>' for x,y in((-2,-4),(30,-2),(62,-4)))),
 'halo':pic(100,40,elli(28,24,24,13,'#ffffff')+elli(70,24,26,13,'#ffffff')+elli(50,18,28,15,'#ffffff')+elli(50,30,40,8,'#d8ecff')),
 'pad':pic(100,44,elli(50,32,48,11,'#a82a6a')+path('M6 28 Q50 -22 94 28 Z','#ff6ab0','fill-opacity=".9"')+elli(36,13,12,5,'#ffd0e8'),50,30),
 'ar1':pic(100,40,poly('10,6 40,6 62,20 40,34 10,34 32,20','#ffe83a')+poly('48,6 72,6 94,20 72,34 48,34 70,20','#ffe83a')),'ar2':pic(100,40,poly('90,6 60,6 38,20 60,34 90,34 68,20','#ffe83a')+poly('52,6 28,6 6,20 28,34 52,34 30,20','#ffe83a')),
 'lava':pic(560,360,path('M0 14 '+' '.join(f'Q{x+20} {0 if k%2 else 26} {x+40} 14' for k,x in enumerate(range(0,560,40)))+' L560 360 L0 360 Z','#ff5a1a')+path('M0 18 '+' '.join(f'Q{x+20} {6 if k%2 else 30} {x+40} 18' for k,x in enumerate(range(0,560,40))),'none','stroke="#ffd84a" stroke-width="6"')+''.join(circ(rn.uniform(10,550),rn.uniform(40,200),rn.uniform(5,16),'#ff9a3a','fill-opacity=".7"') for _ in range(24))),
 'white':pic(480,360,rect(0,0,480,360,'#ffffff')),'dark':pic(480,360,rect(0,0,480,360,'#0a0a22')),'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'band':pic(480,170,poly('0,30 480,0 480,140 0,170','#ff8a1a')+poly('0,38 480,8 480,132 0,162','#ffd23f')+''.join(poly(f'{x},{38-x/16:.0f} {x+16},{37-x/16:.0f} {x-40},{160-x/16:.0f} {x-56},{161-x/16:.0f}','#ffffff','fill-opacity=".4"') for x in range(60,480,60)))})
for i,c in enumerate(('#ff4a5a','#3a8aff')):art[f'mk{i+1}']=pic(60,50,poly('6,14 54,14 30,46',c,'stroke="#ffffff" stroke-width="5" stroke-linejoin="round"')+txt(f'{i+1}P',30,22,20,'#ffffff',NAVY))
box=lambda w,h,c,s=NAVY,r=9,sw=2.5,op=1:pic(w,h,rect(sw/2,sw/2,w-sw,h-sw,c,r,f'fill-opacity="{op}" stroke="{s}" stroke-width="{sw}"'))
for i,c in enumerate(('#2a5ab8','#b8303f','#2a8a4a','#8a4ab8')):art[f'hud{i+1}']=box(110,48,mix(c,'#101828',.35),mix(c,'#ffffff',.35),10,2.5,.88)
big2=lambda t,z,c,w=440:pic(w,z*1.6,txt(t,w/2,z*1.15,z,c,NAVY,ow=z*.24))
HELP=['敵を たたいて「傷％」を ためよう。％が 大きいほど 遠くへ とぶ。','画面の 外へ ふっとばしたら 勝ち！',
 '【1人】 矢印キー … 動く・ジャンプ（空中で もう1回）','スペース … こうげき。おしつづけると ためて 大きな 一発','上＋こうげき … 上へ　空中で 下＋こうげき … 真下へ','C … わざ　上＋C … とび上がる（落ちそうな時に）　V … 変身','下 … ガード（うすい板の 上では 下へ おりる）',
 '【2人】 1P … WASD・スペース・C・V','2P … 矢印・M こうげき・N わざ・B 変身','Z … オート　P … 一時停止','青い ゲージが いっぱいに なると 変身。体が 2倍に なる！','？の ブロックを こわすと アイテムが 出る。']
art.update({'title':pic(440,170,txt('ふっとばせ！',220,58,46,'#ffffff',NAVY,ow=13)+txt('天空ファイターズ',220,122,52,GOLD,NAVY,ow=14)),'start':big2('スペースキーで はじめる',22,'#ffffff',360),
 'help':pic(480,360,rect(0,0,480,360,'#4aa8ee')+rect(8,8,464,344,'#ffffff',16,BR(NAVY,3))+txt('あそびかた',240,44,25,'#c0304a',None)+''.join(txt(t,240,72+i*21.5,12.4,NAVY,None) for i,t in enumerate(HELP))+txt('スペースで もどる',240,339,13,'#6a7894',None)),
 'pause':pic(300,150,rect(2,2,296,146,'#ffffff',18,BR(NAVY,4))+txt('一時停止',150,50,28,'#c0304a',None)+txt('スペース か P　つづける',150,88,15,NAVY,None)+txt('Q　やめて もどる',150,116,15,NAVY,None)),
 'result':box(440,320,'#ffffff',NAVY,20,3,.93),'head':pic(480,34,rect(0,0,480,34,NAVY,0,'fill-opacity=".92"')),'msg':box(350,28,NAVY,'#ffffff',12,2,.88),'foot':pic(480,136,rect(0,0,480,136,NAVY,0,'fill-opacity=".9"')),
 'row0':box(204,30,'#ffffff',NAVY,9,2,.93),'row1':box(212,32,GOLD,NAVY,9,3),'w0':box(300,36,'#ffffff',NAVY,9,2,.93),'w1':box(308,38,GOLD,NAVY,9,3),'u0':box(436,36,'#ffffff',NAVY,9,2,.94),'u1':box(444,38,'#ffe58a',NAVY,9,3),
 'm0':box(84,24,'#b8c0cc','#6a7484',6,1.5,.95),'m1':box(84,24,'#ffffff',NAVY,6,1.5),'m2':box(84,24,'#8affc0',NAVY,6,1.5),'m9':pic(90,30,rect(2,2,86,26,'none',8,'stroke="#ff4a5a" stroke-width="4"')),'info':box(206,278,'#ffffff',NAVY,12,2.5,.95),
 'go':bt('しゅつじん！',170,38,GOLD,18),'lock':bt('まだ 行けない',170,38,'#b8c0cc',16),'h0':box(55,43,'#dff1ff',NAVY,7,1.5,.95),'h1':box(59,47,GOLD,'#ff4a5a',8,4),
 'tag1':pic(22,14,rect(0,0,22,14,'#ff4a5a',4)+txt('1P',11,11,10,'#fff',None)),'tag2':pic(22,14,rect(0,0,22,14,'#3a8aff',4)+txt('2P',11,11,10,'#fff',None)),
 'timebox':box(84,30,NAVY,'#ffffff',9,2,.9),'bossbar':box(350,40,NAVY,'#ffffff',9,2,.9),'nokori':box(130,22,'#8a1f2f','#ffffff',8,2,.92),'life':pic(12,12,'<g transform="scale(.3)">'+sun(5,9,19,GOLD,'stroke="#8a5a00" stroke-width="3"')+'</g>'),
 'star1':pic(40,40,sun(5,9,19,GOLD,'stroke="#8a5a00" stroke-width="2"')),'star0':pic(40,40,sun(5,9,19,'#d0d4dc','stroke="#8a92a4" stroke-width="2"'))})
for q,c in(('ye','#ffe04a'),('re','#ff6a5a')):
  for ch in '0123456789%':art[q+ch]=pic(26,26,txt(ch,13,20.2,20,c,None))
# ---------------- リスト
idx={'X':1,'=':2,'#':3,'?':4}
BLK=[]
for q in SD:
  g=['0']*208
  for j,row in q['r']:
    for n,ch in enumerate(row):
      for i in(n,-n-1):
        if ch in idx:g[(j+3)*26+i+13]=str(idx[ch])
  BLK.append(''.join(g))
PF=[(x,q['p'].index(x)) for q in SD for x in q['p']];PH=[1]
for q in SD:PH.append(PH[-1]+len(q['p']))
ALLY=[]
for r_ in range(36):
  w,k=divmod(r_,3);ALLY.append(4+w*2 if k==0 else 5+w*2 if k==2 else (27+w//2 if w>=2 and w%2==0 else 0))
AT=[(3,5,.02,23,.06,.13,.19,1,.2,.9,0),(3,5,.02,23,.05,.13,.19,1,.2,.9,0),(6,18,.2,34,.08,.18,.36,1.12,.1,.95,0),(8,20,.27,83,.07,.2,.36,.9,.3,1.85,1),(8,16,.25,41,.05,.28,.4,1,-.15,1.1,1),(12,21,.37,35.5,.07,.18,.46,1.25,0,1.1,0),(13,20,.3,66,.1,9,9,.75,-.45,.6,1),(8,20,.2,77,.02,.32,.42,.8,.1,1.25,1)]
_s=open(H+'/fight_code.py').read();import re
DYN=[m for m in re.findall(r'empty\((\S+?)\)',LOGIC)]
L={k:[] for k in DYN};L.update({'体'+k:[0]*20 for k in CH})
for n,k in enumerate('傷 飛 伸 角 始 終 全 横 下 上 回'.split()):L['攻'+k]=[a[n] for a in AT]
WN=list(WP)
L.update({'持ち':[1,1,1]+[0]*29,'選手':[1,2],'強':[0]*6,'値':[110]*6,'星':[0]*36,'仲間':ALLY,'賞金':[round(240*1.125**r_/10)*10 for r_ in range(36)],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 '面塊':BLK,'塊満':[0,1e9,58,24,16],'面板頭':PH[:12],'面板数':[len(q['p']) for q in SD],'元板x':[x[0][0] for x in PF],'元板y':[x[0][1] for x in PF],'元板w':[x[0][2] for x in PF],'元板k':[x[0][3] for x in PF],
 '面仕掛':[q['g'] for q in SD],'面名':[q['n'] for q in SD],'面文':[q['t'] for q in SD],'岩y':[-2*max(-j for j,_ in q['r'])+.2 for q in SD],'出場x':[-10,10,0,0,-11,11,0,0,-13,13,-4,4],'乱賢':[.1,.32,.55,.8,1.05],'小人k':[k+1 for k in META['hk']],
 '重f':[r3(t['g']) for t in TM],'速f':[r3(t['v']) for t in TM],'力f':[r3(t['p']) for t in TM],'強f':[WP[t['w']][2] for t in TM],'長f':[WP[t['w']][1] for t in TM],'時f':[WP[t['w']][3] for t in TM],'技f':[t['m'] for t in TM],'武f':[WN.index(t['w'])+1 for t in TM],
 '名f':[t['n'] for t in TM],'変名f':[t['s'] for t in TM],'武名':[WP[k][0] for k in WN],'技名':[SPN[t['m']] for t in TM],'品名':[i[0] for i in META['it']],'主前':[.55,.75,.6,.7,.85,.6],'姿表':[5,6,5,7,5,5,8,7],'光色':FC,
 '目次':['1人で ぼうけん','2人で ぼうけん','大乱闘','ファイター','パワーアップ','あそびかた','あいことば'],'強名':['よわい','ふつう','つよい','すごい','さいきょう'],'強名2':[u[0] for u in META['up']],'強文':[u[1] for u in META['up']],
 '手':[0]*12,'手前':[0]*12,'手留':[0]*12,'音名':['shot','heavy','boom','bigboom','hit','slash','zap','warp','get','warn','form','ui','jump','stomp','brk','power','mis','spring'],'音時':[0]*18})
names=lambda s:{n.id for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Name)}
V={'状態':'title','こま':0,'札':1,'行':1,'選':1,'服選':1,'服人':1,'人':1,'金':0,'勝数':0,'進み':0,'壊数':0,'乱人':1,'乱敵':3,'乱強':2,'乱面':1,'形':'st','自動':0,'数':0,'面':1,'相':1,'時':0,'文1':'','文2':'','文t':0,'文T':0,'倍率':12,'cx':0,'cy':0,'カメラ初':1,'こまわり':0,'自動前':0,'細い字':'0123456789:./-+%ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ',
 '写f':5,'写g':3.2,'写b':2.56}
DRAW+=TEXT
AS={k:set(assigned(s)) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))};US={k:names(s) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))}
for a in 'fld':
  for b in 'fld':
    if a!=b:
      for n in AS[a]&US[b]:
        if n not in V and n not in BVARS and n not in AS[b]:V[n]=0
glyphs(art,[FLOW,LOGIC,DRAW],{k:L[k] for k in('名f','変名f','面名','面文','武名','技名','品名','目次','強名','強名2','強文')})
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',116,[67,0,72,74,76,0,79,0,77,76,74,0,72,0,0,0],[48,53,45,43],'triangle'),song('race',158,[69,0,72,76,74,72,69,0,72,76,79,0,76,74,72,0],[45,41,48,43],'square'),song('final',172,[64,67,71,0,76,74,71,67,65,69,72,0,77,76,72,0],[40,40,41,43],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='旗',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='ファイター',cos=dot(RED),src=LOGIC,vars=loc(LOGIC)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'空':pic(480,360,rect(0,0,480,360,'#8fd0ff'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='ふっとばせ！天空ファイターズ スクラッチ版\n\n32人の ファイターが 空の お城で 戦う。傷％を ためて、画面の 外へ ふっとばせ！ ぼうけん 36回戦、巨大ボス12体、12の ステージ、わざ14種、大変身、2人プレイ。\n\n1人: 矢印 動く　スペース こうげき（おしつづけて ため）　C わざ　V 変身　下 ガード\n2人: 1P=WASD・スペース・C・V　2P=矢印・M・N・B\nZ オート　P 一時停止')
if __name__=='__main__':
  build(H+'/../sky-fighters.sb3',GAME)
