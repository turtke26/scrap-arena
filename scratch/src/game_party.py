"""ドタバタ！100人サバイバル スクラッチ版。写真(party-art.zip)は ブラウザ版の 3D モデルを うつしたもの。
コースは 下の SG（部品）を ならべて 作る。数字は ブラウザ版と 同じ。"""
from common import *
import re
H=os.path.dirname(os.path.abspath(__file__))
Z_=zipfile.ZipFile(H+'/party-art.zip');META=json.loads(Z_.read('meta.json'));PM=META['pics'];CO=META['co'];STG=META['st']
from party_code import FLOW,LOGIC,DRAW,CH
GOLD='#ffd23f';INKP='#2c1b4d';HOT='#ff5d8f';MINT='#28c7a5'
rn=random.Random(7);r3=lambda v:round(v,3)
PALS=dict(candy='#ff9ec4 #ffe08a #8fe3ff #ff5d8f #ffffff #8fdcff #c9f0ff',mint='#7fe0c0 #fff3b0 #ff9a7a #28a98c #ffffff #9fe8f0 #d8fbf5',sunset='#ffb27a #ff7f9a #ffe6a0 #c2508a #fff0dc #ff9f8a #ffd9b8',night='#8f7bff #5fd0ff #ff9ad5 #5a3fc9 #e6dcff #3a2f7a #6a56b8',jungle='#8fd66a #ffd96a #ff9f5a #4a9a4a #fff6d0 #8fe0d0 #d6f6dc',ice='#c8ecff #8fc8ff #ffffff #4d9bff #ffd0e6 #9fd0ff #e2f4ff',lava='#8a6a78 #ffb04a #ff7a5a #c2333f #ffe0b0 #7a3a4a #d88a6a',toy='#ff6a5a #4db0ff #ffd84a #4ac06a #ffffff #ffe9b8 #fff6e0')
PN=list(PALS);PV={k:v.split() for k,v in PALS.items()}
COL=[]
for k in PN:COL+=PV[k][:5]
TB=len(COL);COL+=['#ff5a4a','#ff4f64','#4d8dff','#ffd23f','#3fc96a','#b06aff','#ff9a2e','#d8f6ff','#222233'] # TB+1..: きえるタイル・色あわせ6色・氷・黒
ICE=TB+8;BLK=TB+9
ci=lambda p,i:PN.index(p)*5+i+1
BX={k:[] for k in 'x z w d 上 厚 種 色 a b c 危 丸'.split()};BI=[0];BAND=[];BIDX=[0,0,0];BB=[0];RT=[];RI=[0];LN=[];LI=[];CPS=[];CI=[0]
BL={k:[] for k in 'x y z r 種 a b'.split()};BLI=[0];BR={k:[] for k in 'x y z 長 速'.split()};BRI=[0];IT={k:[] for k in 'xyz'};ITI=[0];FA={k:[] for k in 'z y d p'.split()};FI=[0];MV=[];MI=[0]
END=[];TOP=[];GRID=[];GH=[];GL=[]
class S:
  def __init__(s,k,pal):s.k=k;s.p=pal;s.Z=0;s.Y=0;s.b=[];s.w=[];s.cp=[];s.bl=[];s.br=[];s.it=[];s.fa=[];s.fz=0
  def c(s,i):return ci(s.p,i)
  def bx(s,x,y,z,w,h,d,c,kd=1,a=0,b=0,cc=0,hz=0,rd=0):s.b.append([x,z,w/2,d/2,y,h,kd,c,a,b,cc,hz,rd]);return len(s.b)
  def wp(s,z,l=(0,),w=3,q=0,p=0,dr=0):s.w.append((z,w,q,p,dr,list(l)))
  def fl(s,n,w=22,kd=1,c=None):s.bx(0,s.Y,s.Z-n/2,w,2,n,c or s.c(0),kd)
  def ckp(s):s.cp.append((s.Z-2,s.Y))
  def rail(s,n,w):
    for x in(-1,1):s.bx(x*(w/2+.4),s.Y+1.2,s.Z-n/2,.8,3.2,n,s.c(3))
  def start(s):
    s.fl(30,26);s.rail(30,26)
    s.bx(0,s.Y+.06,s.Z-28,24,.06,1,s.c(4),14);s.cp.append((s.Z-10,s.Y));s.wp(s.Z-28,(-8,0,8),4);s.Z-=30
  def rest(s,l=12):
    s.fl(l);s.ckp()
    for x in(-7,0,7):s.it.append((x,s.Y+.8,s.Z-l/2))
    s.wp(s.Z-l+2,(-6,0,6),4);s.Z-=l
  def gaps(s,n=5):
    for i in range(n):
      s.Z-=4;L=(-6,6) if i%2 else(-9,0,9)
      for x in L:s.bx(x,s.Y+(i%3)*.5,s.Z-3.2,5.6,2,6.4,s.c(1+i%2))
      s.wp(s.Z-4.4,L,1.4);s.Z-=6.4
    s.Z-=3.6
  def bars(s,n=3):
    for i in range(n):
      s.fl(17);s.bx(0,s.Y+2,s.Z-8.5,1.8,2,1.8,s.c(3),12.5,rd=1);s.br.append((0,s.Y+.95,s.Z-8.5,10,(1 if i%2 else -1)*(1.25+i*.25)*57.3))
      s.wp(s.Z-4,(-7,7),3);s.wp(s.Z-15,(-7,7),3);s.Z-=17
  def hammers(s,n=4):
    l=n*8+4;s.fl(l,9)
    for i in range(n):s.bl.append((0,s.Y,s.Z-6-i*8,1.9,1,1.7+i*.12,i*1.3))
    s.wp(s.Z-l+2,(-2,0,2),1.5);s.Z-=l
  def doors(s,n=3):
    for i in range(n):
      s.fl(13);z=s.Z-9;L=[];f=0
      s.bx(0,s.Y+4,z,22.8,.7,1.1,s.c(3))
      for k in range(6):s.bx(-11+k*4.4,s.Y+3.6,z,.7,3.6,1,s.c(3))
      for k in range(5):
        x=-8.8+k*4.4;L.append(x);q=s.bx(x,s.Y+3.2,z,3.7,3.2,.7,s.c(1),8,0,2 if i==n-1 else 3,1 if k==0 else 0);f=f or q
      s.wp(z-1.6,L,.7,dr=f);s.wp(s.Z-12,(-7,0,7),3);s.Z-=13
  def movers(s,n=4):
    s.Z-=3
    for i in range(n):
      q=.9+i*.1;p=i*2
      for o in(-1,1):s.bx(o*6,s.Y,s.Z-3.6,7,1.6,7.2,s.c(1+i%2),5,q,p,4.6)
      s.wp(s.Z-5.4,(-6,6),1,q,p);s.Z-=10.4
  def boulders(s):
    l=38;h=8;s.bx(0,s.Y,s.Z-l/2,18,2,l,s.c(0),4,h/l)
    for x in(-1,1):s.bx(x*9.4,s.Y+1.2,s.Z-l/2,.8,3.2,l,s.c(3),4,h/l)
    for i in range(4):s.bl.append((0,s.Y,s.Z,1.7,2,i,0))
    s.wp(s.Z-l*.5,(-6,0,6),2.5);s.Y+=h;s.wp(s.Z-l+.5,(-6,0,6),2.5);s.Z-=l
  def belts(s):
    l=34
    for i in range(4):s.bx(-8.25+i*5.5,s.Y,s.Z-l/2,5.3,2,l,s.c(2 if i%2 else 1),3,4.5 if i%2 else -3)
    for i in range(3):s.bx(-5+i*5,s.Y+1.6,s.Z-9-i*8,6,1.6,1.4,s.c(3))
    s.wp(s.Z-l/2,(-8,2.8),1.5);s.wp(s.Z-l+1,(-8,2.8),1.5);s.Z-=l
  def fans(s):
    l=40;s.fl(l,11)
    for i in range(3):s.fa.append((s.Z-4-i*12,s.Y,1 if i%2 else -1,i*1.7))
    s.wp(s.Z-l/2,(0,),2);s.wp(s.Z-l+2,(0,),2);s.Z-=l
  def discs(s,n=3):
    s.Z-=2
    for i in range(n):
      z=s.Z-7.5;d=1 if i%2 else -1;x=2.5 if i%2 else -2.5;s.bx(x,s.Y,z,15,1.6,15,s.c(1+i%2),10,.9*d,rd=1)
      for o in(0,math.pi):s.bx(x,s.Y+1.5,z,1.8,1.5,1.8,s.c(3),13,o,.9*d,x)
      s.wp(z,(x,),2.2);s.wp(s.Z-13.6,(x,),1);s.Z-=17.8
  def pads(s):
    s.fl(12)
    for x in(-7,0,7):s.bx(x,s.Y+.35,s.Z-9,4.8,.7,4.8,s.c(3),9,23,rd=1)
    s.wp(s.Z-8.6,(-7,0,7),.5);s.Z-=12;s.Y+=6;s.fl(12);s.wp(s.Z-6,(-7,0,7),2);s.Z-=12
  def pistons(s,n=4):
    l=n*7+5;s.fl(l,13)
    for i in range(n):d=1 if i%2 else -1;s.bx(d*13.5,s.Y+3,s.Z-6-i*7,9,2.6,3.2,s.c(2),6,i*1.9,d,hz=1)
    s.wp(s.Z-l+2,(-3,0,3),2);s.Z-=l
  def crush(s,n=4):
    l=n*7+5;s.fl(l,16)
    for i in range(n):
      for x in(-4,4):s.bx(x,s.Y+7,s.Z-6-i*7,7.6,3,3.6,s.c(3),7,i*1.1+(.9 if x>0 else 0),s.Y,hz=1)
    s.wp(s.Z-l/2,(-4,4),2);s.wp(s.Z-l+2,(-4,4),2);s.Z-=l
  def ice(s):
    l=38;s.fl(l,20,2,ICE)
    for i in range(9):s.bx(-7+(i%3)*7+(3 if i//3%2 else -1),s.Y+1.8,s.Z-7-i//3*10,2.8,1.8,2.8,s.c(2),12,rd=1)
    s.wp(s.Z-l/2,(-8,-2,5,9),.8);s.wp(s.Z-l+2,(-7,0,7),2.5);s.Z-=l
  def sway(s,n=3):
    for i in range(n):s.Z-=2.6;s.bx(0,s.Y,s.Z-6.5,8,1,13,s.c(1+i%2),11,1+i*.2,i*1.5);s.wp(s.Z-12,(0,),1);s.Z-=13
    s.Z-=2.4
  def maze(s):
    l=40;s.fl(l)
    for i in range(4):s.bx(4 if i%2 else -4,s.Y+3,s.Z-6-i*9,14,3,1.2,s.c(3));s.wp(s.Z-6.4-i*9,(-7.5 if i%2 else 7.5,),1.6)
    s.wp(s.Z-l+2,(0,),5);s.Z-=l
  def steps(s,n=6):
    for i in range(n):s.Y+=1.5;s.bx(-3 if i%2 else 3,s.Y,s.Z-3,16,3,6,s.c(i%3));s.wp(s.Z-3.6,(-3 if i%2 else 3,),5);s.Z-=6
  def finish(s):
    l=34;s.fl(l,26);s.rail(l,26);s.fz=s.Z-8
    for i in range(12):s.bx(-11+i*2,s.Y+.06,s.fz,2,.06,1.6,BLK if i%2 else s.c(4),14)
    for x in(-12,12):s.bx(x,s.Y+10,s.fz,1.2,10,1.2,s.c(3))
    s.bx(0,s.Y+12,s.fz,26,3,1.4,s.c(4),14)
    s.wp(s.Z-30,(-9,-4,0,4,9),2);s.Z-=l
  def pit(s,h,cs,r,big,c1):
    for x in(-h-.4,h+.4):s.bx(x,3,0,.8,6,2*h+2,s.c(3))
    s.bx(0,3,-h-.4,2*h+2,6,.8,s.c(3));s.bx(0,1.4,h+.4,2*h+2,4.4,.8,s.c(3))
RACE=[r['L'] for r in STG if r['t']=='race']
for k,st_ in enumerate(STG):
  s=S(k+1,st_['pal']);g=(0,0,1)
  if st_['t']=='race':
    s.start()
    for q in st_['L']:getattr(s,q)()
    s.rest(10);s.finish()
  elif k==17:
    s.start();s.steps(5);s.pads();s.steps(5);s.gaps(3);s.pads();s.steps(6);s.bars(1);s.pads();s.steps(7);s.pads();s.fl(40,26);s.rail(40,26);s.wp(s.Z-20,(-9,-4,0,4,9),4);s.wp(s.Z-36,(-9,-4,0,4,9),4);s.fz=s.Z-38
  elif k==10:s.bx(0,0,0,42,3,42,s.c(0),1,rd=1);s.bx(0,3,0,3.2,3,3.2,s.c(3),12.5,rd=1);s.br+=[(0,.95,0,21,49),(0,4,0,21,-30)]
  elif k==11:
    for l in range(3):
      for j in range(-4,5):
        for i in range(-4,5):s.bx(i*4.2,-l*9,j*4.2,4.05,.9,4.05,s.c((l+((i+j)&1)*3)%5),15)
    g=(4.2,4,3)
  elif k==12:
    for j in range(6):
      for i in range(6):s.bx(-16+i*6.4,0,-16+j*6.4,6.2,1.6,6.2,TB+2,15)
    g=(6.4,2.5,1)
  elif k==13:s.bx(0,0,0,30,3,17,s.c(0))
  elif k==14:
    for j in range(-4,5):
      for i in range(-4,5):s.bx(i*4.6,0,j*4.6,4.5,2,4.5,s.c((i+j)&1),15 if math.hypot(i,j)<4.9 else 0)
    g=(4.6,4,1)
  elif k==15:s.bx(0,0,0,44,3,44,ICE,16,rd=1);s.bl+=[(0,2,0,2,3,i*2.1,0) for i in range(3)]
  elif k==16:s.bx(0,0,0,38,3,38,s.c(0))
  elif k==18:s.bx(0,0,0,44,3,44,s.c(0),1,rd=1)
  elif k==19:s.bx(0,0,0,38,2,38,s.c(0),17);s.bl+=[(0,2,0,1.7,5,i*1.57,0) for i in range(4)]
  elif k==20:
    s.bx(0,0,0,48,3,48,s.c(0));s.pit(24,0,0,0,0)
    for x,z in((-12,-12),(12,-12),(-12,12),(12,12)):s.bx(x,2,z,8,2,8,s.c(1));s.bx(x*.42,.4,z,3.6,.8,3.6,s.c(3),9,19,rd=1)
    s.bx(0,4.4,0,9,4.4,9,s.c(2))
    for a in range(4):s.bx(math.cos(a*math.pi/2)*8,.4,math.sin(a*math.pi/2)*8,3.2,.8,3.2,s.c(3),9,22,rd=1)
  elif k==21:
    s.bx(0,0,0,52,3,52,s.c(0));s.pit(26,0,0,0,0)
    for i in range(8):a=i*math.pi/4;s.bx(math.cos(a)*15,2.2,math.sin(a)*15,4,2.2,4,s.c(1+i%2))
    s.bx(0,.4,0,5.2,.8,5.2,s.c(3),9,24,rd=1)
  GRID.append(g[0]);GH.append(g[1]);GL.append(g[2]);assert len(s.b)<=300,(k,len(s.b))
  # 床を 先に かくと 上のものが かくれない: 同じ所なら 厚い床が 先
  nb=int((32-(s.Z if s.Z else -40))//4)+4;ban=[[] for _ in range(nb)]
  for i,q in enumerate(s.b):
    z,d,kd=q[1],q[3],q[6]
    if kd in(5,6,7,11):MV.append(i+1)
    if kd==13:MV.append(i+1);d=6.5
    if kd==14:continue
    if g[0]:continue
    for j in range(max(0,int((32-z-d-.8)//4)),min(nb-1,int((32-z+d+.8)//4))+1):ban[j].append(i+1)
  MI.append(len(MV))
  for q in ban:BAND.append(len(BIDX));BIDX+=q
  BAND.append(len(BIDX));BB.append(len(BAND))
  for q in s.b:
    q[6]=12.5 if q[6]==12.5 else q[6]
    for l,v in zip(BX.values(),q):l.append(r3(v))
  BI.append(len(BX['x']))
  for z,w,q,p,dr,l in s.w:RT.append((r3(z),w,q,p,dr));LI.append(len(LN));LN+=l
  RI.append(len(RT))
  for z,y in s.cp:CPS.append((r3(z),r3(y)))
  CI.append(len(CPS))
  for D_,I_,src in((BL,BLI,s.bl),(BR,BRI,s.br),(IT,ITI,s.it),(FA,FI,s.fa)):
    for q in src:
      for l,v in zip(D_.values(),q):l.append(r3(v))
    I_.append(len(next(iter(D_.values()))))
  END.append(r3(s.fz));TOP.append(r3(s.Y))
LI.append(len(LN))
# ---------------- 絵
art={}
for k,x in PM.items():art[k]=(Z_.read(k+'.png'),x[2],x[3])
for i in range(22):art[f'st{i+1}']=(Z_.read(f'st{i+1}.jpg'),240,180)
art['title_bg']=(Z_.read('title.jpg'),240,180)
inkst=lambda c=INKP,w=3:f'stroke="{c}" stroke-width="{w}"'
big2=lambda t,z,c,w=440:pic(w,z*1.6,txt(t,w/2,z*1.15,z,c,INKP,ow=z*.24))
HELP=[('100人 → 60人 → 30人 → 12人 → 1人。4回戦を 勝ちぬいて、王様に なろう。',12),('【1人】 矢印キー か WASD … 走る　スペース … ジャンプ',12.5),('C … とびこみ　F … アイテムを 使う',12.5),('【2人】 1P … WASD・スペース・C・F　2P … 矢印・M・N・B',12.5),('（2P は M ジャンプ、N とびこみ、B アイテム）',12),('Z … オート　P … 一時停止',12.5),('ピンクの箱を とると アイテム。巨大化や ロケットなど 8種類。',12.5),('ジャンプの あとに とびこむと 遠くまで とどく。',12.5),('とびこみで ぶつかると、相手を つきとばせる。',12.5),('レースで 落ちても やりなおせる。生きのこりは 落ちたら おしまい。',12)]
def sky(p,w=480):
  a,b=PV[p][5],PV[p][6];return pic(w,360,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b}"/><stop offset=".3" stop-color="{a}"/><stop offset="1" stop-color="{mix(a,b,.35)}"/></linearGradient></defs>'+rect(0,0,w,360,'url(#g)'))
def ball(c):
  return pic(100,100,f'<defs><radialGradient id="b" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{mix(c,"#ffffff",.25)}"/><stop offset=".6" stop-color="{c}"/><stop offset="1" stop-color="{mix(c,"#000000",.35)}"/></radialGradient></defs>'+circ(50,50,49,'url(#b)')+path('M14 30 Q50 52 86 30 L80 20 Q50 40 20 20 Z','#ffffff','fill-opacity=".45"')+path('M10 66 Q50 88 90 66 L84 76 Q50 98 16 76 Z','#ffffff','fill-opacity=".35"'))
def rnd_(w,h,c,s,r=12,sw=3,op=1):return pic(w,h,rect(sw/2,sw/2,w-sw,h-sw,c,r,f'fill-opacity="{op}" stroke="{s}" stroke-width="{sw}"'))
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':pic(460,150,txt('ドタバタ！',230,60,56,'#ffffff',INKP,ow=14)+txt('100人サバイバル',230,126,56,GOLD,INKP,ow=14)),
 'start':big2('スペースキーで はじめる',22,'#ffffff',360),
 'help':pic(480,360,rect(0,0,480,360,'#8fdcff')+rect(8,8,464,344,'#ffffff',20,inkst('#d9ccf5',4))+txt('あそびかた',240,48,26,'#c2336a',None)+''.join(txt(t,240,84+i*25,z,INKP,None) for i,(t,z) in enumerate(HELP))+txt('スペースで もどる',240,341,14,'#7a6b9c',None)),
 'back2':pic(480,360,rect(0,0,480,360,'#6cc8ee')+rect(0,0,480,34,INKP,0)),'menu':rnd_(224,244,'#ffffff','#d9ccf5',22,3,.92),
 'row0':rnd_(204,34,'#f3edff','#d9ccf5',14,2),'row1':rnd_(204,34,GOLD,'#c98d00',14,3),'sr0':rnd_(130,24,'#ffffff','#d9ccf5',8,2),'sr1':rnd_(130,24,GOLD,'#c98d00',8,2.5),'fr0':rnd_(45,40,'#ffffff','#d9ccf5',9,2),'fr1':rnd_(45,40,'#fff0b8','#c98d00',9,3),
 'go':bt('出場（スペース）',170,36,GOLD,16),'intro':rnd_(360,108,'#ffffff','#d9ccf5',22,3,.94),'top':rnd_(170,28,'#ffffff','#d9ccf5',13,2,.94),'ms':rnd_(196,54,'#ffffff',INKP,14,3),'it':rnd_(46,46,'#ffffff','#d9ccf5',12,2.5,.94),
 'pause':pic(300,150,rect(2,2,296,146,'#ffffff',22,inkst('#d9ccf5',4))+txt('一時停止',150,50,28,'#c2336a',None)+txt('スペース か P　つづける',150,88,15,INKP,None)+txt('Q　やめて もどる',150,116,15,INKP,None)),
 'result':rnd_(400,260,'#ffffff','#d9ccf5',26,4,.96),
 'sh1':pic(100,38,elli(50,19,49,18,'#1c1038','fill-opacity=".3"')),'sh2':pic(100,60,elli(50,30,49,29,'#1c1038','fill-opacity=".3"')),
 'pd1':pic(100,48,elli(50,26,49,20,'#8a1f4a')+elli(50,20,49,19,HOT)+elli(50,20,33,12.5,'#ffd0e0')+elli(50,20,18,7,HOT)),'pd2':pic(100,70,elli(50,40,49,29,'#8a1f4a')+elli(50,31,49,29,HOT)+elli(50,31,33,19.5,'#ffd0e0')+elli(50,31,18,10.5,HOT)),
 'cy':pic(100,118,path('M1 22 L1 96 A49 20 0 0 0 99 96 L99 22 Z','#ff8ab0')+path('M1 44 L1 66 A49 20 0 0 0 99 66 L99 44 A49 20 0 0 1 1 44 Z','#ffffff')+elli(50,22,49,20,'#ffd0e0'),50,96),
 'cl':pic(120,56,elli(38,32,36,20,'#ffffff')+elli(76,28,40,25,'#ffffff')+elli(60,42,50,12,'#e6f2ff')),'fn':pic(70,90,elli(35,45,33,43,INKP)+elli(35,45,27,36,'#ffffff')+''.join(elli(35+math.cos(a)*12,45+math.sin(a)*17,9,13,HOT) for a in(.5,2.6,4.7))+circ(35,45,6,INKP))})
for i,p in enumerate(PN):art[f'sk{i+1}']=sky(p);art[f'sh_{i+1}']=sky(p,238);art[f'ba{i+1}']=ball(PV[p][3])
for i,c in enumerate((HOT,MINT)):art[f'mk{i+1}']=pic(100,80,poly('6,6 94,6 50,74',c,'stroke="#ffffff" stroke-width="9" stroke-linejoin="round"'))
PW=[('巨大化','#ff5d5d',7),('ロケット','#ff9a2e',3),('バネ足','#5bbf48',8),('てつのもち','#7a859c',8),('ふわふわ','#ff7fc4',9),('ドカン','#3a3548',.1),('おばけ','#9c88f0',6),('かみなり','#e0a800',.1)]
IC=[circ(20,22,13,'#fff')+circ(20,9,6,'#fff'),poly('20,3 29,16 29,30 11,30 11,16','#fff')+poly('14,31 26,31 20,38','#ffe08a'),path('M11 34 L29 29 L11 24 L29 19 L11 14 L29 8','none','stroke="#fff" stroke-width="4" stroke-linejoin="round"'),rect(7,9,26,24,'#fff',6)+circ(14,16,2,'#7a859c')+circ(26,16,2,'#7a859c')+circ(14,27,2,'#7a859c')+circ(26,27,2,'#7a859c'),elli(20,15,13,12,'#fff')+line(20,27,20,37,'#fff',2),circ(19,23,12,'#fff')+line(27,14,32,7,'#ffb52e',3),path('M8 34 L8 18 A12 13 0 0 1 32 18 L32 34 L26 29 L20 34 L14 29 Z','#fff')+circ(16,18,2.4,'#9c88f0')+circ(25,18,2.4,'#9c88f0'),poly('23,2 9,22 19,22 15,38 32,16 21,16','#fff')]
for i,(n,c,t) in enumerate(PW):art[f'p{i+1}']=pic(40,40,rect(0,0,40,40,c,9)+IC[i])
# ---------------- リスト
W=lambda k:[r[k] for r in STG];T_={'race':1,'surv':2,'climb':3,'pts':4}
pr=lambda i:0 if i<2 else 100+i*20 if i<8 else 300+(i-8)*45 if i<34 else 1500+(i-34)*130 if i<56 else -1 if i==59 else 5000+(i-56)*2500
cm=lambda k:r3(PM[k][4]*100)
p2=lambda a:''.join('%02d'%(q+1) for q in a)
POOL=[p2([0,1,2,3,4,5,6,7]),p2([10,12,13,17,20,21,5,7,8]),p2([8,9,12,13,14,16,17,18,19,21]),p2([10,11,14,15,18,19])]
EMP='玉x 玉y 玉z 玉0x 玉0y 玉0z 玉r 玉種 玉a 玉b 玉vx 玉vz 玉転 棒x 棒y 棒z 棒長 棒速 棒角 品x 品y 品z 品t 割れ 波z 波速 波低 波形 印x 印z 印r 印t 輪x 輪z 輪r 輪v コx コy コz コ値 雷x 雷y 雷z 雷t 粒x 粒y 粒z 粒vx 粒vy 粒vz 粒大 粒t 粒T 粒色 粒g 使升 出た 列'.split()
L={k:[] for k in EMP}
L.update({'持ち':[1,1]+[0]*58,'着た':[1,2],'服値':[pr(i) for i in range(60)],'服名':[c[0] for c in CO],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'順位':[100,100],'出番':POOL,
 '面名':W('n'),'面文':W('d'),'面種':[T_[t] for t in W('t')],'面柄':[PN.index(p)+1 for p in W('pal')],'面秒':[r.get('lim',0) for r in STG],'面通':[30 if r['t'] in('race','pts') else 1 for r in STG],'面格':GRID,'面格半':GH,'面格層':GL,'面終':END,'面頂':TOP,'種名':['レース','生きのこり','生きのこり','あつめる'],'回名':['1回戦','2回戦','3回戦','決勝戦'],
 '色名':['あか','あお','きいろ','みどり','むらさき','オレンジ'],'品名':[p[0] for p in PW],'品秒':[p[2] for p in PW],'目次':['1人で 出場','2人で 出場','れんしゅう','きせかえ','あそびかた','あいことば'],
 '色A':COL,'色B':[mix(c,'#000000',.07) if c!='#ffffff' else '#e8e4f6' for c in COL],'色C':[mix(c,'#2c1b4d',.26) for c in COL],'色D':[mix(c,'#2c1b4d',.4) for c in COL],'色数':[int(c[1:],16) for c in COL],'棒色':[i*5+2 for i in range(8)],
 '図箱':BI,'図帯':BB,'帯頭':BAND,'帯箱':BIDX,'図路':RI,'路z':[r[0] for r in RT],'路幅':[r[1] for r in RT],'路q':[r[2] for r in RT],'路p':[r[3] for r in RT],'路扉':[r[4] for r in RT],'路道':LI,'道x':LN,'図点':CI,'点z':[c[0] for c in CPS],'点y':[c[1] for c in CPS],
 '図玉':BLI,'図棒':BRI,'図品':ITI,'図風':FI,'図動':MI,'動箱':MV,'升頭':[0]*1600,'升次':[0]*100,'合':[0]*100,'跳t':[0,0],'突t':[0,0],'使t':[0,0],'眼x':[0,0],'眼y':[0,0],'眼z':[0,0],'頭':[0]*300,'次':[0]*1000,
 '雲x':[rn.uniform(-120,120) for _ in range(16)],'雲z':[i*10.6 for i in range(16)],'雲大':[rn.uniform(18,36) for _ in range(16)],
 '音名':['boom','bigboom','hit','jump2','slash','spring','get','lose','win','form','ui','warn','zap','brk'],'音時':[0]*14})
L['雲x']=[r3(v) for v in L['雲x']];L['雲大']=[r3(v) for v in L['雲大']]
L.update({'元箱'+k:v for k,v in BX.items()});L.update({'元玉'+k:v for k,v in BL.items()});L.update({'元棒'+k:v for k,v in BR.items()});L.update({'元品'+k:v for k,v in IT.items()});L.update({'風'+k:v for k,v in FA.items()})
for k in list(BX)+['vx','vy','vz','傾','t']:L['箱'+k]=[0]*300
for k in CH:L['子'+k]=[0]*100
names=lambda s:{n.id for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Name)}
V={'状態':'title','こま':0,'選':1,'札':1,'行':1,'服選':1,'服人':1,'人':1,'金':0,'勝数':0,'遊数':0,'面':1,'回':1,'練':0,'自動':0,'通る':60,'勝':0,'相':1,'経':0,'時':0,'残':100,'自残':1,'色基':TB+1,'格子':3,'格層':1,'応援':0,'応援t':0,'cx':0,'cy':0,'cz':0,'命文':'','命色':0,'文1':'','文2':'','文t':0,'文T':0,'溶':-99,'カメラ初':0,'新服':0,'もらい':0,'よい順':100,'細い字':'0123456789:./-+%ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ',
 '子比':cm('m1_00'),'王比':cm('bs0'),'箱比':cm('bx'),'コ比':cm('cn'),'尾比':cm('tl0')}
DRAW+=TEXT
AS={k:set(assigned(s)) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))};US={k:names(s) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))}
for a in 'fld':
  for b in 'fld':
    if a!=b:
      for n in AS[a]&US[b]:
        if n not in V and n not in BVARS and n not in AS[b]:V[n]=0
glyphs(art,[FLOW,LOGIC,DRAW],{k:L[k] for k in('服名','面名','面文','種名','回名','色名','品名','目次')})
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',112,[72,0,76,0,79,0,76,74,72,0,69,0,67,0,0,0],[48,45,41,43],'triangle'),song('race',150,[72,76,79,0,84,0,79,76,77,81,84,0,81,79,77,0],[48,48,53,55],'square'),song('final',168,[69,72,76,0,81,0,76,72,74,77,81,0,77,76,71,0],[45,45,41,43],'square')]
GS=[one('jump2',(420,0,.14,'triangle',.2,1.9)),one('spring',(260,0,.32,'triangle',.25,3.6)),one('brk',('n',0,.2,.2),(180,0,.1,'square',.1,.5))]
DUP={'jump2','spring','brk'}
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
import kit
SPR=[dict(name='旗',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='もちっ子',cos=dot(HOT),src=LOGIC,vars=loc(LOGIC)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'空':pic(480,360,rect(0,0,480,360,'#8fdcff'))},mon=[],lmon=[],songs=songs,sfx=SFX+GS[:1],
 about='ドタバタ！100人サバイバル スクラッチ版\n\n100人の もちっ子が いっせいに 走る、勝ちぬきゲーム。100人→60人→30人→12人→1人の 4回戦。22ステージ、アイテム8種、きせかえ60種、2人プレイ。\n\n1人: 矢印か WASD 走る　スペース ジャンプ　C とびこみ　F アイテム\n2人: 1P=WASD・スペース・C・F　2P=矢印・M・N・B\nZ オート　P 一時停止')
if __name__=='__main__':
  build(H+'/../party-survival.sb3',GAME)
