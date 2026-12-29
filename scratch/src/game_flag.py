"""赤青フラッグ大戦 スクラッチ版。赤軍と青軍、あわせて400人の 旗とり合戦。
写真(flag-art.zip)は ブラウザ版の 3D モデルを うつしたもの。戦場・銃・乗り物の 数字も 同じデータ。"""
from common import *
import re,heapq
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/flag-art.zip');MP=M['maps'];WP=M['WP'];VT=[M['VT'][k] for k in('quad','jeep','apc','tank','heli')]
from flag_code import FLOW,LOGIC,DRAW,ALL
GOLD='#ffd23f';PAN='#16202e';TXT='#f4f7fb';OFF='#7a8696'
rn=random.Random(5);r3=lambda v:round(v,3);css=lambda c:'#%02x%02x%02x'%tuple(max(0,min(255,int(v))) for v in c)
cm=lambda k:r3(PM[k][4]*100)
# ---------------- 戦場の データ
PAL=[]
def color(c):
  c=css(c)
  if c not in PAL:PAL.append(c)
  return PAL.index(c)+1
BX={k:[] for k in 'x z w d 下 上 命 種 親 色 屋'.split()};BI=[0];TX=[[],[],[],[]];TI_=[0];SL=[[],[],[],[],[]];SI=[0];RO=[[],[],[],[]];RI=[0];PATH=[];FX=[];FZ=[];FN=[]
KT={'palm':1,'cactus':2,'pine':3,'oak':4,'dead':5}
def boxes(m):
  o=[];par=0
  def add(x,z,w,d,a,b,hp,kd,pa,c,rf=0):o.append([r3(x),r3(z),r3(w),r3(d),r3(max(0,a)),r3(b),hp,kd,pa,color(c),rf])
  L=[b for b in m['box'] if b[7]];i=0
  while i<len(L):
    x,z,w,d,a,b,hp,nv,c,mt=L[i]
    if hp==240 and abs(b-.35)<.06:add(x,z,w,d,0,1.05,500,1,0,c);i+=3;continue
    add(x,z,w,d,a,b,hp,1,0,c);i+=1
  for q in m['bd']:
    if not q['p']:
      add(q['x'],q['z'],q['w'],q['d'],0,q['h'],500+q['N']*8,2,0,q['c'],color(q['rf']) if q['rf'] else 0);continue
    par+=1;P=q['p']
    if q['w']==4:
      c=P[0][7];add(q['x'],q['z'],2.2,2.2,0,5.9,900,1,par,c);add(q['x'],q['z'],3.8,3.8,5.9,7,900,1,par,[v*1.1 for v in c]);add(q['x'],q['z'],.5,.5,7,8.7,900,1,par,c);add(q['x'],q['z'],4.4,4.4,8.7,9,900,1,par,P[-1][7] if 0 else (76,90,68))
    elif len(P)<12:
      for b in P:add(b[0],b[1],b[2],b[3],b[4],b[5],1500,1,par,b[7])
    else:
      for k,(w,y0,y1) in enumerate(((2.4,0,5.2),(1.8,5.2,10.4),(1.2,10.4,15.6))):add(q['x'],q['z'],w,w,y0,y1,1300,1,par,(138,74,58) if k%2==0 else (200,196,188))
      add(q['x'],q['z'],3.4,.4,15.6,18.7,900,1,par,(216,220,224))
  return o
def roads(m):
  F=m['f'];R=[]
  for i in range(7):
    for j in sorted((j for j in range(7) if j!=i),key=lambda j:math.hypot(F[j][0]-F[i][0],F[j][1]-F[i][1]))[:2]:
      a=(min(i,j),max(i,j))
      if a not in R:R.append(a)
  for a,b in R[:]:
    if (6-b,6-a) not in R:R.append((6-b,6-a))
  return R
def segd(x,z,a,b):
  dx,dz=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz)));return math.hypot(x-a[0]-dx*t,z-a[1]-dz*t)
river=lambda x:math.sin(x*.018)*26
DI=[(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)] # (x,z)。45度ずつ、+z から +x へ
def paths(m,bs,R):
  """どのますからも 旗まで 歩ける道。1〜8 の 向きを 1字ずつ ならべる"""
  n=120;pos=lambda i:i*4-238;solid=[b for b in bs if b[4]<1.5 and b[5]>.5]
  g={}
  for k,b in enumerate(solid):
    for i in range(int((b[0]-b[2]/2-6)//4)+60,int((b[0]+b[2]/2+6)//4)+61):
      for j in range(int((b[1]-b[3]/2-6)//4)+60,int((b[1]+b[3]/2+6)//4)+61):g.setdefault((i,j),[]).append(b)
  def hit(x,z,i,j,r):return any(abs(x-b[0])<b[2]/2+r and abs(z-b[1])<b[3]/2+r for b in g.get((i,j),()))
  blk=[[hit(pos(i),pos(j),i,j,1.45) for i in range(n)] for j in range(n)]
  C=[[0]*n for _ in range(n)]
  for j in range(n):
    for i in range(n):
      x,z=pos(i),pos(j);d=min(segd(x,z,m['f'][a],m['f'][b]) for a,b in R);c=1 if d<5 else 1.35
      if m['riv'] and abs(z-river(x))<11 and d>5:c=5
      if m['isl'] and math.hypot(x,z)>178:c=6
      C[j][i]=c
  E={}
  for j in range(n):
    for i in range(n):
      if blk[j][i]:continue
      for q,(a,b) in enumerate(DI):
        I,J=i+a,j+b
        if not(0<I<n-1 and 0<J<n-1) or blk[J][I]:continue
        if any(hit(pos(i)+a*4*t,pos(j)+b*4*t,i,j,1.35) or hit(pos(i)+a*4*t,pos(j)+b*4*t,I,J,1.35) for t in(.25,.5,.75)):continue
        E.setdefault((I,J),[]).append((i,j,q,(1.414 if a and b else 1)))
  for f in m['f']:
    D_=[[1e9]*n for _ in range(n)];o=[['0']*n for _ in range(n)];hq=[]
    for j in range(n):
      for i in range(n):
        d=math.hypot(pos(i)-f[0],pos(j)-f[1])
        if d<9 and not blk[j][i]:D_[j][i]=d/4;heapq.heappush(hq,(d/4,i,j))
    while hq:
      d,I,J=heapq.heappop(hq)
      if d>D_[J][I]:continue
      for i,j,q,w in E.get((I,J),()):
        e=d+w*C[j][i]
        if e<D_[j][i]:D_[j][i]=e;o[j][i]=str(q+1);heapq.heappush(hq,(e,i,j))
    # かべの中や すみの ますは、となりの 道のあるますへ
    for j in range(n):
      for i in range(n):
        if D_[j][i]>=1e9:
          b=min(((D_[j+b_][i+a_],q) for q,(a_,b_) in enumerate(DI) if 0<=i+a_<n and 0<=j+b_<n),default=(1e9,0))
          if b[0]<1e9:o[j][i]=str(b[1]+1)
    PATH.append(''.join(''.join(r) for r in o))
def mapsvg(m,bs,R):
  s=.525;k=126;t=lambda v:v*s+k;gr=[hx(v) for v in m['gr']];b=rect(0,0,252,252,mix(gr[1],'#000000',.12),6)
  if m['isl']:b=rect(0,0,252,252,'#34789a',6)+circ(126,126,96,gr[0])+circ(126,126,89,mix(gr[1],'#000000',.08))
  if m['riv']:b+=path('M'+' L'.join(f'{t(x):.1f} {t(river(x)):.1f}' for x in range(-238,239,10)),'none','stroke="#3a7f94" stroke-width="10"')
  for a,c in R:b+=line(t(m['f'][a][0]),t(m['f'][a][1]),t(m['f'][c][0]),t(m['f'][c][1]),mix(ROC[MP.index(m)],'#ffffff',.1),4)
  for q in bs:
    if q[4]<1:b+=rect(r3(t(q[0]-q[2]/2)),r3(t(q[1]-q[3]/2)),r3(max(1,q[2]*s)),r3(max(1,q[3]*s)),'#26262a')
  return pic(252,252,b+rect(1,1,250,250,'none',6,'stroke="#0c1218" stroke-width="2"'))
ROC=['#c2a878','#d8b27a','#d2dae0','#b89c6c','#6c6e74','#77705c'] # 道の色
for i,m in enumerate(MP):
  bs=boxes(m);R=roads(m);assert len(bs)<=300,len(bs)
  for b in bs:
    for k,v in zip(BX,b):BX[k].append(v)
  BI.append(len(BX['x']));paths(m,bs,R)
  T=[(x,z,.75+.5*rn.random(),KT[m['tree']] if not(m['nt']) else 6) for x,z in m['tr'][:104]]
  for j in range(1,len(T),2):T[j]=T[j][:2]+(T[j-1][2],T[j][3])
  T+=[(x,z,max(.6,s),10) for x,z,s in m['rk'][:36]]
  for t in T:
    for q,v in zip(TX,t):q.append(r3(v))
  TI_.append(len(TX[0]))
  for f,q in enumerate(m['fl']):
    FX.append(q['x']);FZ.append(q['z']);FN.append(q['n'])
    for k,x,z,a in q['sp']:
      if k!='boat':
        for l,v in zip(SL,(f+1,('quad','jeep','apc','tank','heli').index(k)+1,x,z,r3(math.degrees(a)%360))):l.append(v)
  SI.append(len(SL[0]));P=[]
  if m['riv']:P+=[(x,river(x),11,'um') for x in range(-236,237,8)]
  if m['isl']:P+=[(math.cos(a*math.pi/28)*212,math.sin(a*math.pi/28)*212,25,'um') for a in range(56)]
  for f in m['f']:P+=[(f[0],f[1],9,'rd')]+[(f[0]+math.sin(a*1.0472)*10,f[1]+math.cos(a*1.0472)*10,6,'rd') for a in range(6)]
  for a,b in R:
    A,B=m['f'][a],m['f'][b];n=int(math.hypot(A[0]-B[0],A[1]-B[1])/4.6);P+=[(A[0]+(B[0]-A[0])*t/n,A[1]+(B[1]-A[1])*t/n,3.6,'rd') for t in range(1,n)]
  for p in P:
    for l,v in zip(RO,p):l.append(r3(v) if not isinstance(v,str) else v)
  RI.append(len(RO[0]));art[f'mp{i+1}']=mapsvg(m,bs,R)
# ---------------- 絵
row=lambda c,s,h=36:pic(218,h,rect(1,1,216,h-2,c,8,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('あそびかた',21),('旗の下に 味方が多いと 旗が上がって、自分の軍の色に なる。',12.5),('矢印キー（W A S D でも） 歩く・運転　　マウス まわりを見る',12.5),('クリック うつ　E のぞきこむ　R 弾の入れかえ　1〜4・G 武器',12.5),('スペース ジャンプ　C しゃがむ　前へ進むと 自動で 走る',12.5),('F 乗り物に 乗る・おりる　敵の乗り物は 長おしで うばう',12.5),('ヘリ： スペース 上　C 下　E 機関砲　マウスの方を向く',12.5),('V 見え方　M 地図　T 班に命令　Z オート　P 一時停止',12.5),('やられたら、旗を えらんで もどる。B で 店。',12.5),('お金は 敵をたおす・旗をとる・勝つ と もらえる。',12.5),('マウスを 画面のはしに 置くと、ずっと 回る。',12.5),('スペースで もどる',14)]
def ico(c,o='#0e1420'):return pic(20,22,line(5,3,5,20,'#e8ecf0',2)+poly('5,3 18,5 15,8.5 18,12 5,12',c,f'stroke="{o}" stroke-width="1"'),10,11)
FC=['#f4f2ea','#3a6cf5','#ea3a30']
def cloth(c,k):
  p=[(x*5,4*math.sin(x*.9+k*2.1)*x/10) for x in range(21)];d='M0 6 '+' '.join(f'L{x} {6+y:.1f}' for x,y in p)+' '+' '.join(f'L{x} {64+y:.1f}' for x,y in reversed(p))+' Z'
  return pic(104,72,path(d,c,'stroke="#1a2028" stroke-width="1.2"')+path('M34 8 '+' '.join(f'L{x} {6+y:.1f}' for x,y in p if 34<x<62)+' '+' '.join(f'L{x} {64+y:.1f}' for x,y in reversed(p) if 34<x<62)+' Z','#000','fill-opacity=".09"'),0,36)
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('赤青フラッグ大戦',44,GOLD),('スクラッチ版',12,'#fff'),('400人の 3D合戦。旗を うばって、戦場を 自分の色に！',14)],470),
 'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#24344a')+rect(6,8,468,344,PAN,16,st(GOLD,3))+''.join(txt(t,240,40+i*27.4,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'menu':pic(480,360,rect(0,0,480,360,'#223246')+rect(0,0,480,30,PAN)+rect(0,30,232,330,'#1b2839')),
 'pause':pic(300,150,rect(2,2,296,146,PAN,16,f'fill-opacity=".92" stroke="{GOLD}" stroke-width="3"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて もどる',150,114,14,TXT,None)),
 'result':pic(420,290,rect(2,2,416,286,PAN,16,f'fill-opacity=".92" stroke="{GOLD}" stroke-width="3"')),
 'dark':pic(480,330,rect(0,0,480,330,'#0c121c',0,'fill-opacity=".72"')),
 'stage':pic(226,140,rect(1,1,224,138,'#8fa3b8',12)),'row0':row('#2c3e55','#4a617e'),'row1':row('#a24b16',GOLD),'it0':row('#2c3e55','#4a617e',29),'it1':row('#a24b16',GOLD,29),
 'bl':bt('← 前',100,22,'#dfe8f2',12),'br':bt('次 →',100,22,'#dfe8f2',12),'go':bt('出撃！（スペース）',160,32,GOLD,14),'bbuy':bt('買う（スペース）',180,30,GOLD,13),'bbuy0':bt('お金が たりない',180,30,OFF,13),'buse':bt('つける・はずす（スペース）',190,30,'#8fd0ff',12),
 'sl0':pic(28,20,rect(.8,.8,26.4,18.4,PAN,4,'fill-opacity=".7" stroke="#5a6c84" stroke-width="1"')),'sl1':pic(28,20,rect(.8,.8,26.4,18.4,'#a24b16',4,f'fill-opacity=".85" stroke="{GOLD}" stroke-width="1.6"')),
 'top':pic(280,26,rect(0,0,140,26,'#2348b4',8,'fill-opacity=".8"')+rect(140,0,140,26,'#b42c26',8,'fill-opacity=".8"')+rect(66,0,148,26,PAN,0,'fill-opacity=".88"')),
 'mk':pic(12,9,poly('1,1 11,1 6,8','#7dff8a','stroke="#0c2410" stroke-width="1"')),'sel':pic(30,30,circ(15,15,12,'none',f'stroke="{GOLD}" stroke-width="3"')),
 'hi':pic(40,40,circ(20,20,18,'#ff9a30','fill-opacity=".55"')+circ(20,20,9,'#fff4c0')),
 'hi2':pic(60,60,poly(' '.join(f'{30+math.cos(a*.3927)*(28 if a%2 else 12):.1f},{30+math.sin(a*.3927)*(28 if a%2 else 12):.1f}' for a in range(16)),'#ffb040','fill-opacity=".85"')+circ(30,30,10,'#fff6d0')),
 'red':pic(480,360,'<defs><radialGradient id="g"><stop offset="0.45" stop-color="#ff1a0a" stop-opacity="0"/><stop offset="1" stop-color="#c00800" stop-opacity=".9"/></radialGradient></defs>'+rect(-60,-60,600,480,'url(#g)')),
 'scope':pic(480,360,path('M0 0H480V360H0Z M240 24A156 156 0 1 0 240.1 24Z','#05070a','fill-rule="evenodd"')+line(84,180,228,180,'#0a0a0a',1.4)+line(252,180,396,180,'#0a0a0a',1.4)+line(240,24,240,168,'#0a0a0a',1.4)+line(240,192,240,336,'#0a0a0a',1.4)+circ(240,180,1.4,'#ff3020'))})
for i,c in enumerate(FC):
  art[f'fi{i}']=ico(c)
  for k in range(3):art[f'hf{i}{k}']=cloth(c,k)
for i,n in enumerate(('出撃','店・装備')):
  for q,c,t in((0,'#2c3e55','#c8d6e6'),(1,GOLD,'#2a1a00')):art[f't{q}{i+1}']=pic(84,24,rect(1,1,82,22,c,7,'stroke="#0c1218" stroke-width="1.5"')+txt(f'{i+1} {n}',42,16,11.5,t,None))
def gv(id,a,b,mid=None):return f'<defs><linearGradient id="{id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'+(f'<stop offset=".3" stop-color="{mid}"/>' if mid else '')+f'<stop offset="1" stop-color="{b}"/></linearGradient></defs>'
for i,m in enumerate(MP):
  g=[hx(v) for v in m['gr']];fog=hx(m['fog']);n=i+1;top=hx(m['sky'][0]);base=mix(g[1],g[2],.3)
  if m['nt']:base=mix(base,'#101a30',.45);g=[mix(v,'#101a30',.45) for v in g]
  stars=''.join(circ(rn.randint(4,496),rn.randint(10,560),rn.choice((.7,1,1.4)),'#fff','fill-opacity=".8"') for _ in range(90))+circ(380,470,17,'#f4f0d0') if m['nt'] else ''.join(elli(x+dx,y+dy,34,12,'#fff','fill-opacity=".5"') for x,y in((90,520),(250,470),(420,540),(330,350),(110,300)) for dx,dy in((0,0),(26,6),(-24,7)))
  art[f'sk{n}']=pic(500,530,gv('g',top,fog)+rect(0,0,500,530,'url(#g)')+f'<g transform="translate(0,-170)">{stars}</g>',250,529)
  art[f'gd{n}']=pic(500,530,gv('g',mix(base,fog,.6),mix(base,'#000000',.06),base)+rect(0,0,500,530,'url(#g)'),250,1)
  mr=random.Random(m['f'][0][0]*7+i);hs=[mr.uniform(8,30) for _ in range(12)];pts=' '.join(f'{x*500/12:.0f},{60-hs[x%12]:.0f}' for x in range(13));sea=m['isl']
  c=mix(g[3] if i in(1,2) else g[2],fog,.55)
  art[f'mt{n}']=pic(500,62,(rect(0,50,500,11,'#4a92b0')+''.join(line(x,55,x+22,55,'#7ab8d0',1.2) for x in range(10,490,46)) if sea else poly('0,61 '+pts+' 500,61',c)) if i!=4 else ''.join(rect(x*25,60-h,23,h+1,mix('#7c7a80',fog,.45+.1*(x%3))) for x,h in enumerate(mr.choice((14,20,28,36,44,24)) for _ in range(20))),250,60)
  rc=ROC[i] if not m['nt'] else mix(ROC[i],'#101a30',.4)
  for q in range(13):
    h=max(1.6,100/2**(q/2));art[f'rd{n}_{q}']=pic(100,r3(h),elli(50,r3(h/2),50,r3(h/2),rc))
    if m['riv'] or m['isl']:art[f'um{n}_{q}']=pic(100,r3(h),elli(50,r3(h/2),50,r3(h/2),'#3a86a4'))
  gc=[mix(g[2],'#000000',.12),mix(g[1],'#ffffff',.12)] if m['tree'] not in('cactus','dead') and not(i==2) else [g[3],mix(g[3],g[1],.5)]
  art[f'ks{n}']=pic(44,30,''.join(poly(f'{x-3},30 {x+l},{y} {x+3},30',gc[k%2]) for k,(x,l,y) in enumerate(((10,-6,12),(16,-2,4),(22,2,9),(29,4,3),(35,7,13)))) if i not in(1,2,4) else elli(14,26,9,4,gc[0])+elli(30,27,7,3,gc[1])+circ(22,23,3.4,gc[1]),22,29)
for q in range(11):
  h=max(1.6,100/2**(q/2));art[f'kg{q}']=pic(100,r3(h),elli(50,r3(h/2),50,r3(h/2),'#0a0e14','fill-opacity=".35"'))
# ---------------- 銃の データ
KN=dict(gun=1,nade=2,rkt=3,med=4,ammo=5,rep=6,smk=7,mel=8,c4=9,mine=10,art=11)
W=lambda k,d=0:[w.get(k,d) for w in WP]
kd=[KN[w['k']] for w in WP];GF=W('g')
def fit(g):w,h=PM[f'w{g}'][:2];return r3(min(1/w,.62/h)*100)
def mouth(ads):
  o=[]
  for g in GF:
    k=f'g0{ads}{g}'
    k=k if k in PM else f'g00{g}';v=PM[k][4];y=round(v/1000);o.append((r3(v-y*1000),y))
  return o
MO=mouth(0)+mouth(1)
good={1:26,2:14,3:9,4:75,5:32,6:27,7:45,8:18,9:32,10:9,11:60,12:30,13:85,14:17}
TILE=['アサルト','SMG']
L={'持ち':[1 if i in(0,14,18,19) else 0 for i in range(32)],'装':[1,15,19,20],'銃名':W('n'),'銃文':W('t'),'銃値':[round((400+w['lv']**1.7*45)/50)*50 for w in WP],'銃枠':[w['sl']+1 for w in WP],'銃種':kd,'銃力':W('d'),'銃粒':W('p',1),'銃間':[r3(30/w['r']) for w in WP],'銃連':W('a'),'銃弾':W('m',1),'銃予':W('q'),'銃込':[round(w.get('l',0)*30) for w in WP],
 '銃速':W('v',1),'銃広':W('s'),'銃狭':W('e'),'銃反':W('c'),'銃倍':W('z',1),'銃形':GF,'銃鏡':W('sc'),'銃貫':W('ap'),'銃静':W('qt'),'銃早':W('mv',1),'銃範':W('rd'),'銃撃':[r3(w['r']*8/30) if w['k']=='gun' else 0 for w in WP],'銃狙':[good.get(i+1,12) for i in range(29)],
 '銃覗絵':[1 if f'g01{g}' in PM else 0 for g in GF],'銃比':[fit(g) for g in GF],'口x':[r3(x) for x,y in MO],'口y':[y for x,y in MO],'枠名':['メインの銃','ピストル','道具（2つまで）'],'兵器表':[1,1,1,2,2,3,5,6,7,4,8,9,10,4],
 '物絵':[17,18,18,21],'物比':[cm('w17')*.5,cm('w18')*.5,cm('w18')*.35,cm('w21')*.5],
 '車名':[v['n'] for v in VT],'車体':[v['hp'] for v in VT],'車早':[r3(v['sp']/30) for v in VT],'車加':[round(v['ac']/900,5) for v in VT],'車回':[r3(math.degrees(v['tr'])/30) for v in VT],'車長':[v['L'] for v in VT],'車幅':[v['W'] for v in VT],'車高':[v['H'] for v in VT],'車鎧':[v['arm'] for v in VT],'車爆':[v['ex'] for v in VT],'車座':[1,2,2,2,2],'車見':[1,1,0,0,0],'車比':[cm(f'v0{i+1}00') for i in range(5)],
 '隊名':['青','赤'],'旗色':FC,'人表':[40,100,200,400],'点表':[100,200,400],'行名':['どちらの軍','戦場','遊び方','両軍の 人数','勝ち方','敵の 強さ'],'図名':[m['n'] for m in MP],'図文':[m['t'] for m in MP],'遊名':['旗とり合戦','うち合い','せめこみ戦'],'遊文':['旗を とって、点差をつけたら 勝ち','先に 点数まで たおした軍の 勝ち','敵の旗を ぜんぶ とれ。1つで 2分 のびる'],'強名':['やさしい','ふつう','むずかしい'],
 '土色':[int(c[1:],16) for c in ROC],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 '図箱':BI,'図木':TI_,'図枠':SI,'図道':RI,'元木x':TX[0],'元木z':TX[1],'元木大':TX[2],'元木種':TX[3],'元枠旗':SL[0],'元枠種':SL[1],'元枠x':SL[2],'元枠z':SL[3],'元枠向':SL[4],'元道x':RO[0],'元道z':RO[1],'元道大':RO[2],'元道色':RO[3],'元旗x':FX,'元旗z':FZ,'元旗名':FN,'道筋':PATH,
 '色A':PAL,'色B':[mix(c,'#000000',.2) for c in PAL],'色C':[mix(c,'#ffffff',.18) for c in PAL],'色D':[mix(c,'#000000',.45) for c in PAL],
 '升箱':[0]*14400,'遮':[0]*14400,'旗地':[0]*14400,'節箱':[],'節次':[],'升頭':[0]*1152,'升次':[0]*400,'使升':[],'頭':[0]*150,'次':[0]*1260,'深':[0]*1260,'横':[0]*1260,'知文':[],'知t':[],'持種':[1,15,19,20],'持弾':[0]*4,'持予':[0]*4,'とった':[0,0],'得点':[0,0],'倒計':[0,0],'生人':[0,0],'持旗':[0,0],
 '音名':['gun','gunf','gunff','gunbig','heavy','boom','bigboom','mis','stomp','hit','hurt','reload','get','warn','ui'],'音時':[0]*15}
R5=sorted(((i,j) for i in range(-3,4) for j in range(-3,4)),key=lambda q:q[0]**2+q[1]**2)[:25];L['輪i']=[a for a,b in R5];L['輪j']=[b for a,b in R5]
L.update({'元箱'+k:v for k,v in BX.items()})
for k in BX:L['箱'+k]=[0]*300
L['箱半']=[0]*300;L['箱箱']=[0]*300
for k in 'x z 大 種'.split():L['木'+k]=[0]*140
for k in '旗 種 x z 向 車 待'.split():L['枠'+k]=[0]*24
for k in 'x z 名 値 主 争'.split():L['旗'+k]=[0]*7
for k in('旗数え','旗人','旗班','旗前'):L[k]=[0]*14
for k in '命 x z vx vz 向 的 車 席 望 望t 守 止 止角 銃 ロ ロ待 隊 蘇 班 癖 探 反 撃 狙t 狙x 狙z 歩 姿 光 踏 踏向 詰'.split():L['兵'+k]=[0]*400
L['たおし']=[0]*400
for k in '種 隊 x y z vx vy vz 向 塔 目向 進角 命 死 空 速 前 横 上 羽 待 待2 運 銃 予 弾 詰 戻 止 光 出 枠'.split():L['車'+k]=[0]*24
L['班旗']=[0]*80;L['班t']=[0]*80
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
cmap={'兵比':cm('s000'),'木比':cm('ki1'),'岩比':cm('iw1')}
# ---------------- 変数
names=lambda s:{n.id for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Name)}
V={'状態':'title','こま':0,'選':1,'札':1,'行':1,'図':1,'自軍':0,'遊び':1,'人選':4,'点選':2,'強さ':2,'金':500,'経験':0,'勝数':0,'かせぎ':0,'道具番':3,'自動初':0,'細い字':'0123456789:./-+%ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','店へ':0,'窓色':'#2c3a4a','視向':0,'地平':0,'高c':1.6,'拡':239,'横広':1,'cx':0,'cz':0,'s1':0,'c1':1,'三人':0,'倍率':1,'勝':0,'終':0,'人数':0,'選旗':0,'死t':0,'文1':'','文2':'','死因':'','得文':'','命令':0};V.update(cmap)
DRAW+=TEXT
AS={k:set(assigned(s)) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))};US={k:names(s) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))}
for a in 'fld':
  for b in 'fld':
    if a!=b:
      for n in AS[a]&US[b]:
        if n not in V and n not in BVARS and n not in AS[b]:V[n]=0
glyphs(art,[FLOW,LOGIC,DRAW],{k:v for k,v in L.items() if k not in('道筋','色A','色B','色C','色D','元道色')})
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',96,[69,0,72,0,76,0,74,72,71,0,67,0,69,0,0,0],[45,41,43,40],'triangle'),song('war',136,[64,0,64,67,69,0,67,64,62,0,60,62,64,0,59,0],[40,40,36,38],'square')]
GS=[one('gun',('n',0,.12,.3),(170,0,.07,'square',.13,.3)),one('gunf',('n',0,.1,.1),(150,0,.05,'square',.04,.4)),one('gunff',('n',0,.09,.035)),one('gunbig',('n',0,.3,.36),(105,0,.18,'square',.2,.3)),one('reload',(900,0,.03,'square',.07),(600,.16,.04,'square',.07),(1000,.5,.04,'square',.07))]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='旗',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='合戦',cos=dot('#ea3a30'),src=LOGIC,vars=loc(LOGIC,目高=1.6)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'空':pic(480,360,rect(0,0,480,360,'#223246'))},mon=[],lmon=[],songs=songs,sfx=SFX+GS,
 about='赤青フラッグ大戦 スクラッチ版\n\n赤軍と青軍、あわせて 最大400人の 3D合戦。旗の下に 味方が多いと 旗が上がり、自分の軍の色に なる。戦場6つ、遊び方3つ、装備29種、乗り物5種。\n\n矢印キー 歩く・運転　マウス 見る　クリック うつ　E のぞきこむ　R 弾の入れかえ　1〜4・G 武器　スペース ジャンプ　C しゃがむ\nF 乗る・おりる（長おしで うばう）　V 見え方　M 地図　T 班に命令　Z オート　P 一時停止\n基地: 1 出撃　2 店　C あいことば　H あそびかた')
if __name__=='__main__':
  build(H+'/../flag-battle.sb3',GAME)
