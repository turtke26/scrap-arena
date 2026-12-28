"""ガッタイ！ロボ工房 スクラッチ版。100種類の部品で ロボを組み立てて、変形・合体して 戦う 3D アクション。
写真(robo-art.zip)は、ブラウザ版の 3D モデルを 部品ごとに 5方向から うつしたもの。6まいを 重ねて 1体のロボにする。強さ・ねだん・話も 同じデータ。"""
from common import *
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/robo-art.zip');SR=M['SR'];AR=M['AR'];LG=M['LG'];BK=M['BK'];HD=M['HD'];UPS=M['UPS'];FRY=[M['FRY'][k] for k in('nez','dro','tan')]
from robo_code import FLOW,LOGIC,DRAW as DR,ALL,MKR
GOLD='#ffb52e';PAN='#161f30';TXT='#f5f7fb';AQ='#6fd6ff'
rn=random.Random(5);r3=lambda v:round(v,4)
GRD=[hx(a['g'][0]) for a in AR];GR2=[hx(a['g'][1]) for a in AR];FOG=[hx(a['s'][0]) for a in AR];SKY=[hx(a['s'][1]) for a in AR];NT=[a['n2'] for a in AR]
def sky(i):
  lo,hi=FOG[i],SKY[i];b=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".3" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient></defs>'+rect(0,0,480,420,'url(#g)')
  if NT[i]>.7:b+=''.join(circ(rn.randint(4,476),rn.randint(10,340),rn.choice([.7,1,1.4]),'#fff','fill-opacity=".85"') for _ in range(80))+(circ(370,215,34,'#5a9ad8')+path('M345,205 q20,-20 38,-4 q-4,18 -22,14 q-6,14 -16,-10','#6ab86a')+elli(385,232,10,6,'#6ab86a') if i==6 else circ(370,215,24,'#ff7a9a'))
  else:
    b+=circ(372,225,22,'#ffc080' if i in(3,5) else '#fffbe0','fill-opacity=".95"')
    for _ in range(9):
      x,y,s=rn.randint(20,460),rn.randint(170,345),rn.uniform(.6,1.5);c=mix('#ffffff',lo,.25) if i not in(3,5) else mix('#6a5a5a',lo,.3)
      b+=elli(x,y,34*s,8*s,c,'fill-opacity=".6"')+elli(x+14*s,y-6*s,18*s,9*s,c,'fill-opacity=".6"')
  return pic(480,420,b,240,290)
MC=['#7fa088','#4f7a4a','#c89a60','#7a7068','#e4f0fa','#3a2424','#83858f','#2a2040']
def mount(i):
  far=mix(MC[i],FOG[i],.45);nr=mix(MC[i],FOG[i],.2)
  def ridge(c,h,n):
    ys=[rn.uniform(.3,1)*h for _ in range(n)];ys.append(ys[0]);w=490/n
    return poly('0,90 '+' '.join(f'{k*w:.0f},{90-ys[k]:.0f} {(k+.5)*w:.0f},{90-rn.uniform(.2,.5)*h:.0f}' for k in range(n))+f' 490,{90-ys[0]:.0f} 490,90',c)
  b=ridge(far,52,9)
  if i==5:b+=poly('150,90 225,14 265,14 340,90',mix(far,'#000000',.3))+path('M225,14 L245,26 L265,14 L256,34 L248,60 L240,30 Z','#ff7a2a')
  if i==7:b+=poly('190,90 200,40 214,44 222,14 232,40 246,2 260,40 270,14 278,44 292,40 302,90','#120a20')+circ(246,46,4,'#ff4a6a')+circ(222,54,2.5,'#ff4a6a')+circ(270,54,2.5,'#ff4a6a')
  if i==3:b+=''.join(rect(x,90-h,14,h,'#5a5450')+elli(x+10,82-h,16,8,'#8a8078','fill-opacity=".6"') for x,h in((60,50),(90,38),(330,56),(420,42)))
  return pic(490,90,b+ridge(nr,26,14),245,88)
def ground(i):
  a=GRD[i];f=FOG[i];b=mix(a,'#000000',.06)
  return pic(480,480,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(b,f,.75)}"/><stop offset=".06" stop-color="{mix(b,f,.4)}"/><stop offset=".2" stop-color="{b}"/><stop offset="1" stop-color="{mix(b,"#000000",.12)}"/></linearGradient></defs>'+rect(0,0,480,480,'url(#g)'),240,200)
def spot(i,r):
  c='#ff7a20' if i==5 else mix(GR2[i],'#000000',.35 if i in(3,6) else .0 if i else .12);h=max(3,r)
  return pic(102,h*2+4,elli(51,h+2,50,h,c)+(elli(51,h+2,30,h*.6,'#ffd050') if i==5 else elli(51,h+2,40,h*.76,mix(GRD[i],'#000000',.12)) if i==6 else elli(38,h+1,26,h*.55,mix(c,GRD[i],.4))))
TI=['作戦','組み立て','仲間','強化']
row=lambda c,s:pic(216,32,rect(1,1,214,30,c,8,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('あそびかた',21),('100種類の部品で 自分のロボを 組み立てて、機械帝国と 戦う。',12.5),('ダメージで うでや足が 本当に取れる。落ちている部品を ひろって つけよう。',12),('W A S D 歩く　C ダッシュ　← → ↑ ↓ まわりを見る',13.5),('J か クリック 右うで　　K 左うで（合体中は ビーム）',13.5),('スペース ジャンプ（長おしで 飛ぶ）',13.5),('Q 変形（足の種類で 車・戦車・ジェット機・けもの）',13),('E せなかの わざ　　F 落ちている部品を つける',13.5),('R 仲間と 合体（ゲージが 100になったら）',13.5),('V 運転席から見る　Z オート　P 一時停止',13.5),('頭・体・うで・足・せなかに ぜんぶ ちがう力が ある。',12.5),('スペースで もどる',13)]
maru=lambda a:pic(44,44,circ(22,22,19,'#10161f','fill-opacity=".8"')+circ(22,22,19,'none',f'stroke="{AQ if a else "#4a5870"}" stroke-width="{3 if a else 2}"'))
OFF='#8a94a8'
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('ガッタイ！',28,'#ffffff'),('ロボ工房',52,GOLD),('スクラッチ版',12,'#fff'),('100種類の部品で、自分だけのロボを 組み立てよう。',14),('車や ジェット機に 変形し、仲間と 合体して 巨大ロボに！',14)],460),'obi':pic(440,46,rect(0,0,440,46,PAN,12,'fill-opacity=".62"')),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#26344e')+rect(10,8,460,344,PAN,16,st(GOLD,3))+''.join(txt(t,240,40+i*27,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,16,f'fill-opacity=".92" stroke="{GOLD}" stroke-width="3"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて もどる',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".88"')+rect(0,28,480,332,PAN,0,'fill-opacity=".6"')),
 'stage':pic(230,150,elli(115,126,94,10,'#000','fill-opacity=".35"')),'row0':row('#283650','#55647c'),'row1':row('#8a5a10',GOLD),
 'sl0':pic(31,20,rect(1,1,29,18,'#283650',5,'stroke="#55647c" stroke-width="1.2"')),'sl1':pic(31,20,rect(1,1,29,18,'#8a5a10',5,f'stroke="{GOLD}" stroke-width="1.6"')),
 'bl':bt('← 前',100,22,'#eef4ff',12),'br':bt('次 →',100,22,'#eef4ff',12),'end0':bt('∞ 終わらない戦い（F）',200,20,OFF,11),'end1':bt('∞ 終わらない戦い（F）',200,20,GOLD,11),
 'bgo':bt('出動！（スペース）',200,32,GOLD,15),'bbuy':bt('買う（スペース）',190,28,GOLD,13),'bup':bt('強くする（スペース）',190,28,GOLD,13),'bbuy0':bt('コインが たりない',190,28,OFF,13),
 'bon':bt('つける（スペース）',190,28,AQ,13),'bcol':bt('この色にする（スペース）',190,28,AQ,13),'bin':bt('チームに 入れる（スペース）',200,28,AQ,12),'bout':bt('チームから 外す（スペース）',200,28,'#eef4ff',12),
 'bnext':bt('次の話へ（スペース）',150,30,GOLD,12.5),'bagain':bt('もう一度（スペース）',150,30,GOLD,12.5),'bbase':bt('工場に もどる（Q）',150,30,'#eef4ff',12.5),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#4a2a00',.8))),
 'result':pic(420,290,rect(2,2,416,286,PAN,16,f'fill-opacity=".9" stroke="{GOLD}" stroke-width="3"')),
 'map':pic(82,82,rect(1,1,80,80,'#0a101a',4,'fill-opacity=".75" stroke="#6a7a94" stroke-width="1.2"')),
 'bar':pic(204,204,circ(102,102,100,'#60c0ff','fill-opacity=".55"')+circ(102,102,98,'none','stroke="#d0f0ff" stroke-width="4"')),
 'seat':pic(480,360,''.join(poly(p,'#121822','fill-opacity=".95"')+line(*l,AQ,2) for p,l in(('0,0 48,0 22,216 82,360 0,360',(48,0,22,216)),('480,0 432,0 458,216 398,360 480,360',(432,0,458,216))))+line(22,216,82,360,AQ,2)+line(458,216,398,360,AQ,2)),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2','#ff9a50',st('#2a1010',2.5)),17,15),'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".45" stop-color="#ff3c3c" stop-opacity="0"/><stop offset="1" stop-color="#ff3c3c" stop-opacity=".9"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'aim0':pic(26,26,circ(13,13,7,'none','stroke="#fff" stroke-opacity=".9" stroke-width="1.5"')+circ(13,13,1,'#fff')),'aim1':pic(30,30,circ(15,15,10,'none','stroke="#ff8a5a" stroke-width="1.8"')+''.join(line(15+math.cos(a)*7,15+math.sin(a)*7,15+math.cos(a)*14,15+math.sin(a)*14,'#ff8a5a',1.8) for a in(0,1.571,3.142,4.712))),'maru0':maru(0),'maru1':maru(1)})
for i,n in enumerate(TI):
  for q,c,t in((0,'#283650','#aebbcc'),(1,GOLD,'#231500')):art[f't{q}{i+1}']=pic(82,24,rect(1,1,80,22,c,7,'stroke="#0c121c" stroke-width="1.5"')+txt(f'{i+1} {n}',41,16,11.5,t,None))
for i,r in enumerate((7,13,24)):
  art[f'kE{i+1}']=pic(102,r*2+4,elli(51,r+2,50,r,'#101018','fill-opacity=".34"'))
  for a in range(8):art[f'p{a+1}{i+1}']=spot(a,r)
for i in range(8):art[f'sky{i+1}']=sky(i);art[f'mt{i+1}']=mount(i);art[f'gr{i+1}']=ground(i)
cm=lambda k:r3(PM[k][4]*100)
DRAW=DR
for a,b in(('部比',cm('b1_00')),('瓦比',cm('rb1')),('岩比',cm('rk1')),('工比',cm('fac_0')),('塔比',cm('tow_0'))):DRAW=DRAW.replace(a,str(b))
DRAW+=TEXT
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'all','札':1,'欄':1,'塗':0,'定員':3,'金':300,'進み':0,'最高':0,'ねだん':0,'かせぎ':0,'新':0,'星':0,'品数':40,'視点':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','無限':0,'地平':0,'拡':312,'s1':0,'c1':1,'sp':0,'cp':1}
V.update({k:0 for k in '終 勝 時 時番 難 倒ロ 倒機 点数 稼ぎ 倒れ数 波 揺 自動 続自動 機数 棟数 塔数 塔残 赤み 目 俯 目x cx cz 高c 見下 狙い 必要 合ゲ 合中 合残 合広 拾番 拾j 工命 工最 工光 文t 文T 文1 文2'.split()})
SL=M['SL'];B=[a['bt'] for a in AR]
pm=[r3(1+i*.15) for i in range(20)]
W=[s['w'] for s in SR];wg=lambda k,d=0:[w.get(k,d) for w in W]
price=lambda i:0 if i%20==0 else round((150+i%20*95+(i%20)**2*21)*[.8,1.4,1,1,.9][i//20]/10)*10
DIM=[(10,10,12),(11,10,20),(10,9,30),(12,9,9),(9,14,13),(10,10,17),(9,9,8),(11,10,13),(8,8,19),(9,8,7),(12,11,12),(9,8,17)]
AB={0:0,1:3,2:4,3:1}  # 建物の写真の比 をとる 国
CB=lambda a,c:AR[a]['bc'][(c+(a==5))%len(AR[a]['bc'])]
own=[0]*100
for i in(0,20,40,60,80,45):own[i]=1
L={'持ち':own,'装備':[1,1,1,6,1,1],'仲持':[1,1,0,1]+[0]*16,'組':[1,2,4],'選記':[1]*4,'星面':[0]*40,'得':[],'強':[0]*8,'強最':[u[3] for u in UPS],'強名':[u[1] for u in UPS],'強文':[u[2] for u in UPS],'強値':[round((180+v*150+v*v*34)/10)*10 for v in range(21)],
 '部品値':[price(i) for i in range(100)],'仲間値':[round((500+s*260+s*s*48)/50)*50 if s else 0 for s in range(20)],
 '型順':M['MD'],'話名':M['SN'],'話文':[M['MN'][m] for m in M['MD']],'国名':[a['n'] for a in AR],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'欄種':[1,2,3,3,4,5,6],'欄名':['頭','体','右うで','左うで','足','せなか','色'],
 '部名':SL,'種名':M['KNM'],'系名':[s['n'] for s in SR],'主色':[hx(s['c'][0]) for s in SR],'副色':[hx(s['c'][1]) for s in SR],'級':pm,'部体':[110,330,125,125,180,100],'脚型':[s['l']+1 for s in SR],'背型':[s['k']+1 for s in SR],'頭型':[s['h']+1 for s in SR],
 '頭文':[h['t'] for h in HD],'脚文':[l['t'] for l in LG],'背文':[b['t'] for b in BK],'変名':[l['f'] for l in LG],'背名':[b['n'] for b in BK],'背間':[b['cd'] for b in BK],'脚速':[l['sp'] for l in LG],'脚跳':[l['j'] for l in LG],'腰高':[2.72,1.55,2.95,2.35],'腰車':[1.25,1.35,1.5,2.15],
 '武名':[w['n'] for w in W],'武種':wg('t'),'武力':wg('d'),'武間':wg('cd'),'武届':wg('rg'),'武速':wg('v',1),'武爆':wg('ex'),'武数':wg('ct',1),'武散':wg('sp'),'武追':wg('hm'),'武貫':wg('pc'),'武落':wg('g'),'武太':wg('z',.4),'武弧':wg('arc'),'武凍':wg('sl'),'武燃':wg('burn'),'武押':wg('push'),
 'とどき':[w['rg']+1 if w['t']=='m' else r3(w['rg']*.8) for w in W],
 '型名':[u['n'] for u in FRY],'型命':[u['hp'] for u in FRY],'型力':[u['d'] for u in FRY],'型間':[u['cd'] for u in FRY],'型遠':[u['rg'] for u in FRY],'型速':[u['sp'] for u in FRY],'型半':[u['r'] for u in FRY],'型高':[u['h'] for u in FRY],'型価':[u['v'] for u in FRY],
 'ボス部':[v+1 for b in M['BO'] for v in b],'ボス名':[M['SN'][k*5+4].replace('巨大ロボ ','') for k in range(8)],
 '建型':[b+1 for b in B],'建数':[a['bn'] for a in AR],'木数':[min(70,round(a['tn']*.6)) for a in AR],'岩数':[min(24,round(a['rn']*.5)) for a in AR],'木型':[a['tr']+1 for a in AR],'道色':['#6c6a70']*7+['#241f38'],
 '街色':[hx(CB(a,c)) for a in range(8) for c in range(3)],'形w':[d[0] for d in DIM],'形d':[d[1] for d in DIM],'形h':[d[2] for d in DIM],'棟比':[cm(f's{AB[b]+1}{c+1}_00') for b in range(4) for c in range(3)],
 '木比':[cm(f't{i+1}') for i in range(5)],'機比':[cm(f'u{i+1}_0') for i in range(3)],
 '歩順':['frlbhk','rfbhkl','rfkbhl','rkfbhl','kfbhrl','hrlbkf','rhfbkl','rfbkhl','rkfbhl','kfbrlh'],'順表':list('hbrlfk'),'落k':[1,2,3,3,4,5],'合う':[3,4,5,6],
 '地':[0]*4624,'頭':[0]*150,'次':[0]*460,'深':[1]*460,'横':[0]*460,'棟箱':[0]*60,'除':[],'当列':[],'作系':[1]*6,'描系':[1]*6,'描命':[1]*6,'保系':[1]*6,'保命':[0]*6,'保最':[1]*6,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','warp','zap','ui','win','lose'],'音時':[0]*15}
# 計器の 人形: 6せなか 5足(左) 1頭 2体 3右 4左 5足(右) の 場所
L.update({'人形x':[21,-9,0,0,24,-24,9],'人形y':[34,-24,33,7,7,7,-24],'人形w':[9,11,14,24,9,9,11],'人形h':[0,7,0,5,10,10,7]})
for q in ('種 x y z 大 攻 癖 '+' '.join(MKR)).split():L['人'+q]=[0]*18
for q in '種 命 最 直'.split():L['部'+q]=[1 if q in'種最' else 0]*108
for q in '種 x y z f 最命 命 間 考 的 光 遅 燃 癖 vx vz 歩 動 高 轢'.split():L['機'+q]=[0]*50
for q in 'x z 命 最 間 光'.split():L['塔'+q]=[0]*5
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',92,[69,0,0,72,0,0,71,0,67,0,0,0,64,0,0,0],[45,41,48,43],'triangle'),song('war',138,[62,0,65,0,69,0,0,67,65,0,64,0,65,0,57,0],[38,38,34,36],'square'),song('bossm',156,[72,0,71,72,0,67,0,0,75,0,74,0,72,0,68,67],[36,37,36,34],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='ロボ工場',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='戦い',cos=dot('#ff6a4a'),src=LOGIC,vars=loc(LOGIC,前鍵='')),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW,鏡=1))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#26344e'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='ガッタイ！ロボ工房 スクラッチ版\n\n100種類の部品で 自分だけのロボを 組み立てて、機械帝国と戦う！ 40話、変形、仲間20種、仲間と 合体して 巨大ロボ。ダメージで うでや足が 本当に取れる。\n\nW A S D 歩く　C ダッシュ　矢印 まわりを見る　J 右うで　K 左うで　スペース ジャンプ・飛ぶ\nQ 変形　E せなかのわざ　R 合体　F 部品を つける　V 運転席　Z オート　P 一時停止\n工場: 矢印とスペース　1〜4 画面　C あいことば　H あそびかた')
if __name__=='__main__':build(H+'/../robo-gattai.sb3',GAME)
