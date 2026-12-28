"""まるごと電車運転士 スクラッチ版。39路線・のべ1175駅を 始発から終点まで運転する 疑似3Dの電車ゲーム。
電車・運転席・景色の絵(train-art.zip)は、ブラウザ版の3Dモデルを写真にとったもの。駅の名前・よみ・順番・長さも ブラウザ版と同じ。"""
from kit import *
import re
H=os.path.dirname(os.path.abspath(__file__))
Z=zipfile.ZipFile(H+'/train-art.zip');M=json.loads(Z.read('meta.json'));PM=M['pics'];RT=M['RT'];TR=M['TR'];BD=M['BD']
hx=lambda c:'#%06x'%c
r1=lambda v,n=1:round(v,n)
def mix(a,b,t):return sum(int((a>>s&255)*(1-t)+(b>>s&255)*t)<<s for s in(16,8,0))
def bri(a,k):return sum(max(0,min(255,int((a>>s&255)*k)))<<s for s in(16,8,0))
def ph(k):x=PM[k];return (Z.read(k+'.png'),x[2],x[3])
rg=random.Random(7);clamp=lambda v,a,b:max(a,min(b,v))
# ---- けしきのテーマ: 空の下・上、地面2色、夜、山の高さ、海、天気、(もの, 100mあたり, 近さ, 遠さ)
TK='sub city night sea sak mt rice rain snow ind eve vol aut des aur under met candy dino moon gal'.split()
TH=dict(
sub=((0xdcebf6,0x3f86d0),(0x5f8c42,0x769a4e),0,5,0,0,[('rnd',5,40,230),('house',9,34,170),('apt',1.2,60,220),('bush',5,10,30)]),
city=((0xdfeaf2,0x4a90d4),(0x8b8d8c,0x9a9a94),0,0,0,0,[('office',6,40,260),('apt',5,36,240),('shop',5,30,120),('rnd',3,26,60)]),
night=((0x2c3560,0x060a1c),(0x26282f,0x30323a),1,0,0,0,[('office',9,40,270),('apt',5,36,240),('shop',5,30,110),('rnd',2,26,60)]),
sea=((0xe2f2fa,0x2c8ad8),(0x7d9c50,0x95a45c),0,14,1,0,[('plm',4,24,120),('rnd',4,45,230),('house',4,34,140),('bush',5,10,30)]),
sak=((0xf8e9ef,0x6cb0e6),(0x6d9c4a,0x82ac56),0,8,0,0,[('sak',12,11,120),('house',5,38,170),('rnd',2,80,230),('bush',3,10,30)]),
mt=((0xe0ecf4,0x4688ca),(0x47703a,0x557d41),0,62,0,0,[('pin',16,20,240),('rnd',6,24,200),('bush',6,10,30),('house',.5,50,120)]),
rice=((0xe2f0f8,0x4392da),(0x73a045,0x9cbc58),0,20,0,0,[('bush',4,12,50),('house',1.8,45,220),('rnd',2,40,240),('mill',.25,90,230)]),
rain=((0x98a4ae,0x5c6974),(0x3a5a32,0x44663a),.25,36,0,1,[('pin',14,22,240),('rnd',7,12,200),('bush',8,10,30),('house',.8,40,120)]),
snow=((0xeaf1f8,0x7aaedc),(0xe6edf4,0xf3f7fb),0,34,0,2,[('spi',14,18,240),('house',2.4,36,150),('ded',2,16,90),('',0,1,1)]),
ind=((0xffb478,0x4c4c8c),(0x5a564e,0x67625a),.35,0,0,0,[('tank',2.2,40,200),('shed',3,36,220),('crane',.6,80,240),('stack',.9,60,240)]),
eve=((0xff9d66,0x40407f),(0x8a8456,0x7a7f50),.35,10,1,0,[('plm',6,24,120),('house',4,34,140),('rnd',3,60,230),('bush',4,10,30)]),
vol=((0xe8a080,0x54405a),(0x3b3331,0x463a37),.25,55,0,0,[('rock',7,22,220),('ded',5,24,200),('rock',2,12,40),('',0,1,1)]),
aut=((0xf4ebdc,0x5a98d4),(0x8b7a40,0x9a8344),0,48,0,0,[('mom',18,12,240),('pin',4,50,240),('house',1,40,120),('bush',2,10,30)]),
des=((0xf8e6c6,0x4a9ada),(0xcf9f64,0xd8ab6e),0,44,0,0,[('cactus',5,14,200),('rock',5,28,240),('ded',.8,30,120),('',0,1,1)]),
aur=((0x2a4a68,0x050a20),(0xb9c8dc,0xc8d5e6),.8,36,0,0,[('spi',12,20,240),('house',3,36,150),('ded',2,20,80),('',0,1,1)]),
under=((0x2f96b8,0x0a3c74),(0x3f8a94,0x559c98),.3,26,0,0,[('coral',16,9,150),('rock',3,30,200),('coral',6,12,50),('',0,1,1)]),
met=((0x8e949a,0x7c8288),(0x54524e,0x605e5a),.35,0,0,0,[('',0,1,1)]*4),
candy=((0xffe4f0,0x86c4f4),(0xf4b0c8,0xf9cede),0,12,0,0,[('lolli',6,12,180),('cane',4,12,160),('cake',2,40,220),('cot',8,24,230)]),
dino=((0xf4e6c0,0x5aa4c4),(0x5a8434,0x6d9040),0,40,0,0,[('dino',1.2,26,130),('plm',10,24,230),('rock',2,30,200),('bush',9,10,40)]),
moon=((0x10131f,0x020308),(0x8b8b90,0x9a9a9e),.55,26,0,0,[('rock',5,14,230),('dome',.9,45,200),('rocket',.4,70,220),('',0,1,1)]),
gal=((0x2a1c60,0x05030f),(0x1a1040,0x1a1040),.8,0,0,0,[('aster',5,20,240),('planet',.8,90,260),('crys',3,14,120),('',0,1,1)]))
TI={k:i+1 for i,k in enumerate(TK)};nT=len(TK);T=[TH[k] for k in TK]
VAR=dict(house=3,office=3,apt=2,shop=2,planet=3);NB=('house','office','apt','shop')
KE=[];KV=[];KS=[];KR=[];KN=[];KF=[];KY=[]
for k,A in zip(TK,T):
  for n,c,a,b in A[6]:
    v=VAR.get(n,1);sf=''
    if n=='house' and k in('snow','aur'):v=1;n='houses'
    if n.startswith('house') or n in NB:sf='夜' if A[2]>=.35 else ''
    if n=='rock':n+={'vol':'v','des':'d'}.get(k,'')
    KE.append(n);KV.append(v);KS.append(sf);KR.append(r1(c/20,3));KN.append(a);KF.append(b);KY.append(0 if sf or n[:3] in('hou','off','apt','sho','cra','she','tan') else 1)
rn=lambda k:k[:-1]+'夜' if k[-1]=='n' and k[:3] in('hou','off','apt','sho') else k
CAT=[k for k in PM if re.match(r'(office|apt|shop|house)\d?s?n?$|houses?n?$',k) or k in('rnd sak mom pin spi plm ded cot bush coral mill tank shed crane stack rock rockv rockd cactus lolli cane cake dino dome rocket aster crys planet1 planet2 planet3').split()]
# ---- 色表: テーマごと 遠さ3だん × 12色
COL=[]
for k,A in zip(TK,T):
  nt=A[2];kk=1-.55*nt if k not in('night','met','gal') else 1;lo=A[0][0];hz=mix(lo,A[1][0],.35)
  g=[bri(c,kk*1.02) for c in A[1]]
  if k=='aur':g=[bri(c,.62) for c in A[1]]
  q=lambda c:bri(c,1-.62*nt)
  B=[g[0],mix(g[0],g[1],.75),q(0x9c9488),q(0x6e675e),q(0xd6dae0),q(0xb8b6b0),q(0xc8c6c0),q(0xc4c2bc),q(0x9a978f),q(0xd4d8da),q({'sea':0x2a78b8}.get(k,0x3a80b0)),q(0x8c9094)]
  if k in('rice','mt','aut','des','vol','dino'):B[7]=q(0xb4a890);B[9]=q(0x7c4030);B[6]=q(0x9a7850)
  if k=='snow' or k=='aur':B[2]=mix(B[2],0xe8eef4,.5)
  if k=='moon':B[2]=0x707074
  for l in(0,.22,.5):COL+=[mix(c,hz,l) for c in B]
assert len(COL)==nT*36
CAVE=[]
for l in range(5):f=[1,.68,.42,.24,.13][l];CAVE+=[bri(0x8c8982,f),bri(0x7e7b74,f),bri(0x6c6a66,f),bri(0x57544f,f)]
for f in(1,.82,.62):CAVE+=[bri(0xd8d8d0,f),bri(0xd0d0c8,f),bri(0xb4b8b8,f),bri(0x54524e,f)]
# ---- 空と 遠くの山・街
def sky(t):
  k=TK[t];A=T[t];lo,hi=A[0];nt=A[2];o=f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hx(hi)}"/><stop offset=".6" stop-color="{hx(mix(hi,lo,.6))}"/><stop offset="1" stop-color="{hx(lo)}"/></linearGradient></defs>'
  h=560 if k in('gal',) else 300;o+=rect(0,0,500,h,'url(#s)')
  if nt>.5:o+=''.join(circ(r1(rg.uniform(0,500)),r1(rg.uniform(0,h-30)),r1(rg.uniform(.5,1.5)),'#fff',f'fill-opacity="{r1(rg.uniform(.4,1),2)}"') for _ in range(110 if h==300 else 200))
  if k=='moon':o+=circ(370,120,34,'#2a62b8')+path('M348,104 q18,-12 30,2 t20,18 q-12,14 -26,6 t-24,-26z','#4a9a58')+elli(362,108,18,5,'#fff','fill-opacity=".6"')
  elif k=='night':o+=circ(120,90,15,'#f4f0d8')
  elif k=='eve' or k=='ind':o+=circ(330,262,30,'#fff0c0','fill-opacity=".9"')+circ(330,262,60,'#ffe0a0','fill-opacity=".22"')
  elif nt<.2:o+=circ(385,80,48,'#fff','fill-opacity=".22"')+circ(385,80,22,'#fffbe8')
  if k=='aur':o+=''.join(path(f'M0,{y} Q90,{y-60} 190,{y-10} T380,{y-40} T520,{y-20} V{y+34} Q400,{y+20} 300,{y+44} T100,{y+30} T0,{y+50}z',c,'fill-opacity=".33"') for y,c in((150,'#50ffb0'),(110,'#8a70ff'),(190,'#50e0ff')))
  if k=='gal':o+=circ(390,110,30,'#e0a060')+elli(390,110,56,10,'none','stroke="#c8a0ff" stroke-width="5" transform="rotate(-18 390 110)"')+circ(90,420,44,'#5080c8')+''.join(elli(r1(230+math.cos(i*.4)*i*7),r1(150+math.sin(i*.4)*i*2.6),7,4,'#e8c0ff','fill-opacity=".14"') for i in range(34))
  if k=='under':o+=''.join(poly(f'{x},0 {x+40},0 {x+90},300 {x+10},300','#bff0ff','fill-opacity=".10"') for x in(40,150,260,360))
  elif nt<.5 and k!='met':
    for i in range(7):
      x,y,w=rg.uniform(20,480),rg.uniform(60,215),rg.uniform(28,60);c='#8a929c' if A[5]==1 else '#ffffff' if nt<.2 else '#ffd0b0'
      o+=''.join(elli(r1(x+(j-1.5)*w*.5),r1(y-(j%2)*w*.12),r1(w*.45),r1(w*.17),c,'fill-opacity=".45"') for j in range(4))
  return pic(500,h,o,250,299)
def far(t):
  k=TK[t];A=T[t];lo=A[0][0];nt=A[2];g=bri(A[1][0],1-.4*nt);hl=min(70,A[3]*1.1+6);o=''
  if k=='gal':return pic(481,92,rect(0,90,1,1,'#000',0,'fill-opacity="0.01"'),240.5,90)
  for l,(hm,mx) in enumerate(((1,.68),(.62,.42))):
    c=hx(mix(g if k not in('snow','aur') else 0x9ab0c8,lo,mx));p=[]
    if k in('city','night','ind'):
      r_=random.Random(t*9+l);x=0
      while x<480:
        w=min(r_.randint(16,34),480-x);h=r_.randint(14,66 if k!='ind' else 34)*(1 if l==0 else .7);o+=rect(x,r1(90-h),w,r1(h+2),c)+''.join(rect(x+3+q*7,r1(94-h+s*8),3,4,'#ffe6a0' if nt>.5 else '#dfe8f0',0,'fill-opacity=".7"') for q in range(int((w-4)//7)) for s in range(int((h-6)//8)) if r_.random()<.6);x+=w
    else:
      for i in range(49):
        a=i*7.5*math.pi/180;v=.5+.28*math.sin(a*3+t+l*2)+.17*math.sin(a*7+t*2)+.1*math.sin(a*13+l+t);p.append(f'{i*10},{r1(90-(3+hl*1.05*v)*hm)}')
      o+=poly('0,92 '+' '.join(p)+' 480,92',c)
  if k=='vol':o+=poly('200,90 245,8 275,8 330,90','#4a3434')+poly('245,8 275,8 268,30 252,24','#ff6a20')+elli(262,4,30,9,'#786468','fill-opacity=".7"')
  if A[4]:o+=rect(0,76,480,16,hx(mix(0x2a78b8,lo,.25 if nt<.3 else .45)))+rect(0,76,480,1.2,'#fff',0,'fill-opacity=".5"')
  return pic(481,92,o,240.5,90)
# ---- 部品の絵
soft=lambda c,a:pic(100,100,f'<defs><radialGradient id="a"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)'))
lamp=lambda c:pic(40,40,f'<defs><radialGradient id="a"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+circ(20,20,19,'url(#a)'))
bar=lambda x,y,w,h,a=.8:rect(x,y,w,h,'#0e1218',5,f'fill-opacity="{a}"')
star=lambda r,q,n=5,x=50,y=50:' '.join(f'{x+math.sin(i*math.pi/n)*(r if i%2==0 else q):.1f},{y-math.cos(i*math.pi/n)*(r if i%2==0 else q):.1f}' for i in range(n*2))
HOLE='M{a},{b} V{c} Q{a},{t} {m},{t} H{n} Q{e},{t} {e},{c} V{b}z'
def mouth(w,top,left,col,edge,hill=None):
  """口のあいた かべ。1m=10。穴は よこ10.6m、高さ -0.5〜5.9m。原点は 線路のまん中"""
  h=top+8;cx=w/2;by=top;a,e=cx-53,cx+53;H_=f'M{a},{by+5} V{by-40} Q{a},{by-59} {a+22},{by-59} H{e-22} Q{e},{by-59} {e},{by-40} V{by+5}z'
  if hill:o=path(f'M0,{h} Q{w*.1},{h-60} {w*.24},{h-100} T{w*.5},{h-150} T{w*.76},{h-104} T{w},{h}z '+H_,hx(hill),'fill-rule="evenodd"')
  else:o=''
  l0,l1=cx-left,cx+left;o+=path(f'M{l0},{h} V{by-76} H{l1} V{h}z '+H_,col,'fill-rule="evenodd"')+path(H_,'none',f'stroke="{edge}" stroke-width="4"')
  return pic(w,h,o,cx,by)
def gate_(d,n):
  x=lambda v:v if d>0 else 120-v
  o=rect(min(x(14),x(20)),0,6,104,'#8a8c8c')+line(x(4),12,x(30),32,'#f0c020',5)+line(x(30),12,x(4),32,'#f0c020',5)
  for j,q in enumerate((6,28)):o+=circ(x(q),46,6,'#ff3018' if (j==0)==(n==1) else '#400808','stroke="#181818" stroke-width="2"')
  for i in range(6):o+=line(x(20+i*16),80,x(20+(i+1)*16-3),80,'#f0c020' if i%2 else '#181818',5)
  return pic(120,104,o,60,104)
def vend(c):return pic(26,42,rect(1,1,24,40,c,2)+rect(3,4,20,16,'#e8f4ff',1)+''.join(rect(5+i%4*4.6,6+i//4*7,3,5,['#e83030','#30a050','#f0a020','#3060d0'][i%4]) for i in range(8))+rect(4,28,18,7,'#20242a',1),13,42)
def dial(m):
  o=circ(38,38,36,'#0c0f13')
  for i in range(21):
    a=math.radians(144+252*i/20);c,s=math.cos(a),math.sin(a);q=26 if i%2==0 else 28;o+=line(r1(38+c*30),r1(38+s*30),r1(38+c*q),r1(38+s*q),'#dfe5ea',.9 if i%2==0 else .5)
    if i%4==0:o+=txt(round(m*i/20),r1(38+c*19.5),r1(38+s*19.5+2.4),6.4,'#fff',None)
  return pic(76,76,o)
def fan(k):return pic(40,40,''.join(elli(20,11,4,8,'#58b4e0',f'fill-opacity=".8" transform="rotate({k*30+i*90} 20 20)"') for i in range(4)))
mon=pic(230,66,rect(0,0,230,66,'#06080b',3)+rect(3,3,72,60,'#101820',3)+rect(157,3,70,60,'#101820',3)+txt('着',66,56,6,'#ffd860',None,'start'))
cell=lambda c:pic(30,15,rect(.5,.5,29,14,c,2));tag=lambda t,c,w=74,z=11:pic(w,20,rect(1,1,w-2,18,'#14161c',5,f'fill-opacity=".9" stroke="{c}" stroke-width="1.5"')+txt(t,w/2,14.3,z,'#fff',None))
hint=lambda s:rect(0,334,480,26,'#0f1115')+txt(s,240,351,12,'#fff',None)
bub=lambda x,y,w,h,a=.8:rect(x,y,w,h,'#0f1115',6,f'fill-opacity="{a}"')
KEYS=[('↑ ↓（W S）','レバー。↑ 進む（P1〜P5）　↓ ブレーキ（B1〜B8）'),('スペース / B','レバーを まん中（N）へ / 非常ブレーキ'),('Enter（O）','ドアを あける・しめる'),('H / R','警笛 / 行きすぎた時の バック'),('V','見え方（運転席・先頭・うしろから）'),('Z / P','オート運転 / 休けい（Q で おわる）'),('G','信号を 指さし確認（＋20点）'),('L K X F C','ライト・室内灯・ワイパー・せんぷうき・日よけ'),('I T U M','車内放送・無線・ブザー・音楽')]
FX={'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),'black':pic(480,360,rect(0,0,480,360,'#000')),
 'lamp1':lamp('#30f088'),'lamp2':lamp('#ffb020'),'lamp3':lamp('#ff2818'),'lamp4':lamp('#fff4c0'),
 'beam':pic(300,160,'<defs><radialGradient id="b" cx=".5" cy=".1" r=".9"><stop offset="0" stop-color="#fff6d0"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></radialGradient></defs>'+poly('130,0 170,0 300,160 0,160','url(#b)')),
 'board':pic(100,40,rect(0,0,100,40,'#fbfbf8',2,'stroke="#50565c" stroke-width="1.5"')),
 'limit':pic(44,84,rect(20,40,4,44,'#8a8c8c')+rect(1,1,42,42,'#fbfbf8',4,'stroke="#181818" stroke-width="3"'),22,22),
 'stopm':pic(30,52,rect(13.5,14,3,38,'#d0d4d8')+poly('15,0 29,14 15,28 1,14','#f4c818','stroke="#181818" stroke-width="1.5"')+poly('15,7 22,14 15,21 8,14','#181818'),15,52),
 'ring':pic(180,96,path('M8,96 A82,86 0 0 1 172,96','none','stroke="#dce8ec" stroke-width="4" stroke-opacity=".8"'),90,96),
 'gateL1':gate_(1,1),'gateL2':gate_(1,2),'gateR1':gate_(-1,1),'gateR2':gate_(-1,2),'vend1':vend('#d82838'),'vend2':vend('#2868c8'),
 'hallend':mouth(230,74,92,'#a8a8a0','#6c6a66'),
 'visor':pic(330,70,rect(0,0,330,70,'#14301c',4,'fill-opacity=".72"')),
 'glove':pic(70,150,rect(22,84,28,66,'#1c2c50',5)+rect(20,78,32,9,'#d8b040',3)+rect(18,38,36,44,'#f6f6f2',10)+rect(38,2,11,46,'#f6f6f2',5.5)+rect(12,46,12,22,'#f6f6f2',6)+line(27,44,27,58,'#c8c8c4',1.5)+line(34,44,34,58,'#c8c8c4',1.5),43,76),
 'fan1':fan(0),'fan2':fan(1),'fan3':fan(2),'mon':mon,'mon0':cell('#40464c'),'mon1':cell('#2ac060'),'mon2':cell('#ffb020'),'mon3':cell('#ff3a2a'),
 'montx':pic(70,40,''.join(txt(t,x,y,7,'#fff',None) for t,x,y in(('ドア',19,13.5),('信号',51,13.5),('ATS',19,31.5),('非常',51,31.5)))),
 'hud1':pic(158,72,bar(0,0,158,72)+txt('ていしゃ中',112,11,7.5,'#7fd0ff',None,'start')),'hud2':pic(158,72,bar(0,0,158,72)+txt('つぎは',122,11,7.5,'#7fd0ff',None,'start')),
 'hudm':pic(170,17,bar(0,0,170,17)),'hud3':pic(112,56,bar(0,0,112,56)+txt('点',8,14,8,'#7fd0ff',None,'start')+txt('制限',71,30,6,'#7fd0ff',None,'start')),
 'hud4':pic(156,110,bar(8,0,146,110)),
 'autotag':tag('オート運転 (Z)','#40e070',104),'ruler':pic(240,16,bar(0,0,240,16)+rect(10,9,220,2,'#8a929a')+''.join(rect(59.4+i*20,5,1.2,7,'#8a929a') for i in range(-2,9))+rect(177,3,6,11,'#30d070',1)),
 'rmark':pic(12,12,poly('0,0 12,0 6,11','#ffd838','stroke="#14161c" stroke-width="1"')),
 'score':pic(240,96,bub(0,0,240,96,.88)+''.join(txt(t,14,18+i*18,11,'#a9d8ff',None,'start') for i,t in enumerate(('停車位置','時こく','乗りごこち','安全')))),
 'pause':pic(480,360,rect(0,0,480,360,'#0f1115',0,'fill-opacity=".7"')+txt('休けい',240,140,40)+bub(40,180,190,54,.95)+bub(250,180,190,54,.95)+txt('スペース  もどる',135,212,16,'#7aFFb0',None)+txt('Q  ここで おわる',345,212,16,'#ffd860',None)+txt('おわっても 点数とコインが もらえて、つぎは この駅から 運転できる',240,268,12,'#fff',None)),
 'result':pic(480,360,rect(40,24,400,284,'#0f1115',12,'fill-opacity=".84"')+hint('スペースキーで メニューへ')),
 'star1':pic(60,60,poly(star(28,12,5,30,32),'#ffd400','stroke="#a07800" stroke-width="2" stroke-linejoin="round"')),'star0':pic(60,60,poly(star(28,12,5,30,32),'#3a4048','stroke="#78808a" stroke-width="2" stroke-linejoin="round"')),
 'coin':pic(18,18,circ(9,9,8,'#ffd400','stroke="#a07800" stroke-width="1.5"')+rect(7.6,4,2.8,10,'#a07800',1)),
 'check':pic(20,20,circ(10,10,9,'#28b060')+path('M5,10 L9,14 L15,6','none','stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"')),
 'tabs':pic(480,34,rect(0,0,480,34,'#0f1115')+''.join(txt(t,60+i*120,22,14,'#c8ccd4',None) for i,t in enumerate(['1 路線','2 電車','3 設定','4 あそびかた']))),
 'tabon':pic(120,34,rect(5,29,110,4,'#28b060',2)+rect(5,3,110,26,'#fff',4,'fill-opacity=".13"')),
 'sel':pic(420,34,rect(1,1,418,32,'#fff',5,'fill-opacity=".14" stroke="#ffd400" stroke-width="2"')),
 'title':card([('まるごと電車運転士',42,'#FFD400'),('スクラッチ版',14,'#E8F0FF'),('39路線・のべ1175駅を 始発から 終点まで',15),('スペースキーで はじめる',20)]),
 'pg1':pic(480,360,bub(6,40,232,290)+rect(12,173,220,26,'#28b060',4,'fill-opacity=".55"')+hint('← → 路線　　↑ ↓ どの駅から 出発するか　　スペース 運転する')),
 'pg2':pic(480,360,bub(90,42,300,54)+bub(20,268,440,58)+hint('← → えらぶ（↑↓ 10台ずつ）　　スペース のる・買う')),
 'pg3':pic(480,360,bub(24,68,432,226,.86)+''.join(txt(t,44,96+i*36,15,'#fff',None,'start') for i,t in enumerate(['むずかしさ','さいしょの見え方','駅の放送（声）','音楽','オート運転','あいことば']))+txt('スペースで 出す・入れる',350,276,12,'#c8ccd4',None)+hint('↑ ↓ えらぶ　　スペース かえる')),
 'pg4':pic(480,360,rect(0,34,480,326,'#0f1115',0,'fill-opacity=".9"')+''.join(txt(a,18,58+i*21,12,'#ffd400',None,'start')+txt(b,130,58+i*21,12,'#fff',None,'start') for i,(a,b) in enumerate(KEYS))+txt('時こくどおりに走って、黄色い ひし形の しるしに ぴったり止まろう。',240,254,13,'#7AFFD0',None)+txt('止まる 200m 前から「あと ○m」が出る。カーブの前では 制限速度まで おとす。',240,274,12,'#fff',None)+txt('点: 停車位置400・時こく300・乗りごこち200・安全100、ぴったりは さらに200。',240,294,12,'#fff',None)+txt('運転席のスイッチは クリックでも 押せる。駅の名前と順番は 本物、景色や曲がりは ゲーム用。',240,314,11,'#c8ccd4',None)+hint('スペースで 路線えらびへ'))}
for i,(k,A) in enumerate(zip(TK,T)):
  FX[f'sky{i+1}']=sky(i);FX[f'far{i+1}']=far(i)
HI=dict(mt=0x47703a,snow=0xe6edf4,aur=0x8a98b0,des=0xcf9f64,vol=0x3b3331,aut=0xa8602c,ind=0x5a564e,candy=0xf4b0c8,moon=0x8b8b90,rain=0x3a5a32)
PT=[];PN=[]
for k in TK:
  c=HI.get(k,0x55803c)
  if c not in PT:PT.append(c);FX[f'portal{len(PT)}']=mouth(640,176,80,'#a8a49a','#7c7870',bri(c,.9))
  PN.append(PT.index(c)+1)
for m in(100,150,200,300,400,600,800):FX[f'dial{m}']=dial(m)
art=dict(FX)
for k in PM:
  n=rn(k);assert n not in art,n;art[n]=ph(k)
# ---- データ
from train_code import *
st0=[];names=[];yomi=[];gap=[];sth=[]
for q in RT:
  st0.append(len(names));n=len(q['st']);names+=q['st'];yomi+=q['yo'];hs=q['v']>=200;pl=420 if hs or q['v']>=400 else 230 if q['v']>=120 else 210;p0=210 if hs else 150 if q['v']>=120 else 130
  lo=9000 if q['v']>=400 else 5200 if hs else 1500 if q['v']>=120 else pl+470;hi=max(lo,q['gap']*(1.5 if hs else 1.7)+pl-p0)
  for i in range(n):
    gap.append(round(clamp(q['gp'][i]*100,lo,hi)/10)*10);sj=0
    while sj<len(q['sec'])-2 and i>=q['sec'][sj+1]:sj+=1
    sth.append(TI[q['ths'][sj%len(q['ths'])]])
assert len(names)==1175 and len(RT)==39 and len(TR)==69
LC=[0x28a058,0x1878c8,0xe86090,0xd84030,0x88b020,0x2c8c60,0x7040d0,0xd86020,0x3890d0,0xe87838,0x406898,0xb06030]
met=[q for q in RT if q['t']=='met' and q['col']];OPP=[]
MC=[]
for q in met:
  if q['col'] not in MC:MC.append(q['col'])
rg2=random.Random(3)
for q in RT:
  if q['t']=='met':c=[61+MC.index(q['col'])] if MC.index(q['col'])<9 else [61]
  else:
    c=[i+1 for i,t in enumerate(TR) if (t['b']==3 and i!=1 if 200<=q['v']<400 else t['b']==8 if q['v']>=400 else t['b'] not in(3,8) and i<60) and (abs(t['v']-q['v'])<90)] or [1]
  rg2.shuffle(c);OPP+=(c*6)[:6]
kd=lambda q:2
KD=[2 if k in('city','night','gal','moon') else 1 if k in('rice','mt','aut','des','vol','dino') else 3 if k=='met' else 2 for k in TK];KD=[3 if k in('city','night','met') else d for k,d in zip(TK,KD)]
car=[]
for t in TR:
  a,b,c=t['c']
  for f in(1,.5):car+=[bri(a,f),bri(b,f),0x1c2834 if f==1 else 0xf0dca0,bri(mix(a,0xc8ccd0,.72),f*.97),bri(0x8a9098,f)]
mp=lambda k:round(PM[k][4]*100,4)
def assigned(src):
  o=[]
  for n in ast.walk(ast.parse(src)):
    for t in (n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,ast.AugAssign) else []):
      if isinstance(t,ast.Name) and t.id not in o:o.append(t.id)
  return o
V={'状態':'title','ページ':1,'こま':0,'金':0,'総金':0,'路線':1,'出駅':1,'電':1,'見電':1,'設項':1,'伝':'','伝時':0,'休み':0,'途中':0,'点':0,'運賃':0,'駅数得':0,'全駅賞':0,'オート':0,'オート使':0,'星':0,'もうけ':0,'今駅':1,'次駅':2,'始駅':1,'駅元':0,'位':600,'速':0,'段':0,'制動':0,'減':1,'加':0,'時':0,'時元':0,'題':1,'題変え':0,'幕':0,'視点':1,'電種':1,'電長':200,'電長1':20,'速い線':0,'地下':0,'制限':80,'先限':0,'先限距':0,'次信':0,'信赤':0,'自動制動':0,'発車時刻':14,'開き':1,'揺':0,'灯':0,'室':0,'拭':0,'扇':0,'日よけ':0,'指時':0,'鹿':0,'鹿位':0,'鹿横':0,'相手':0,'相位':0,'相長':0,'出点':0,'点位':0,'点時':0,'点乗':0,'点安':0,'点計':0,'ずれ':0,'おくれ':0,'放送文':'','トン':0,
 '細い字':'0123456789:./-ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','柱倍':mp('pole'),'信倍':mp('sig1'),'トラス倍':mp('truss'),'車倍':mp('car1'),'電前倍':mp('t1f'),'人倍':mp('man1'),'鹿倍':mp('deer'),'扇X':-154,'扇Y':95}
HOUR=dict(city=8,night=21,eve=17.6,ind=17.4,sak=10,rice=14,snow=9,aur=22,gal=23,moon=12,met=8)
L={'設定':[1,1,1,1,1,1],'設定数':[3,3,2,2,2,1],'設名':['かんたん','ふつう','プロ','運転席','先頭','うしろから','あり','なし','','あり','なし','','つかわない','つかう',''],'ずれ表':[8,5,2.5],'灯名':['ライト 上むき','ライト 下むき','ライト 切'],'段名':['EB']+['B%d'%i for i in range(8,0,-1)]+['N']+['P%d'%i for i in range(1,6)],
 '路名':[q['n'] for q in RT],'路始':st0,'路数':[len(q['st']) for q in RT],'路題':[TI[q['t']] for q in RT],'路速':[q['v'] for q in RT],'路半径':[q['rm'] for q in RT],'路特':[q['f'] for q in RT],'路高架':[q['via'] for q in RT],'路種':[q['sd'] for q in RT],'路級':[q['lv'] for q in RT],'路色':[q['col'] or LC[i%12] for i,q in enumerate(RT)],
 '駅名':names,'駅よみ':yomi,'駅間':gap,'駅題':sth,'続き':[0]*39,'訪表':[0]*1175,'訪数':[0]*39,'星表':[0]*39,'最高':[0]*39,'持ち電':[1,1]+[0]*67,'相手表':OPP,
 '景え':KE,'景種':KV,'景尾':KS,'景率':KR,'景近':KN,'景遠':KF,'景ゆれ':KY,'絵名':[rn(k) for k in CAT],'絵倍':[mp(k) for k in CAT],
 '海':[A[4] for A in T],'坂幅':[.003 if A[4] else .026 if A[3]>30 else .012 for A in T],'宙':[1 if k=='gal' else 0 for k in TK],'チ':[1 if k=='under' else 0 for k in TK],'夜':[A[2] for A in T],'雨':[A[5] for A in T],'鹿出':[1 if k in('mt','aut','snow','rain','dino') else 0 for k in TK],'駅形':KD,'人数':[{1:16,2:42,3:72}[d] for d in KD],'坑え':PN,'時刻元':[int(HOUR.get(k,11)*3600) for k in TK],
 '色表':COL,'洞色':CAVE,'車色':car,'電名':[t['n'] for t in TR],'電形':[t['b']+1 for t in TR],'電速':[t['v'] for t in TR],'電加':[r1(t['a'],2) for t in TR],'電減':[r1(t['dc'],2) for t in TR],'電粘':[t['kn'] for t in TR],'電値':[t['pr'] for t in TR],'形名':[b['n'] for b in BD],'形長':[b['L'] for b in BD],'形両':[b['c'] for b in BD]}
for n in '区曲 区向 区高 区深 区型 区駅 区限 区許 区信 区踏 左え 左横 左大 右え 右横 右大 左え2 左横2 左大2 右え2 右横2 右大2 駅位 着表'.split():L[n]=[]
# ---- 文字の絵: 使う字を ぜんぶ集める
def strs(src):return ''.join(n.value for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Constant) and isinstance(n.value,str))
CH=set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz:./-→＋。、！？ー')
for x in [strs(DRAW),strs(LOGIC)]+[str(v) for k in L for v in L[k] if isinstance(v,str)]:CH|=set(x)
CH=sorted(c for c in CH if not c.isspace())
for c in CH:art['じ'+c]=pic(26,26,txt(c,13,20.2,20,'#fff',None))
def loc(src,extra=''):return {k:0 for k in assigned(src)+(extra+' i_').split() if k not in V and k not in BVARS}
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
def motor(put):
  n=int(R*2);b=[0.]*n
  for i in range(n):p=i/R;b[i]=(math.sin(p*220*6.2832)*.5+math.sin(p*440*6.2832+.4)*.28+math.sin(p*660*6.2832)*.16+math.sin(p*1100*6.2832)*.08)*.2*(.9+.1*math.sin(p*6*6.2832))
  return snd(put,'motor',b,2)
def roll(put):
  n=int(R*2);q=random.Random(4);lo=0.;w=[0.]*(n+4000);b=[0.]*n
  for i in range(n+4000):lo+=(q.uniform(-1,1)-lo)*.12;w[i]=lo
  for i in range(n):
    f=min(1,i/4000);b[i]=(w[i]*f+w[n+i]*(1-f) if i<4000 else w[i])*.55
  return snd(put,'roll',b,2)
mel=lambda n,ns,g=.2:(lambda put:snd(put,n,seq(ns,g,.7,'sine',.2),1.8))
SPR=[dict(name='進行',cos={'k':FX['coin']},src=FLOW,vars=loc(FLOW)),dict(name='運転',cos={'k':FX['lamp1']},src=LOGIC,vars=loc(LOGIC,'区')),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW),lists='輪z 輪s 輪比 輪X 輪Y 輪G'.split()),dict(name='モーター',cos={'k':FX['lamp2']},src=SOUND,vars=loc(SOUND),snd=[motor]),dict(name='走行音',cos={'k':FX['lamp3']},src=NOISE,vars=loc(NOISE),snd=[roll]),dict(name='放送',cos={'k':FX['lamp4']},src=VOICE)]
SPR[1]['lists']='下曲 下坂 下型 下深 踏所'.split()
songs=[('title',108,[72,0,76,79,0,76,72,0,74,0,77,81,0,77,74,0,71,0,74,79,0,74,71,0,72,76,79,84,0,79,0,0],[48,50,43,48],'triangle')]
SFX=[one('notch',(1400,0,.03,'square',.09),('n',0,.02,.1)),one('horn',(392,0,.75,'sawtooth',.11),(494,0,.75,'sawtooth',.1),(294,0,.75,'triangle',.14)),one('chime',(988,0,.5,'sine',.2),(784,.28,.7,'sine',.2)),one('chime2',(880,0,.22,'triangle',.18),(880,.25,.22,'triangle',.18),(880,.5,.22,'triangle',.18)),one('warn',(1800,0,.12,'square',.09),(1800,.18,.12,'square',.09),(1800,.36,.2,'square',.09)),one('over',(1200,0,.12,'square',.07)),one('buzz',(180,0,.35,'square',.12)),one('joint',('n',0,.05,.16),(90,0,.06,'triangle',.18),('n',.09,.05,.13),(85,.09,.06,'triangle',.15)),one('ding',(1560,0,.3,'triangle',.12),(1170,0,.3,'sine',.08)),one('pass',('n',0,1.3,.3),(140,0,1.2,'sawtooth',.07,.7)),one('win',(784,0,.14,'triangle',.18),(988,.1,.14,'triangle',.18),(1175,.2,.14,'triangle',.18),(1568,.3,.5,'triangle',.18)),
 mel('mel1',[76,79,84,83,79,76,79,84,88,84]),mel('mel2',[72,77,81,84,81,77,79,82,86,84],.21),mel('mel3',[79,83,86,91,86,83,84,79,76,72],.19)]
bn={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))}
GAME=dict(vars=V,lists=L,sprites=SPR,banners=bn,backdrops={'線路':pic(480,360,rect(0,0,480,360,'#20242c'))},mon=[],lmon=[],songs=songs,sfx=SFX,ext=['pen','text2speech'],tts='ja',
 about='まるごと電車運転士 スクラッチ版\n\n↑ ↓ レバー（進む・ブレーキ）　スペース まん中（N）　B 非常ブレーキ\nEnter ドア　H 警笛　R バック　V 見え方　Z オート運転　P 休けい\n\n39路線・のべ1175駅。駅の名前と順番は本物、景色や線路の曲がりは ゲーム用。電車は オリジナル。ファンが作ったもので、鉄道会社の公式のものではありません。\n\n改造のヒント\n・電車の速さや加速: リスト「電速」「電加」「電減」\n・ねだん: リスト「電値」\n・お金: 変数「金」\n・駅の名前: リスト「駅名」「駅よみ」「駅間」（m）\n・絵は「画面」、運転と線路づくりは「運転」スプライト')
if __name__=='__main__':build(H+'/../train-driver.sb3',GAME);print('字',len(CH),'けしき',len(CAT))
