"""恐竜大王国 スクラッチ版。自分が恐竜になって、むれをひきいて戦う 3D の合戦ゲーム。
恐竜の写真(dino-art.zip)は、ブラウザ版の 3D モデルを 5方向から うつしたもの。種類・強さ・50ステージも 同じデータ。"""
from common import *
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/dino-art.zip');TY=M['TY'];REG=M['REG'];STG=M['STG'];UPS=M['UPS'];IX={t['k']:i+1 for i,t in enumerate(TY)}
import dino_code as D
from dino_code import FLOW,LOGIC,DRAW as DR
GOLD='#ffb52e';PAN='#1c220f';TXT='#f6f3e4'
rn=random.Random(3)
def sky(i):
  r=REG[i];lo,hi=hx(r[3]),hx(r[4]);b=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".45" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient></defs>'+rect(0,0,480,420,'url(#g)')
  if i in(7,9):b+=''.join(circ(rn.randint(4,476),rn.randint(10,360),rn.choice([.7,1,1.5]),'#fff','fill-opacity=".85"') for _ in range(70))+(circ(370,250,22,'#fff6d8')+circ(379,243,20,mix(hi,lo,.5),'fill-opacity=".55"') if i==7 else circ(360,230,34,'#e8b0a0')+elli(360,230,62,9,'none','stroke="#f8d0b0" stroke-width="3" transform="rotate(-18 360 230)"'))
  else:
    b+=circ(380,235,17,'#fffbe0','fill-opacity=".9"')
    for _ in range(6 if i!=5 else 9):
      x,y,s=rn.randint(20,460),rn.randint(180,345),rn.uniform(.6,1.4);c='#ffffff' if i!=5 else '#4a2a2a'
      b+=elli(x,y,34*s,8*s,c,'fill-opacity=".55"')+elli(x+14*s,y-6*s,18*s,9*s,c,'fill-opacity=".55"')
  return pic(480,420,b,240,290)
def mount(i):
  r=REG[i];far=mix(hx(r[2]),hx(r[3]),.55);nr=mix(hx(r[2]),hx(r[3]),.25)
  def ridge(c,h,n,cone=0):
    ys=[rn.uniform(.25,1)*h for _ in range(n)];ys.append(ys[0]);w=490/n
    if cone:p=''.join(f'{k*w:.0f},{90-ys[k]:.0f} {(k+.5)*w:.0f},{90-h*.15:.0f} ' for k in range(n+1))
    else:p=''.join(f'{k*w:.0f},{90-ys[k]:.0f} ' for k in range(n+1))
    return poly('0,90 '+p+'490,90',c)
  b=ridge(far,72 if i in(4,5,6,9) else 46,10,i in(4,5,6,9))
  if i==5:b+=poly('150,90 225,14 265,14 340,90',mix(far,'#000000',.25))+path('M225,14 L245,26 L265,14 L256,34 L248,60 L240,30 Z','#ff7a2a')+elli(245,8,24,8,'#5a3a3a')
  if i==8:b+=''.join(elli(rn.randint(70,420),88-rn.randint(0,16),rn.randint(30,70),12,'#ffffff','fill-opacity=".8"') for _ in range(9))
  b+=ridge(nr,28,17)
  return pic(490,90,b,245,88)
def ground(i):
  a,b_,f=hx(REG[i][1]),hx(REG[i][2]),hx(REG[i][3]);m=mix(b_,a,.55)
  return pic(480,480,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(m,f,.5)}"/><stop offset=".05" stop-color="{mix(m,f,.22)}"/><stop offset=".16" stop-color="{m}"/><stop offset="1" stop-color="{mix(a,b_,.25)}"/></linearGradient></defs>'+rect(0,0,480,480,'url(#g)'),240,200)
def tuft(i):
  a,b_=hx(REG[i][1]),hx(REG[i][2])
  if i in(2,5,9):c=mix(b_,'#000000',.2);return pic(20,8,elli(6,5,5,3,c)+elli(14,6,4,2,mix(c,'#ffffff',.2)),10,7)
  c,d=mix(a,'#ffffff',.18),mix(b_,'#000000',.1);return pic(24,18,''.join(poly(f'{12+x*2.2-1.6},17 {12+x*2.2+1.6},17 {12+x*4.4},{h}',d if x%2 else c) for x,h in((-2,6),(-1,2),(0,0),(1,3),(2,7))),12,17)
TI=[('出げき','1'),('自分の恐竜','2'),('仲間','3'),('強化','4')]
row=lambda c,s:pic(212,32,rect(1,1,210,30,c,6,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('操作のしかた',22),('W A S D 歩く　　← → ↑ ↓ まわりを見る',14),('J か クリック かみつく（おしっぱなしで れんぞく）',14),('E 必殺わざ（恐竜ごとに ちがう）',14),('スペース ジャンプ（つばさがあれば 高く飛ぶ）　Q 走る',14),('F つぎの恐竜に変身　　R 大王変身（ゲージがたまったら）',14),('T 援軍をよぶ　　V 恐竜の目から見る',14),('1 攻めろ　2 集まれ　3 守れ　4 ねらえ（仲間への命令）',14),('Z オート　　P 一時停止',14),('敵が落とす肉を食べると、レベル5まで 大きく進化する。',13),('赤い丸が出たら、外へ にげよう。　　スペースで もどる',13)]
jaw=lambda up:pic(480,70,(lambda f:f)(path('M0,0 L480,0 L480,28 Q240,52 0,28 Z','#301e16')+''.join(poly(f'{(i+.5)*37-9:.0f},{27+9*(1-((i-6)/6)**2):.0f} {(i+.5)*37+9:.0f},{27+9*(1-((i-6)/6)**2):.0f} {(i+.5)*37:.0f},{46+13*(1-((i-6)/6)**2):.0f}','#fff6e0') for i in range(13))) if up else '<g transform="translate(0,70) scale(1,-1)">'+jaw(1)[0]+'</g>',240,0 if up else 70)
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('恐竜大王国',56,GOLD),('スクラッチ版',12,'#fff'),('きみは恐竜。むれを ひきいて、大王になれ！',15),('恐竜60種　50ステージ',13)],470),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#28351a')+rect(10,8,460,344,PAN,12,st('#8fe05a',2))+''.join(txt(t,240,42+i*30,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,12,'fill-opacity=".92" stroke="#8fe05a" stroke-width="2.5"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて 基地へ',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".85"')+rect(0,28,480,332,PAN,0,'fill-opacity=".5"')),
 'stage':pic(236,150,elli(118,140,100,9,'#000','fill-opacity=".35"')),
 'row0':row('#28301a','#4d5a38'),'row1':row('#5c4a16',GOLD),'clear':pic(40,16,txt('クリア',20,12,10,'#8fe05a',None)),
 'bl':bt('← 前の章',100,24,'#f6f3e4',12),'br':bt('次の章 →',100,24,'#f6f3e4',12),'end0':bt('∞ 終わらない戦い',200,20,'#b9bd9c',12),'end1':bt('∞ 終わらない戦い',200,20,GOLD,12),
 'bgo':bt('出げき！（スペース）',200,34,GOLD,17),'bbuy':bt('手に入れる（スペース）',170,24,GOLD,12),'bbuy0':bt('コインが たりない',170,24,'#8a8a78',12),'buse':bt('使う（スペース）',170,24,'#8fe05a',12),'busing':bt('使っている',170,24,'#8fd0ff',12),'bin':bt('変身組に 入れる（F）',170,22,'#f6f3e4',12),'bout':bt('変身組から はずす（F）',170,22,'#f6f3e4',12),
 'bnext':bt('次のステージへ（スペース）',180,30,GOLD,13),'bagain':bt('もう一度（スペース）',180,30,GOLD,13),'bbase':bt('基地へ（Q）',150,30,'#f6f3e4',13),
 'up0':pic(460,38,rect(1,1,458,36,'#28301a',6,'fill-opacity=".92" stroke="#4d5a38" stroke-width="1.6"')),'up1':pic(460,38,rect(1,1,458,36,'#5c4a16',6,f'fill-opacity=".95" stroke="{GOLD}" stroke-width="2"')),
 'c0':pic(40,24,rect(1,1,38,22,'#20270f',4,'fill-opacity=".85" stroke="#4d5a38" stroke-width="1"')),'c1':pic(40,24,rect(1,1,38,22,'#8a6a1c',4,'stroke="#ffd060" stroke-width="2"')),'c2':pic(40,24,rect(1,1,38,22,'#3f6a34',4,'stroke="#8fe05a" stroke-width="1.2"')),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#231500',.8))),'dot':pic(10,10,circ(5,5,3.6,'#ffd98a',st('#231500',1))),
 'result':pic(420,290,rect(2,2,416,286,PAN,12,f'fill-opacity=".88" stroke="{GOLD}" stroke-width="2.5"')),
 'life':pic(12,15,elli(6,7.5,4.6,6.2,'#8fe05a',st('#14180f',1.2))),'map':pic(80,80,circ(40,40,38,'#181e0e','fill-opacity=".66" stroke="#c8d296" stroke-opacity=".6" stroke-width="1.5"')+poly('40,33 44,45 36,45','#fff')),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2',GOLD,st('#14180f',2.5)),17,15),'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".45" stop-color="#e62814" stop-opacity="0"/><stop offset="1" stop-color="#e62814" stop-opacity=".9"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'jawU':jaw(1),'jawD':jaw(0),'fE':pic(40,24,path('M1,2 Q20,-3 38,6 L30,13 L38,21 Q20,14 1,20 Z','#ff5040',st('#5a1810',1)),1,11),'fA':pic(40,24,path('M1,2 Q20,-3 38,6 L30,13 L38,21 Q20,14 1,20 Z','#4ab0ff',st('#143a5a',1)),1,11)})
for i,(n,k) in enumerate(TI):
  for q,c,t in((0,'#28301a','#b9bd9c'),(1,GOLD,'#231500')):art[f't{q}{i+1}']=pic(86,24,rect(1,1,84,22,c,5,'stroke="#14180f" stroke-width="1.5"')+txt(f'{k} {n}',43,16,11.5,t,None))
for n,c in(('A','#2a7ad8'),('E','#d83a20'),('B','#ffb520')):
  for i,r in enumerate((7,13,24)):art[f'k{n}{i+1}']=pic(102,r*2+4,elli(51,r+2,50,r,'#101408','fill-opacity=".38"')+elli(51,r+2,48,r-1.5,'none',f'stroke="{c}" stroke-width="4" stroke-opacity=".9"'))
for i in range(10):
  art[f'sky{i+1}']=sky(i);art[f'mt{i+1}']=mount(i);art[f'gr{i+1}']=ground(i);art[f'tf{i+1}']=tuft(i)
  art[f'pt{i+1}']=pic(200,50,elli(100,25,96,22,mix(hx(REG[i][2]),'#000000',.08),'fill-opacity=".38"')+elli(70,22,50,12,hx(REG[i][1]),'fill-opacity=".3"'))
r3=lambda v:round(v,4)
DRAW=DR
for k in('keep','nest','meat','egg','rock'):DRAW=DRAW.replace(f"図比['{k}']",str(r3(PM[k][4]*100)))
DRAW=(DRAW.replace("図比['wall']",str(r3(PM['wall00'][4]*100))))+TEXT
ORD=['攻めろ','集まれ','守れ','ねらえ'];MODE={'kill':'敵をぜんぶ たおす','nest':'敵の巣を 5つ ぜんぶうばう','egg':'大王のたまごを 守る','castle':'敵の城をこわし、城の主を たおす','eggs':'たまごを 10こ集めて、仲間にする','survive':'90秒間、大群から 生きのこる','boss':'巨大な王を たおす','endless':'どこまで進めるか'}
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'kill','面文':'','札':1,'獣':1,'強選':1,'使':1,'金':0,'進み':0,'最高':0,'ねだん':0,'持軍':0,'ほうび':0,'かせぎ':0,'新':0,'視点':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '}
V.update({k:0 for k in '時 時番 終 勝 理由 倒数 自倒 稼ぎ 波 波数 命令 援 揺 破れ 自動 卵数 敵控 王i 仲数 敵数 残り 段 進化 怒り 王時 無敵 赤み 技待 目 俯 息 倒れ 起き 肉数 狙い 回り 文t 文T 文1 文2'.split()});V['命令']=1;V['地平']=0
f=lambda k,z=0:[r3(t[k]) if isinstance(t[k],float) else t[k] for t in TY]+[z,z]
def split(t):
  p=t.split('。');a=p[0]+'。';b='。'.join(p[1:])
  return (a,b) if len(a)<=22 else (t[:21],t[21:])
own=[0]*60;own[0]=1;arm=[0]*60;arm[0],arm[1],arm[4]=14,2,3
tp=[split(t['t']) for t in TY];TREE=['tree%d'%(r[5]+1) for r in REG];TREE[4]='tree1s';ROCK=['rock']*10;ROCK[4]='rockw';ROCK[5]=ROCK[9]='rockd';ROCK[6]='rockp'
L={'持':own,'軍':arm,'組札':[1],'強':[0]*6,'強最':[M['UPM'][u[0]] for u in UPS],'強名':[u[1] for u in UPS],'強文':[u[2] for u in UPS],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 '面名':[s['n'] for s in STG],'面型':[s['m'] for s in STG],'型順':list(MODE),'型文':list(MODE.values()),'域名':[r[0] for r in REG],'王種':[IX[b[0]] for b in M['BOSS']],'王名':[b[1] for b in M['BOSS']],'令名':ORD,
 '種名':f('n','かべ')[:60]+['城のかべ','たまご'],'種命':f('hp',1),'種攻':f('d',1),'種間':f('cd',1),'種速':f('sp',1),'種価':f('pr'),'種買':[round(t['pr']*2.2/10)*10 for t in TY],'種大':f('sc',1),'種半':[r3(t['S']) for t in TY]+[1,1],'種最':f('mx'),'種技':f('s',''),'種技名':f('sn',''),'種飛':f('fly'),'種守':[t['arm'] or 1 for t in TY]+[1,1],'種癒':f('heal'),'種腰':f('hip',1),'種長':f('L',1),'種首':f('nk',1),'種属':f('e'),'種元':[i%12+1 for i in range(60)]+[1,1],'種元価':f('qpr'),
 '文前':[p[0] for p in tp],'文後':[p[1] for p in tp],'属色':['#ff6b1a','#80d9ff','#fff259','#ffc033'],'要る':[8,16,28,44],'援種':[1,1,5,3,2],'卵種':[1,5,3,4,6,8,10],'城主':[10,8,9,5],'巣所x':[0,-110,110,-70,70],'巣所z':[20,60,60,150,150],
 '木数':[72,100,34,72,64,40,58,98,56,46],'木絵':TREE,'岩絵':ROCK,'木比':[r3(PM[k][4]*100) for k in TREE],'種比':[r3(PM[f'd{i+1}_02'][4]*100) for i in range(60)],
 '図w':[PM[f'd{i+1}_02'][0] for i in range(60)],'図h':[PM[f'd{i+1}_02'][1] for i in range(60)],'図x':[r3(PM[f'd{i+1}_02'][2]-PM[f'd{i+1}_02'][0]/2) for i in range(60)],'図y':[r3(PM[f'd{i+1}_02'][3]-PM[f'd{i+1}_02'][1]/2) for i in range(60)],
 '模x':[rn.randint(0,99) for _ in range(48)],'模z':[rn.randint(0,99) for _ in range(48)],'頭':[0]*150,'次':[0]*340,'深':[0]*340,'横':[0]*340,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','brk','roar','warp'],'音時':[0]*13}
L['模x']=[i*1.5%72 for i in L['模x']];L['模z']=[i*1.5%72 for i in L['模z']]
for q in '種 組 x y z f 命 最 攻 速 大 半 間 撃 考 癖 浮 歩 王 家x 家z 的 行 行x 行z 噛 光 v 眩 遅 燃 燃力 kx kz 死'.split():L['体'+q]=[0]*127
for q in '種 x y z vy t'.split():L['物'+q]=[0]*40
for q in 'x z 大 倒 岩'.split():L['木'+q]=[0]*150
for p,qs in(('弾','x y z vx vy vz 属 力 r 組 主 的 t'),('粒','x y z vx vy vz 大 t T 色 g'),('輪','x z r 最 色 力'),('赤','x z r t T 力 属'),('雷','x y z X Y Z t'),('巣','x z 主 p t')):
  for q in qs.split():L[p+q]=[]
L['控え']=[];L['群']=[]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',96,[64,0,67,0,69,0,67,64,62,0,64,0,57,0,0,0],[45,43,41,43],'triangle'),song('war',146,[57,0,60,57,64,0,62,60,57,0,55,57,60,0,57,0],[45,45,41,43],'square'),song('bossm',168,[52,0,52,55,58,0,57,55,52,0,50,52,55,53,52,0],[40,41,40,38],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='基地',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='戦い',cos=dot('#d83a20'),src=LOGIC,vars=loc(LOGIC,前鍵='')),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW,カ大=1,影形=2))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#28351a'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='恐竜大王国 スクラッチ版\n\nきみは恐竜。むれを ひきいて 戦い、肉を食べて 進化しよう。恐竜60種・50ステージ・終わらない戦い。\n\nW A S D 歩く　矢印 まわりを見る　J かみつく　E 必殺わざ　スペース ジャンプ　Q 走る\nF 変身　R 大王変身　T 援軍　1〜4 仲間への命令　V 目線　Z オート　P 一時停止\n基地: 矢印とスペース　1〜4 画面　C あいことば　H あそびかた')
if __name__=='__main__':build(H+'/../dino-kingdom.sb3',GAME)
