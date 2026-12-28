"""百人分身！忍者大合戦 スクラッチ版。かぎなわ・分身・忍術・変化で 城を落とす 3D の合戦ゲーム。
写真(ninja-art.zip)は、ブラウザ版の 3D モデルを 5方向から うつしたもの。36話・刀・忍術・敵の強さも 同じデータ。"""
from common import *
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/ninja-art.zip');AR=M['AR'];KT=M['KT'];FM=M['FM'];BD=M['BD'];BM=M['BM'];UPS=M['UPS']
from ninja_code import FLOW,LOGIC,DRAW as DR
GOLD='#ffb52e';PAN='#17131f';TXT='#f6f1e4';RED='#d8402c'
rn=random.Random(4);r3=lambda v:round(v,4)
SKY=[(hx(a['s'][0]),hx(a['s'][1])) for a in AR];GRD=[(hx(a['g'][0]),hx(a['g'][1])) for a in AR]
def sky(i):
  lo,hi=SKY[i];b=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".4" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient></defs>'+rect(0,0,480,420,'url(#g)')
  if AR[i]['nt']>.5:b+=''.join(circ(rn.randint(4,476),rn.randint(10,360),rn.choice([.7,1,1.5]),'#fff','fill-opacity=".85"') for _ in range(80))+circ(370,235,30,'#fff6d8')+circ(362,228,5,'#e8dcb0')+circ(378,246,7,'#e8dcb0')
  else:
    b+=circ(380,235,18,'#fffbe0' if i!=4 else '#ffb070','fill-opacity=".9"')
    for _ in range(6):
      x,y,s=rn.randint(20,460),rn.randint(180,345),rn.uniform(.6,1.4);c='#ffffff' if i!=4 else '#5a2a30'
      b+=elli(x,y,34*s,8*s,c,'fill-opacity=".55"')+elli(x+14*s,y-6*s,18*s,9*s,c,'fill-opacity=".55"')
  return pic(480,420,b,240,290)
def mount(i):
  far=mix(GRD[i][0],SKY[i][0],.6);nr=mix(GRD[i][0],SKY[i][0],.3);hi=i in(2,3,4,5)
  def ridge(c,h,n):
    ys=[rn.uniform(.25,1)*h for _ in range(n)];ys.append(ys[0]);w=490/n
    return poly('0,90 '+''.join(f'{k*w:.0f},{90-ys[k]:.0f} ' for k in range(n+1))+'490,90',c)
  b=ridge(far,74 if hi else 48,10)
  if i in(0,3):b+=poly('150,90 245,8 340,90',mix(far,'#4a6a9a',.35))+poly('222,28 245,8 268,28 258,34 250,27 242,36 234,27','#ffffff')
  if i==4:b+=poly('150,90 225,14 265,14 340,90',mix(far,'#000000',.25))+path('M225,14 L245,26 L265,14 L256,34 L248,60 L240,30 Z','#ff7a2a')
  return pic(490,90,b+ridge(nr,28,17),245,88)
def ground(i):
  a,b_=GRD[i];f=SKY[i][0];m=mix(b_,a,.5)
  return pic(480,480,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(m,f,.5)}"/><stop offset=".05" stop-color="{mix(m,f,.22)}"/><stop offset=".16" stop-color="{m}"/><stop offset="1" stop-color="{a}"/></linearGradient></defs>'+rect(0,0,480,480,'url(#g)'),240,200)
def tuft(i):
  a,b_=GRD[i]
  if i in(3,4,5):c=mix(a,'#000000',.2);return pic(20,8,elli(6,5,5,3,c)+elli(14,6,4,2,mix(c,'#ffffff',.2)),10,7)
  c,d=mix(b_,'#ffffff',.15),mix(a,'#000000',.12);return pic(24,18,''.join(poly(f'{12+x*2.2-1.6},17 {12+x*2.2+1.6},17 {12+x*4.4},{h}',d if x%2 else c) for x,h in((-2,6),(-1,2),(0,0),(1,3),(2,7))),12,17)
TI=['にんむ','刀','忍術','変化','仲間','修行']
row=lambda c,s:pic(212,32,rect(1,1,210,30,c,6,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('操作のしかた',21),('W A S D 走る（F おしながら 速く）　← → ↑ ↓ まわりを見る',13.5),('J か クリック　近くは 刀、遠くは しゅりけん',13.5),('スペース ジャンプ・二だんジャンプ・長おしで たこに乗る',13.5),('K かぎなわ（まん中の丸が 緑のとき とべる）',13.5),('かべに向かって走ると かけ上がる　　C 一しゅんで よける',13.5),('T 分身の術　　Q・E 忍術',13.5),('R 大きな生き物に 変化（変化中は K で 大わざ）',13.5),('V 忍者の目から見る　　Z オート　　P 一時停止',13.5),('敵の うしろから 近づいて切ると 暗殺できる。',13),('敵は からくりの兵。頭の上の「…」は まだ気づいていない。',13),('スペースで もどる',13)]
maru=lambda a:pic(44,44,circ(22,22,19,'#0e0c18','fill-opacity=".78"')+circ(22,22,19,'none',f'stroke="{GOLD if a else "#5a5670"}" stroke-width="{3 if a else 2}"'))
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('百人分身！',30,'#ffffff'),('忍者大合戦',50,GOLD),('スクラッチ版',12,'#fff'),('かぎなわで 屋根へ とび、分身の術で 100人に ふえろ。',14),('大ガマや 竜に 変化して、からくりの城を 落とせ！',14)],460),'obi':pic(440,46,rect(0,0,440,46,PAN,10,'fill-opacity=".62"')),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#2a2036')+rect(10,8,460,344,PAN,12,st(RED,2))+''.join(txt(t,240,40+i*27,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,12,f'fill-opacity=".92" stroke="{RED}" stroke-width="2.5"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて 里へ',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".85"')+rect(0,28,480,332,PAN,0,'fill-opacity=".5"')),
 'stage':pic(236,150,elli(118,126,96,9,'#000','fill-opacity=".35"')),
 'row0':row('#2a2434','#564e68'),'row1':row('#6a2a20',GOLD),
 'bl':bt('← 前の6つ',100,22,'#f6f3e4',12),'br':bt('次の6つ →',100,22,'#f6f3e4',12),'end0':bt('∞ 終わらない戦い（F）',206,20,'#a8a2b4',11.5),'end1':bt('∞ 終わらない戦い（F）',206,20,GOLD,11.5),
 'bgo':bt('にんむへ！（スペース）',200,32,GOLD,16),'bbuy':bt('手に入れる（スペース）',190,28,GOLD,13),'bbuy0':bt('小判が たりない',190,28,'#8a8698',13),'buse':bt('使う（スペース）',190,28,'#8fe0a0',13),'busing':bt('使っている',190,28,'#8fd0ff',13),'bout':bt('いっしょに行く（スペースで はずす）',212,28,'#8fd0ff',11.5),
 'bnext':bt('次の話へ（スペース）',180,30,GOLD,13),'bagain':bt('もう一度（スペース）',180,30,GOLD,13),'bbase':bt('里へ（Q）',150,30,'#f6f3e4',13),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#231500',.8))),
 'result':pic(420,290,rect(2,2,416,286,PAN,12,f'fill-opacity=".9" stroke="{GOLD}" stroke-width="2.5"')),
 'life':pic(12,14,circ(6,6,5,'#20242e',st('#0a0a10',1))+rect(1.5,4.2,9,3,'#ffd8b0',1)+rect(1,2,10,1.8,RED)+rect(2.5,10,7,4,'#20242e',1.5)),
 'map':pic(80,80,circ(40,40,38,'#0e0c18','fill-opacity=".7" stroke="#c8b8d8" stroke-opacity=".6" stroke-width="1.5"')+poly('40,33 44,45 36,45','#ffd060')),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2',GOLD,st('#14180f',2.5)),17,15),'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".45" stop-color="#e62814" stop-opacity="0"/><stop offset="1" stop-color="#e62814" stop-opacity=".9"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'shu':pic(24,24,poly('12,0 14.5,9.5 24,12 14.5,14.5 12,24 9.5,14.5 0,12 9.5,9.5','#dfe6f0',st('#2a3040',1.4))+circ(12,12,2.2,'#2a3040')),
 'aim0':pic(16,16,circ(8,8,5,'none','stroke="#fff" stroke-opacity=".9" stroke-width="1.6"')+circ(8,8,1,'#fff')),'aim1':pic(26,26,circ(13,13,10,'none','stroke="#0a2a14" stroke-width="4"')+circ(13,13,10,'none','stroke="#7affa0" stroke-width="2.4"')+circ(13,13,1.6,'#7affa0')),'maru0':maru(0),'maru1':maru(1)})
for i,n in enumerate(TI):
  for q,c,t in((0,'#2a2434','#b9b2c8'),(1,GOLD,'#231500')):art[f't{q}{i+1}']=pic(62,24,rect(1,1,60,22,c,5,'stroke="#0c0a12" stroke-width="1.5"')+txt(f'{i+1} {n}',31,16,10.5,t,None))
for n,c in(('A','#2a7ad8'),('E','#d83a20'),('B','#ffb520'),('W','#d8d0e0')):
  for i,r in enumerate((7,13,24)):art[f'k{n}{i+1}']=pic(102,r*2+4,elli(51,r+2,50,r,'#101018','fill-opacity=".38"')+elli(51,r+2,48,r-1.5,'none',f'stroke="{c}" stroke-width="4" stroke-opacity=".9"'))
for i in range(6):
  art[f'sky{i+1}']=sky(i);art[f'mt{i+1}']=mount(i);art[f'gr{i+1}']=ground(i);art[f'tf{i+1}']=tuft(i)
  art[f'pt{i+1}']=pic(200,50,elli(100,25,96,22,mix(GRD[i][0],'#000000',.1),'fill-opacity=".34"')+elli(70,22,50,12,GRD[i][1],'fill-opacity=".35"'))
DRAW=DR
for k,p in(('scr','scr'),('cage','cage'),('n','n0_02'),('kit','kit'),('tor','tor0'),('r','r1')):DRAW=DRAW.replace(f"図比['{k}']",str(r3(PM[p][4]*100)))
DRAW+=TEXT
# ---- 建物の形: (半はばx, 半はばz, 下, ふちの高さ, 頂上の高さ, 屋根か)
def house(w,d,h):return [(w/2,d/2,0,h,h,0),(w/2+1,d/2+1,h,h,h*1.62,1)]
def yag(n,s=5.4,b=3.6):
  o=[((s+1.6)/2,(s+1.6)/2,0,b,b,0)];y,q=b,s
  for i in range(n):
    o.append((q/2,q/2,y,y+3.4,y+3.4,0));y+=3.4;rh=2.8 if i==n-1 else 1.5;o.append((q/2+1.1,q/2+1.1,y,y,y+rh,1));y+=0 if i==n-1 else .7;q*=.78
  return o
def keep(a):
  n=min(6,3+int(a*.6));s=11+a*.9;b=5;o=[((s+7)/2,)*2+(0,2.75,2.75,0),((s+3.4)/2,)*2+(2.75,5,5,0)];y,q=b,s
  for i in range(n):
    h=3.8 if i else 4.6;o.append((q/2,q*.43,y,y+h,y+h,0));y+=h;rh=4.4 if i==n-1 else 2.2;o.append((q/2+1.7,q*.43+1.7,y,y,y+rh,1))
    if i<n-1:y+=1;q*=.8
  return o
BT=[house(6,6,3.4),house(7.6,5.6,4),house(5.6,7.4,3.7),yag(1),yag(2),[(6,.9,0,4.2,4.2,0),(6,1.6,4.2,4.2,5.3,1)],[(5.9,2,0,8,8,0),(7.25,3.2,8,8,11,1)]]+[keep(a) for a in range(6)]
flat=[t for b in BT for t in b];WD=[max(t[0] for t in b)+.9 for b in BT];WD[5]=4.6;WZ=[max(t[1] for t in b)+.9 for b in BT]
KN=['h1','h2','h3','y1','y2','w','g']+['t']*6
UN=M['UN'];EK=['yari','yumi','tep','sam','nin','oni','gen'];U=[UN[k] for k in EK]
MD=['scroll','gen','cage','guard','war','boss']
col=lambda c:'#%02x%02x%02x'%tuple(int(min(1,v)*255) for v in c)
EC=[col(e['c']) for e in M['EL']]
swt=lambda k:f"強さ {round(16*k['a'])}"+('' if k['e']<0 else '　'+M['EL'][k['e']]['n']+'の力')+('　長い' if k['r'] else '')+('' if k['q']==1 else '　はやい' if k['q']<1 else '　おそい')
own=[0]*98
for i in(36,48,55,72,78,79):own[i]=1
FT=[f['t'].replace('右クリックで','Kで').replace('右クリック','K') for f in FM]
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'scroll','札':1,'金':300,'進み':0,'最高':0,'ねだん':0,'ほうび':0,'かせぎ':0,'新':0,'視点':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','刀選':1,'服選':0,'変選':1,'術場':1,'無限':0,'組分':1,'地平':0,'拡':300,'s1':0,'c1':1,'sp':0,'cp':1,'カ距':5.6}
V.update({k:0 for k in '時 時番 終 勝 理由 倒数 暗殺 こわし 稼ぎ 波 揺 自動 続自動 敵数 分数 残り 赤み 無敵 目 俯 目x cx cz 高c 見下 倒れ 起き 狙い 回り 凧 突き 縄 縄有 気 変力 変化中 変残 変f 分待 術待1 術待2 王溜 王x 王y 王z 巻有 巻x 巻y 巻z 助数 必要 天番 城L 城z 文t 文T 文1 文2'.split()})
sp=lambda f,g,h,k:[f(u) for u in U]+[g]*3+[h(b,i) for i,b in enumerate(BM)]+[k(b,i) for i,b in enumerate(BM)]
L={'持':own,'選記':[1]*6,'星面':[0]*36,'組札':[1,2],'術組':[1,8],'強':[0]*8,'強最':[u[3] for u in UPS],
 '品始':[0,36,48,72,78,90],'品数':[36,12,24,6,12,8],
 '品名':M['SN']+[k['n'] for k in KT]+M['JN']+[f['n'] for f in FM]+[b['n'] for b in BD]+[u[1] for u in UPS],
 '品文':[M['MN'][MD[i%6]] for i in range(36)]+[swt(k) for k in KT]+[M['EL'][i%6]['t'] for i in range(24)]+FT+[M['EL'][b['e']]['n']+'の忍術を 使ってくれる' for b in BD]+[u[2] for u in UPS],
 '品値':[0]*36+[k['p'] for k in KT]+M['JP']+[f['p'] for f in FM]+[b['p'] for b in BD]+[0]*8,
 '札説':['','刀をえらぶ','Q と E で使う 忍術を 2つ','戦って 力がたまると R で変化','★の仲間と いっしょに戦う','小判で 強くなる'],
 '型順':MD,'域名':[a['n'] for a in AR],'夜':[a['nt'] for a in AR],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 '刀攻':[k['a'] for k in KT],'刀投':[r3(k['a']**.8) for k in KT],'刀長':[k['r'] for k in KT],'刀遅':[k['q'] for k in KT],'刀属':[k['e']+1 for k in KT],'刀線':['#dfeaff' if k['e']<0 else EC[k['e']] for k in KT],
 '属色':EC,'形色':['#dfe6f0','#6a5030','#ffd080','#ffffff','#ffe0a0'],'形待':[.8,1.6,4,4],'仲属':[b['e']+1 for b in BD],'仲服':[b['c'] for b in BD],'仲刀':[5,6,9,8,10,6],'兵服':[3,4,9],
 '種命':sp(lambda u:u['hp'],100,lambda b,i:FM[i]['hp'],lambda b,i:1000),'種攻':sp(lambda u:u['d'],1,lambda b,i:1,lambda b,i:1),'種間':sp(lambda u:u['cd'],1,lambda b,i:1,lambda b,i:1),'種届':sp(lambda u:u['rg'],2.7,lambda b,i:5,lambda b,i:5),'種速':sp(lambda u:u['sp'],10.5,lambda b,i:FM[i]['sp'],lambda b,i:r3(FM[i]['sp']*.55)),
 '種点':sp(lambda u:u['v'],0,lambda b,i:0,lambda b,i:0),'種弾':sp(lambda u:u.get('pr',0),0,lambda b,i:0,lambda b,i:0),'種大':sp(lambda u:u.get('S',1),1,lambda b,i:1,lambda b,i:1),'種半':sp(lambda u:.5,.5,lambda b,i:b['r'],lambda b,i:b['r']),'種高':sp(lambda u:1.8,1.8,lambda b,i:b['h'],lambda b,i:b['h']),'種飛':sp(lambda u:0,0,lambda b,i:b['fly'],lambda b,i:b['fly']),
 '種比':[r3(PM[f'e{i+1}_02'][4]*100) for i in range(7)]+[r3(PM['n0_02'][4]*100)]*3+[r3(PM[f'b{i+1}_02'][4]*100) for i in range(6)]+[r3(PM[f'm{i+1}_02'][4]*100) for i in range(6)],'獣字':[f'b{i}' for i in range(1,7)]+[f'm{i}' for i in range(1,7)],
 '獣届':[6,0,5.5,5,8,6.5],'獣間':[.7,.28,.34,.5,.85,.6],'獣待':[1.1,2.2,2,2,2.6,0],'図幅':[PM[f'b{i+1}_02'][0] for i in range(6)],'図高':[PM[f'b{i+1}_02'][1] for i in range(6)],
 '層w':[r3(t[0]) for t in flat],'層d':[r3(t[1]) for t in flat],'層下':[r3(t[2]) for t in flat],'層頂':[r3(t[4]) for t in flat],'層屋':[t[5] for t in flat],'層始':[1+sum(len(b) for b in BT[:i]) for i in range(13)],'層数':[len(b) for b in BT],'層高':[r3(max(t[4] for t in b)) for b in BT],'層ひろw':[r3(v) for v in WD],'層ひろd':[r3(v) for v in WZ],
 '建絵':KN,'建比':[r3(PM[(k+'1_02') if k!='t' else f't{i-6}_02'][4]*100) for i,k in enumerate(KN)],'地図ます':[],'建箱':[0]*110,
 '木数':[80,110,70,86,60,50],'木比':[r3(PM[f't{i+1}'][4]*100) for i in range(6)],
 '模x':[rn.randint(0,99)*1.5%72 for _ in range(48)],'模z':[rn.randint(0,99)*1.5%72 for _ in range(48)],'頭':[0]*150,'次':[0]*520,'深':[0]*520,'横':[0]*520,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','brk','roar','warp','zap','ui'],'音時':[0]*15}
FX=[(s*(8+k*8),-11.5,1,'nob') for k in range(4) for s in(-1,1)]+[(5.6,-12,1,'lan')]+[(7 if i%2 else -7,-50-(i//2)*12,0,'lan') for i in range(8)]+[(0,-97,0,'tor0')]
L.update({'飾x':[f[0] for f in FX],'飾z':[f[1] for f in FX],'飾寄':[f[2] for f in FX],'飾絵':[f[3] for f in FX],'飾比':[r3(PM[f[3]][4]*100) for f in FX]})
for q in '種 組 x y z f 命 最 攻 速 大 半 高 間 撃 考 癖 歩 光 燃 遅 眩 vx vy vz 死 起 的 見 立 年 家x 家z 波 技 横 刀 服 属 名'.split():L['体'+q]=[0]*105
for q in 'x z 大 倒 岩'.split():L['木'+q]=[-1 if q=='倒' else 0]*150
from ninja_code import ALL
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',100,[69,0,71,72,76,0,72,71,69,0,65,64,65,0,64,0],[45,41,43,40],'triangle'),song('war',150,[57,0,58,57,64,0,62,58,57,0,53,52,53,0,52,0],[45,46,41,40],'square'),song('bossm',170,[52,0,53,52,58,0,57,53,52,0,50,52,53,57,53,0],[40,41,40,38],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='里',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='戦い',cos=dot(RED),src=LOGIC,vars=loc(LOGIC,前鍵='',カ高=2.1,カ大=1)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#2a2036'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='百人分身！忍者大合戦 スクラッチ版\n\nかぎなわで 屋根へ とび、分身の術で 100人に ふえて、からくりの城を 落とそう。36話・刀12本・忍術24種・変化6種・仲間12人・終わらない戦い。\n\nW A S D 走る　F 速く　矢印 まわりを見る　J 刀と しゅりけん　スペース ジャンプ　K かぎなわ\nT 分身　Q E 忍術　R 変化　C よける　V 目線　Z オート　P 一時停止\n里: 矢印とスペース　1〜6 画面　C あいことば　H あそびかた')
if __name__=='__main__':build(H+'/../ninja-clones.sb3',GAME)
