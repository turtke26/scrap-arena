"""リアルバイクGP スクラッチ版。30コース・60レース、バイク72台と車71台、全員が拳銃をつけた 疑似3Dレース。
車・運転席・景色の絵(bike-art.zip)は、ブラウザ版の3Dモデルを写真にとったもの。コースの曲がり・高さ・走る線も ブラウザ版と同じ。"""
from kit import *
H=os.path.dirname(os.path.abspath(__file__))
Z=zipfile.ZipFile(H+'/bike-art.zip');M=json.loads(Z.read('meta.json'));G=json.loads(Z.read('geo.json'));PM=M['pics'];BK=M['BK'];TH=M['TH'];CR=M['CR'];RC=M['RC']
hx=lambda c:'#%06x'%c
r1=lambda v,n=1:round(v,n)
def mix(a,b,t):return sum(int((a>>s&255)*(1-t)+(b>>s&255)*t)<<s for s in(16,8,0))
def bri(a,k):return sum(min(255,int((a>>s&255)*k))<<s for s in(16,8,0))
def ph(k):x=PM[k];return (Z.read(k+'.png'),x[2],x[3])
rg=random.Random(7)
# ---- コースごとの色: 21色が3だん（遠いほど空の色にとける）。1,2 地面 3,4 道の外 5,6 道 7,8 ふち石 9 白線 10 柵
COL=[]
for t,A in enumerate(TH):
  nt=A['nt'];k=1-.45*nt;g=[bri(c,k*1.05) for c in A['g']];ro=bri(A['ro'],k);wet=A.get('wet');rd=0x3c4048 if wet else 0x5a5d64 if nt<.5 else 0x34363e
  B=[g[0],mix(g[0],g[1],.55),ro,bri(ro,.93),rd,bri(rd,.95),0xd82828,0xf2f2ee,0xe8e8e4 if nt<.5 else 0xb8b8c0,0xb4bac2 if nt<.5 else 0x7c8494]
  if A.get('hd'):B[9]=0x8a8c90 if nt<.5 else 0x5c5e70
  hz=mix(A['s'][0],g[0],.35)
  for l in(0,.22,.5):COL+=[mix(c,hz,l) for c in B]
  COL[t*30+20]=mix(g[0],hz,.62)
assert len(COL)==900
# 21番目(=遠くの地面)は 3だん目の1番と同じ場所
# ---- 空と遠くの景色
def sky(t):
  A=TH[t];lo,hi=A['s'];o=f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hx(hi)}"/><stop offset=".6" stop-color="{hx(mix(hi,lo,.6))}"/><stop offset="1" stop-color="{hx(lo)}"/></linearGradient></defs>'+rect(0,0,500,300,'url(#s)')
  if A['nt']>.7:o+=''.join(circ(r1(rg.uniform(0,500)),r1(rg.uniform(0,270)),r1(rg.uniform(.5,1.5)),'#fff',f'fill-opacity="{r1(rg.uniform(.4,1),2)}"') for _ in range(110))
  if A.get('moon'):o+=circ(370,120,40,'#2a62b8')+path('M345,100 q20,-14 34,2 t22,20 q-14,16 -30,6 t-26,-28z','#4a9a58')+path('M350,142 q18,-8 34,6 q-12,12 -34,-6z','#4a9a58')+elli(362,104,20,5,'#fff','fill-opacity=".6"')
  elif A['nt']>.7 and t!=29:o+=circ(120,90,17,'#f4f0d8')
  elif A['nt']<.3 and not A.get('wet'):o+=circ(370,95,52,'#fff','fill-opacity=".25"')+circ(370,95,26,'#fffbe8')
  elif A['nt']<.7 and not A.get('wet'):o+=circ(330,265,34,'#fff0c0','fill-opacity=".9"')
  if A.get('au'):o+=''.join(path(f'M0,{y} Q90,{y-60} 190,{y-10} T380,{y-40} T520,{y-20} V{y+34} Q400,{y+20} 300,{y+44} T100,{y+30} T0,{y+50}z',c,'fill-opacity=".33"') for y,c in((150,'#50ffb0'),(110,'#8a70ff'),(190,'#50e0ff')))
  if t==29:o+=circ(390,110,30,'#e0a060')+elli(390,110,56,10,'none','stroke="#c8a0ff" stroke-width="5" transform="rotate(-18 390 110)"')+circ(110,70,16,'#70a8e8')+''.join(elli(r1(250+math.cos(i*.4)*i*7),r1(120+math.sin(i*.4)*i*2.6),7,4,'#e8c0ff','fill-opacity=".3"') for i in range(30))
  if A['nt']<.5:
    for i in range(7):
      x,y,w=rg.uniform(20,480),rg.uniform(60,215),rg.uniform(28,60);c='#8a929c' if A.get('wet') else '#ffffff' if A['nt']<.2 else '#ffd0b0'
      o+=''.join(elli(r1(x+(j-1.5)*w*.5),r1(y-(j%2)*w*.12),r1(w*.45),r1(w*.17),c,'fill-opacity=".45"') for j in range(4))
  return pic(500,300,o,250,299)
def far(t):
  """遠くの山や海や街。左右がつながる 480 の絵"""
  A=TH[t];lo=A['s'][0];g=bri(A['g'][0],1-.4*A['nt']);hl=min(70,A.get('hl',20));o=''
  for l,(hm,mx) in enumerate(((1,.68),(.62,.42))):
    c=hx(mix(g if not A.get('sno') else 0x9ab0c8,lo,mx));p=[]
    for i in range(49):
      a=i*7.5*math.pi/180;v=.5+.28*math.sin(a*3+t+l*2)+.17*math.sin(a*7+t*2)+.1*math.sin(a*13+l+t);p.append(f'{i*10},{r1(90-(6+hl*1.05*v)*hm)}')
    if t in(3,16,18):p=[];x=0
    if t in(3,16,18):
      r_=random.Random(t*9+l)
      while x<480:
        w=min(r_.randint(16,34),480-x);h=r_.randint(14,66 if t!=18 else 30)*(1 if l==0 else .7);o+=rect(x,r1(90-h),w,r1(h+2),c)+''.join(rect(x+3+q*7,r1(94-h+s*8),3,4,'#ffe6a0' if A['nt']>.5 else '#dfe8f0',0,'fill-opacity=".7"') for q in range(int((w-4)//7)) for s in range(int(h//9)) if r_.random()<.45);x+=w
    else:o+=poly('0,92 '+' '.join(p)+' 480,92',c)
  if t in(10,):o+=poly('200,90 245,8 275,8 330,90','#4a3434')+poly('245,8 275,8 268,30 252,24','#ff6a20')+elli(262,4,30,9,'#786468','fill-opacity=".7"')
  if A.get('sea'):o+=rect(0,76,480,16,hx(mix(0x2a78b8,lo,.25 if A['nt']<.3 else .45)))+rect(0,76,480,1.2,'#fff',0,'fill-opacity=".5"')
  return pic(481,92,o,240.5,90)
# ---- 部品の絵
glow=lambda n,c:f'<defs><radialGradient id="{n}"><stop offset="0" stop-color="#fff"/><stop offset=".28" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
fire=lambda k:pic(100,100,f'<defs><radialGradient id="a"><stop offset="0" stop-color="#fffbe0" stop-opacity="{[1,1,.8,.3][k]}"/><stop offset=".4" stop-color="{["#ffe08a","#ffb040","#ff7a2a","#a04028"][k]}" stop-opacity="{[1,.95,.75,.45][k]}"/><stop offset="1" stop-color="{["#ffb040","#ff6a20","#c03018","#402020"][k]}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)')+''.join(circ(r1(50+math.cos(a*2.4+k)*(14+k*7)),r1(50+math.sin(a*2.4+k)*(14+k*7)),13-k*1.5,'url(#a)') for a in range(7)))
star=lambda r,q,n=5,x=50,y=50:' '.join(f'{x+math.sin(i*math.pi/n)*(r if i%2==0 else q):.1f},{y-math.cos(i*math.pi/n)*(r if i%2==0 else q):.1f}' for i in range(n*2))
soft=lambda c,a:pic(100,100,f'<defs><radialGradient id="a"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)'))
tag=lambda t,c,w=74,z=11:pic(w,20,rect(1,1,w-2,18,'#14161c',5,f'fill-opacity=".85" stroke="{c}" stroke-width="1.5"')+txt(t,w/2,14.3,z,'#fff',None))
def crowd():
  C=['#d83838','#2a5ac0','#f0f0f0','#f0c030','#28a058','#e87828','#8838a8'];b=poly('0,0 200,0 200,12 0,12','#e4e8ec')+rect(4,12,192,70,'#4a4e58')
  for r in range(6):
    for i in range(24):b+=circ(r1(10+i*7.8+r%2*3.5),20+r*10,2.4,'#f0c8a0')+rect(r1(7.2+i*7.8+r%2*3.5),22.5+r*10,5.6,6,rg.choice(C),1)
  return pic(200,96,b+rect(0,80,200,15,'#d82028')+txt('REAL BIKE GP',100,91.5,11,'#fff',None),100,95)
gate=pic(184,72,rect(2,8,5,64,'#9aa0a8')+rect(177,8,5,64,'#9aa0a8')+rect(0,0,184,17,'#14161c')+rect(0,0,184,2,'#e01c28')+rect(0,15,184,2,'#e01c28')+txt('REAL BIKE GP',92,13,11.5,'#fff',None)+rect(70,19,44,8,'#101114',2)+''.join(circ(76+i*8,23,2.8,'#30e060') for i in range(5)),92,72)
board=lambda s:pic(100,130,rect(20,70,6,60,'#777')+rect(74,70,6,60,'#777')+rect(4,2,92,70,'#f4f4f6',6,'stroke="#d82028" stroke-width="7"')+txt(s,50,51,38,'#14161c',None),50,130)
chev=lambda d:pic(100,70,rect(12,36,5,34,'#777')+rect(83,36,5,34,'#777')+rect(0,2,100,38,'#14161c',3)+''.join(poly(' '.join(f'{(x if d>0 else 100-x)},{y}' for x,y in((8+i*30,6),(20+i*30,6),(34+i*30,21),(20+i*30,36),(8+i*30,36),(22+i*30,21))),'#ffd400') for i in range(3)),50,70)
def cmap(i):
  X=G[i*2]['x'];Zz=G[i*2]['z'];x0,x1,z0,z1=min(X),max(X),min(Zz),max(Zz);k=74/max(x1-x0,z1-z0);cx,cz=(x0+x1)/2,(z0+z1)/2
  P=[(r1(-(x-cx)*k,1),r1((z-cz)*k,1)) for x,z in zip(X,Zz)];s=' '.join(f'{45+a},{45-b}' for a,b in P[::3]);n=len(P)
  a,b=P[0];return pic(90,90,f'<polygon points="{s}" fill="none" stroke="#14161c" stroke-width="6.5" stroke-linejoin="round" stroke-opacity=".75"/><polygon points="{s}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'+rect(r1(43+a),r1(43-b),4,4,'#e8202c')),[P[int(q*n/100)] for q in range(100)]
bar=lambda x,y,w,h,a=.62:rect(x,y,w,h,'#0f1115',5,f'fill-opacity="{a}"')
WN=['ガトリング','ミサイル','火炎','地雷','レーザー','衝撃波','主砲','砲塔']
WI=[''.join(circ(8+i*6,9,2.2,'#ffd400') for i in range(3)),poly('6,11 10,5 20,5 23,8 20,11','#f2f4f6')+poly('6,11 3,14 3,2 6,5','#e8402c'),path('M6,13 Q2,4 13,2 Q24,4 21,13z','#ff8a20'),circ(13.5,9,5,'#8a929c')+circ(13.5,9,1.8,'#ff3020'),rect(3,7.5,21,3,'#40c8ff'),circ(13.5,8,6,'none','stroke="#58e0ff" stroke-width="2.5"'),rect(4,6,18,5,'#c8ccd4',2)+rect(5,10,8,4,'#8a929c'),rect(8,6,11,8,'#8a929c',2)+rect(3,5,8,2.5,'#c8ccd4')]
WP=[.34,.2,.3,.26,.16,.1,.34,.11]
row=lambda y,t,s:txt(t,20,y,17,'#fff',None,'start')+txt(s,20,y+15,10.5,'#a9b0ba',None,'start')
panel=lambda b,a=.8:pic(480,360,rect(0,42,480,318,'#0f1115',0,f'fill-opacity="{a}"')+b)
hint=lambda s:rect(0,334,480,26,'#0f1115')+txt(s,240,351,12,'#fff',None)
FX={'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),'e1':fire(0),'e2':fire(1),'e3':fire(2),'e4':fire(3),'smoke':soft('#9a9894',.85),'dust':soft('#c0a880',.8),
 'spark':pic(100,100,poly(star(49,7,4),'#fff6c8')+poly(star(32,7,4),'#ffd84a','transform="rotate(45 50 50)"')),
 'rocket':pic(100,100,'<defs><radialGradient id="a"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#ffb040"/><stop offset="1" stop-color="#ff5a10" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,40,'#f2f4f6','stroke="#8a929c" stroke-width="4"')+''.join(rect(46,-2,8,26,'#e8402c',2,f'transform="rotate({45+q*90} 50 50)"') for q in range(4))+circ(50,50,30,'url(#a)')),
 'mine':pic(100,60,elli(50,40,44,18,'#2a2c32')+elli(50,34,34,12,'#565a64')+elli(50,29,12,6,'#ff3020'),50,50),
 'shade':pic(100,30,elli(50,15,48,13,'#000','fill-opacity=".35"')),'glow':soft('#ff3020',.8),
 'lock':pic(100,100,circ(50,50,36,'none','stroke="#fff" stroke-width="4" stroke-opacity=".9"')+''.join(line(*q,'#ff4030',5) for q in((50,2,50,24),(50,76,50,98),(2,50,24,50),(76,50,98,50)))),
 'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".55" stop-color="#F00" stop-opacity="0"/><stop offset="1" stop-color="#F00" stop-opacity=".55"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'crack':pic(480,360,''.join(line(330,110,r1(330+math.cos(a)*q),r1(110+math.sin(a)*q),'#fff',1.4) for a,q in[(.3,120),(1.1,90),(1.9,150),(2.8,170),(3.7,110),(4.6,90),(5.5,130)])+circ(330,110,16,'none','stroke="#fff" stroke-width="1.3"')+circ(330,110,34,'none','stroke="#fff" stroke-width="1" stroke-opacity=".7"')),
 'wave':pic(100,100,elli(50,50,46,16,'none','stroke="#58e0ff" stroke-width="5" stroke-opacity=".85"')+elli(50,50,36,11,'none','stroke="#c8f6ff" stroke-width="2.5" stroke-opacity=".8"')),
 'hud':pic(480,360,bar(4,4,92,62)+bar(182,4,134,26)+bar(4,310,146,46)+bar(368,308,108,48)+txt('LAP',24,59,12,'#a9b0ba',None)+txt('体力',12,322,10,'#fff',None,'start')+txt('拳銃 F',12,344,10,'#fff',None,'start')+txt('km/h',455,352,10,'#a9b0ba',None)),
 'kotag':tag('撃破','#ffd400',36),'ragetag':tag('X  あばれる','#ff5a10',96),'autotag':tag('オート運転 (Z)','#40e070',104),'boss':pic(100,28,poly('50,28 38,16 62,16','#ff4030')+rect(8,1,84,17,'#a01018',5)+txt('特別',50,14.5,13,'#fff',None),50,28),
 'wsel':pic(28,24,rect(0,0,28,24,'#e8202c',4)),'miswarn':card([('あぶない！ 横に よけろ！',22,'#ff6a5e')],320),
 'dot1':pic(12,12,circ(6,6,4.6,'#ffd400','stroke="#14161c" stroke-width="1.6"')),'dot2':pic(7,7,circ(3.5,3.5,2.3,'#ff4a4a','stroke="#fff" stroke-width=".8"')),
 'coin':pic(18,18,circ(9,9,8,'#ffd400','stroke="#a07800" stroke-width="1.5"')+rect(7.6,4,2.8,10,'#a07800',1)),
 'tabs':pic(480,40,rect(0,0,480,40,'#0f1115')+''.join(txt(t,48+i*96,25,14,'#c8ccd4',None) for i,t in enumerate(['1 レース','2 乗り物','3 強くする','4 設定','5 あそびかた']))),
 'tabon':pic(96,40,rect(4,34,88,4,'#e8202c',2)+rect(4,3,88,31,'#fff',4,'fill-opacity=".13"')),
 'gate':gate,'stand':crowd(),'chR':chev(1),'chL':chev(-1),'s50':board('50'),'s100':board('100'),'s150':board('150'),
 'rev':tag('逆まわり','#ffd400',70,12),'lock1':card([('まだ走れない',26,'#ffd400'),('前のレースで 3位までに入ろう',14)],300,'#14161c'),'lock2':card([('まだ走れない',26,'#ffd400'),('このコースを ふつうの向きで 3位までに入ろう',12.5)],330,'#14161c'),
 'riding':tag('のっている','#ffd400',110,14),'owned':tag('スペースで のる','#40e070',130,14),'buyok':tag('スペースで 買う','#40e070',130,14),'short':tag('お金が たりない','#ff5a4a',130,14),
 'sel':pic(464,42,rect(1,1,462,40,'#fff',5,'fill-opacity=".14" stroke="#ffd400" stroke-width="2"')),'sel2':pic(500,34,rect(1,1,498,32,'#fff',5,'fill-opacity=".14" stroke="#ffd400" stroke-width="2"')),
 'pip0':pic(14,14,rect(1,1,12,12,'#343943',2)),'pip1':pic(14,14,rect(1,1,12,12,'#ffd400',2)),'max':tag('さいこう','#ffd400',62),
 'win':card([('表彰台！',34,'#ffd400')],220),'lose':card([('ゴール！',34,'#ffffff')],220),'rank':pic(40,34,txt('位',20,26,26)),
 'medal1':soft('#ffd400',.75),'medal2':soft('#d8e0ea',.75),'medal3':soft('#e08a40',.75),'resbg':pic(480,360,rect(0,0,480,360,'#0f1115',0,'fill-opacity=".62"')+txt('もらった お金',120,212,13,'#c8ccd4',None)+rect(0,334,480,26,'#0f1115')+txt('スペースキーで つぎへ　（右の表は 上下に動かせる）',240,351,12,'#fff',None)),
 'pg1':panel(txt('賞金（1位）',160,267,13,'#a9b0ba',None,'start')+txt('周回',160,211,13,'#a9b0ba',None,'start')+txt('長さ m',160,239,13,'#a9b0ba',None,'start')+txt('最高順位',160,295,13,'#a9b0ba',None,'start')+hint('← → えらぶ（↑↓ 10こずつ）　スペース 出発！'),.55),
 'pg2':panel(''.join(txt(t,258,154+i*27-1,13,'#fff',None,'start') for i,t in enumerate(['速さ','加速','まがる','止まる']))+hint('← → えらぶ（↑↓ 10台ずつ）　スペース のる・買う')),
 'pg3':panel(''.join(row(100+i*46,a,b) for i,(a,b) in enumerate([('エンジン','力 +2.5%'),('タイヤ','グリップ +1.2%'),('ブレーキ','止まる力 +2%'),('軽くする','重さ −0.8%')]))+hint('↑ ↓ えらぶ　スペース 強くする（どの乗り物にも きく）')),
 'pg4':panel(''.join(txt(t,34,93+i*34,15,'#fff',None,'start') for i,t in enumerate(['走る台数','ライバルの乗り物','特別なライバル','拳銃','見え方','ライバルの強さ','あいことば']))+txt('スペースで 出す・入れる',350,297,13,'#ffd400',None)+hint('↑ ↓ えらぶ　スペース かえる')),
 'pg5':panel(''.join(txt(a,24,74+i*23,13,'#ffd400',None,'start')+txt(b,166,74+i*23,13,'#fff',None,'start') for i,(a,b) in enumerate([('← →（A D）','まがる'),('↓（S）','ブレーキ。アクセルは 自動'),('F','拳銃。前の車を 自動でねらう'),('X','武器・あばれる（武器のある乗り物だけ）'),('1〜8','武器をえらぶ'),('V','見え方（うしろ／運転席）'),('Z','オート運転'),('Q','レースを やめる'),('道の線の色','緑=そのまま　黄=気をつけて　赤=ブレーキ'),('タブレット','左右のはし=まがる　下=ブレーキ　上=拳銃'),('3位まで','つぎのレースが ひらく')]))+hint('スペース もどる'))}
for i in range(8):FX[f'w{i+1}']=pic(27,24,rect(.5,.5,26,23,'#14161c',4,'fill-opacity=".55" stroke="#a9b0ba" stroke-width=".8"')+f'<g transform="translate(0,3)">{WI[i]}</g>'+txt(i+1,5,22,7.5,'#ffd400',None))
OPT=[['12台','24台','36台'],['まぜる','バイクだけ','車だけ'],['ときどき','たくさん','なし'],['全員が うつ','自分だけ','なし'],['うしろから','運転席から'],['やさしい','ふつう','つよい']]
for i,o in enumerate(OPT):
  for j,t in enumerate(o):FX[f'o{i+1}{j+1}']=pic(190,26,txt('◀',10,18.5,13,'#ffd400',None)+txt(t,95,19,15.5,'#fff',None)+txt('▶',180,18.5,13,'#ffd400',None))
for c in '0123456789/:.-':FX['d'+c]=pic(14,20,txt(c,7,17,18,'#fff','#14161c',ow=3))
MX=[];MY=[]
for i in range(30):
  FX[f'sky{i+1}']=sky(i);FX[f'far{i+1}']=far(i);p,q=cmap(i);FX[f'map{i+1}']=p;MX+=[a for a,b in q];MY+=[b for a,b in q]
  FX[f'c{i+1}']=pic(330,34,txt(CR[i]['n'],165,25,22,'#fff'))
for i,b in enumerate(BK):FX[f'n{i+1}']=pic(330,30,txt(b['n'],165,22,19 if len(b['n'])<15 else 16.5,'#fff'))
art=dict(FX)
for k in PM:
  if k=='l_flow':pass
  assert k not in art,k
  art[k]=ph(k)
# ---- 景色: コースごとに 目印4つまで（絵, 出やすさ%, 近さ, 広がり, 大きさ小, 大, うく高さ）
ROOM=dict(pago=(7,9,60),lant=(.6,1.6,5),mesa=(15,10,150,.6,1.9),gira=(2,4,45,.8,1.15),elep=(2.6,4,45,.7,1.15),neon=(9,4,60,.8,1.5),plane=(17,9,60),ctow=(6,14,60),hang=(15,8,60),cont=(7.5,3,60),crane=(14,12,70),ferr=(20,10,50),tent=(6,5,50,.7,1.3),ball=(5,8,90,.9,1.1,16),coas=(22,9,40),cast=(18,16,60),rtow=(4,6,70,.7,1.2),dome=(10,8,70,.6,1.3),mrok=(7,10,60),crat=(7,3,70,.4,1.8),dish=(5,6,60),mill=(6,10,70),flow=(.5,1,20,.8,1.6),icec=(4,5,60,.5,1.9),iglo=(4,5,45),bron=(10,10,60,.8,1.3),trex=(5,6,50,.8,1.3),fern=(1,1.5,25,.7,1.8),launch=(12,18,60),pyra=(32,26,110,.6,1.5),obel=(2,4,50),sphi=(14,12,50),cane=(1.4,2,30,.8,1.7),loli=(1.6,2,35,.8,1.8),cake=(9,7,50,.6,1.4),ligh=(6,8,40),turb=(4,14,90),crys=(4,4,60,.6,2.6),plan=(9,30,120,.8,2.0,34))
HOUSE={3:[('h_n1',16,14,60,.8,1.2),('h_n2',14,14,60,.8,1.2),('h_n3',10,14,80,.8,1.2)],8:[('h_d1',14,15,60,.6,1.1),('h_d2',14,12,60,.6,1.1)],9:[('h_d1',5,18,60,.5,.8)],16:[('h_n2',12,14,60,.8,1.2)],18:[('h_d1',6,20,60,.5,.8)]}
KEY=[k for k in PM if k[:2] in('l_','h_')];SCL=[round(PM[k][4]*100,3) for k in KEY]
E=[];RATE=[];NEAR=[];WID=[];S0=[];S1=[];UP=[];NO=[];GT=[];GN=[]
for t,A in enumerate(TH):
  q=[];gt='';gn=0;n=G[t*2]['n']
  for k,c in A.get('lm',[]):
    if k in('torii','rarch','donut','ring','holo'):gt='l_'+k;gn=c;continue
    rq=ROOM[k];rm,nr,sp=rq[:3];a,b=(rq[3],rq[4]) if len(rq)>3 else (.95,1.05);w=dict(pago=1.6,mesa=1.5,plane=2.4,ctow=2.5,hang=2,ferr=2,coas=1.7,cast=1.7,mrok=2,launch=2,pyra=1.8,sphi=1.8,cake=1.5,ligh=1.8,ball=1.4,plan=1.2).get(k,1.1)
    q.append(('l_'+k,min(30,c/(2*n)*100*w*1.8),(nr+rm)*a,sp*.6,a,b,rq[5] if len(rq)>5 else 0))
  q=(q+[(*h,0) for h in HOUSE.get(t,[])])[:4]
  while len(q)<4:q.append(('',0,1,1,1,1,0))
  for e in q:
    E.append(e[0]);RATE.append(r1(e[1],2)+.001);NEAR.append(r1(e[2],1));WID.append(r1(e[3],1));S0.append(e[4]+.001);S1.append(e[5]+.002);UP.append(e[6]);NO.append(KEY.index(e[0])+1 if e[0] else 1)
  GT.append(gt);GN.append(gn)
TRD=dict(rnd=(46,7,12),sak=(62,7,10),pin=(60,9,18),plm=(26,9,14),ded=(16,4,8),mom=(62,6,11),bam=(80,8,14),aca=(20,6,10),can=(34,5,9))
tr=[TRD.get(A['tr'],(0,1,2)) for A in TH]
# ---- 車
nw=lambda i:PM[f'v{i+1}_4'][1]*PM[f'v{i+1}_4'][4]
EYE=[1.18,1.02,.9,1.5,.84,1.95,1.1,1.12,1.42,1.15,1.72,1.5,1.2,1.17,1.18,1.95,1.35,.93,1.3,.98,2.2]
SPC=[30,31,32,62]
SPC=[i+1 for i,b in enumerate(BK) if b['n'] in('魔獣 ギガファング','武装要塞 アーセナル') or b['t']==18];assert len(SPC)==3,SPC
pow_=lambda b:b['vm']*.55+min(8.5*b['g'],b['kw']*930/b['m']/22)*4+b['g']*26
ORD=[i+1 for i,b in sorted(enumerate(BK),key=lambda q:pow_(q[1])) if i+1 not in SPC];assert len(ORD)==140
PRZ=[1,.75,.58,.46,.4,.35,.3,.26,.23,.2,.18,.16];purse=[round(2400*1.165**l/50)*50 for l in range(26)]
from bike_code import *
def assigned(src):
  o=[]
  for n in ast.walk(ast.parse(src)):
    for t in (n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,ast.AugAssign) else []):
      if isinstance(t,ast.Name) and t.id not in o:o.append(t.id)
  return o
V={'状態':'title','こま':0,'金':0,'総金':0,'進':0,'乗':1,'見車':1,'見レース':1,'ページ':1,'強項':1,'設項':1,'出発':0,'難':0,'コース番':1,'逆':0,'周数':2,'もうけ':0,'秒読み':0,
 '区数':0,'全長':1000,'道幅':6,'路肩':8,'濡':0,'台数':24,'自p':0,'自d':0,'自v':0,'自st':0,'自傾':0,'自転':0,'自HP':100,'自最大':100,'自グ':1,'自ブ':1,'自力':10,'自抵':.001,'自種':0,'無敵':0,'周':1,'時計':0,'順位':1,'撃破':0,'銃弾':12,'込め':0,'揺れ':0,'狙い':0,'警告':0,'怒':100,'怒中':0,'レーザー':0,'波':0,'武':1,'武数':0,'オート':0,'空向':0,'視点':1,'ブレーキ':0,'音程':0,'流れ':0}
L={'設定':[2,1,1,1,1,2,1],'設定数':[3,3,3,3,2,3,1],'台数表':[12,24,36],'強化':[0]*4,'持ち車':[1 if i==0 or i+1 in SPC else 0 for i in range(143)],'成績':[0]*60,'武回復':[round(w*100/30,3) for w in WP],
 '賞金':purse,'賞金割合':PRZ,'難しさ':[r['lv'] for r in RC],'レースの場所':[r['c']+1 for r in RC],'レースの向き':[1 if r['rev'] else 0 for r in RC],'名前':M['RVN'],'特別車':SPC,'強さ順':ORD,
 '型名':[b['n'] for b in BK],'型力':[r1(b['kw'],2) for b in BK],'型重':[r1(b['m'],1) for b in BK],'型抵':[r1(b['k'],4) for b in BK],'型グ':[r1(b['g'],3) for b in BK],'型ブ':[r1(b['b'],3) for b in BK],'型車':[b['car'] for b in BK],'型種':[b['t'] for b in BK],'型値':[b['p'] for b in BK],'型長':[r1(b['sz'][0],2) for b in BK],'型幅':[r1(b['sz'][1],2) for b in BK],
 '型縮':[round(PM[f'v{i+1}_4'][4]*100,4) for i in range(143)],'縮め':[r1(min(1.5,3.7/(2*b['sz'][0])),3) for b in BK],'型高':[r1(nw(i),2) for i in range(143)],'型席':['p_c%d'%b['cb'] if b['car'] else 'p_b%d'%b['t'] for b in BK],'型目':[EYE[b['cb']] if b['car'] else 1.25 for b in BK],
 '型最高':[r1(b['vm'],1) for b in BK],'型加速':[r1(min(1,min(9.5*b['g'],b['kw']*930/b['m']/12)/13.5),2) for b in BK],
 '区数表':[g['n'] for g in G],'はじめ表':[sum(g['n'] for g in G[:i]) for i in range(60)],'全長表':[round(g['L']) for g in G[::2]],'道幅表':[c['w'] for c in CR],'路肩表':[c['ro'] for c in CR],'濡れ表':[1 if A.get('wet') else 0 for A in TH],'固さ':[.45 if A.get('hd') or t==21 else 1 for t,A in enumerate(TH)],'明るさ表':[round(-34*A['nt'])+(-8 if A.get('wet') else 0) for A in TH],
 '全曲':[round(x*10000) for g in G for x in g['k']],'全高':[round(x*100) for g in G for x in g['y']],'全線':[round(x*100) for g in G for x in g['o']],'全速':[round(x*10) for g in G for x in g['v']],
 '色表':COL,'地図X':MX,'地図Y':MY,'目え':E,'目率':RATE,'目横':NEAR,'目広':WID,'目小':S0,'目大':S1,'目上':UP,'目番':NO,'絵縮':SCL,'門え':GT,'門数':GN,'木え':['t_'+A['tr'] if A['tr'] in TRD else '' for A in TH],'木率':[q[0] for q in tr],'木小':[q[1]+.01 for q in tr],'木大':[q[2]+.01 for q in tr]}
assert all(r['c'] is not None for r in RC) and [c['t'] for c in CR]==list(range(30))
for n in '結果 着順 名 路曲 路高 路線 路速 左え 左横 左大 左上 右え 右横 右大 右上 門 武気 順 車p 車d 車v 車向 車転 車無 車着 車癖 車腕 車銃 車連 車武 車欲 車型 車力 車抵 車HP 車最 弾p 弾d 弾v 弾種 弾的 弾時 弾主 効p 効d 効h 効え 効大 効伸 効時 効長 線主 線的 線当 線時'.split():L[n]=[]
def loc(src,extra=''):return {k:0 for k in assigned(src)+(extra+' 衝 流れ i_ j_').split() if k not in V and k not in BVARS}
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
def engine(put):
  n=int(R*2);b=[0.]*n;q=random.Random(3);lo=0.
  for i in range(n):
    p=(i*110/R)%1;lo+=(q.uniform(-1,1)-lo)*.08;b[i]=(.55*(2*p-1)+.3*math.sin(p*12.566+.6)+.25*math.sin(p*3*6.2832))*(.8+.2*math.sin(i*55/R*6.2832))*.16+lo*.25
  return snd(put,'engine',b,2)
SPR=[dict(name='ゲーム',cos={'k':FX['spark']},src=FLOW,vars=loc(FLOW)),dict(name='レース',cos={'k':FX['smoke']},src=LOGIC,vars=loc(LOGIC)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW),lists=DRAWL.split()),dict(name='エンジン',cos={'k':FX['e1']},src=ENGINE,snd=[engine])]
sub=lambda t,s,c='#FFD400',z=40:card([(t,z,c),(s,14)])
bn={'title':card([('リアルバイクGP',50,'#FFD400'),('スクラッチ版',15,'#E8F0FF'),('バイク72台・車71台・60レース',16),('スペースキーで スタート',20)]),
 'howto':card([('あそびかた',22,'#FFD400'),('← → まがる　↓ ブレーキ　アクセルは 自動',13),('F 拳銃（全部の乗り物についている）　X 武器・あばれる',13),('V 見え方（うしろ／運転席）　Z オート運転　Q やめる',13),('道の線が 赤くなったら ブレーキ。カーブは 内がわへ',13,'#7AFFD0'),('3位までに入ると つぎのレースが ひらく',13),('最強の バイクと ジープは 最初から 乗れる（2 乗り物）',13,'#FF9A6A'),('スペースキーで メニューへ',18,'#FFD400')],440,'#14161c'),
 'n3':card([('3',90,'#FF5A4A')]),'n2':card([('2',90,'#FFA030')]),'n1':card([('1',90,'#FFE060')]),'go':card([('GO!',90,'#50F080')]),'goal':card([('ゴール！',64,'#FFD400')]),'lap':card([('つぎの周！',30)]),'final':card([('さいごの 1周！',34,'#FF7A5A')]),
 'ko':card([('げきは！',30,'#FFD400')]),'dodge':card([('よけた！',28,'#7AFFD0')]),'rage':card([('ギガファングが あばれる！',28,'#FF5A2A')]),'down':card([('やられた！ すぐ もどるよ',26,'#FF8A7A')])}
songs=[('title',112,[69,0,72,76,0,74,72,0,71,0,67,71,74,0,72,0,69,0,72,76,0,79,77,76,74,72,71,0,69,0,0,0],[45,41,43,40],'triangle'),
 ('race',152,[64,0,64,67,0,64,71,0,69,67,0,64,62,0,64,0,64,0,64,67,0,71,74,0,72,71,0,67,66,0,62,0],[40,43,45,38],'sawtooth'),
 ('race2',146,[57,60,64,0,64,62,60,0,62,0,59,0,55,0,59,0,57,60,64,0,69,67,64,0,65,64,62,60,59,0,56,0],[45,43,41,40],'square'),
 ('race3',164,[64,0,65,64,0,71,0,70,0,67,0,65,64,0,63,0,64,0,65,64,0,72,0,71,0,68,0,65,64,0,63,0],[40,41,40,38],'sawtooth')]
SFX=[one('gun',('n',0,.07,.3),(210,0,.06,'square',.12,.4)),one('boom',('n',0,.6,.34),(80,0,.5,'triangle',.3,.4)),one('crash',('n',0,.5,.34),(110,0,.3,'sawtooth',.16,.4),('n',.16,.12,.2),('n',.33,.1,.14)),one('bump2',('n',0,.1,.22),(150,0,.1,'triangle',.2,.5)),
 one('missile',('n',0,.4,.16),(380,0,.4,'triangle',.14,2.2)),one('laser',(1300,0,.12,'sawtooth',.07,.8),(655,0,.12,'square',.05,1.1)),one('fire2',('n',0,.3,.16)),one('warn',(520,0,.2,'square',.1,.7),(520,.28,.2,'square',.1,.7))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners=bn,backdrops={'道':pic(480,360,rect(0,0,480,360,'#20242c'))},mon=[],lmon=[('結果',246,40,228,288)],songs=songs,sfx=SFX,
 about='リアルバイクGP スクラッチ版\n\n← → まがる　↓ ブレーキ（アクセルは自動）　F 拳銃　X 武器・あばれる　1〜8 武器をえらぶ\nV 見え方　Z オート運転　Q やめる\n\n3位までに入ると つぎのレースが ひらく。\n\n改造のヒント\n・乗り物の強さ: リスト「型力」「型重」「型グ」「型ブ」\n・ねだん: リスト「型値」\n・台数: リスト「台数表」\n・お金: 変数「金」\n・絵は「画面」スプライト。動きは「レース」スプライト')
if __name__=='__main__':build(H+'/../bike-gp.sb3',GAME)
