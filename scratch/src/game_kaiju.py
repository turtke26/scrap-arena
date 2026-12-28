"""どっかん大怪獣 スクラッチ版。機械帝国に とられた街を、大怪獣が こわして とりもどす 3D アクション。
写真(kaiju-art.zip)は、ブラウザ版の 3D モデルを 5方向から うつしたもの。怪獣50種・40話・強さ・ねだんも 同じデータ。"""
from common import *
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/kaiju-art.zip');RG=M['RG'];FM=M['FM'];EL=M['EL'];UN=M['UN'];UPS=M['UPS']
from kaiju_code import FLOW,LOGIC,DRAW as DR,ALL
GOLD='#ffd060';PAN='#1c1030';TXT='#f4eeff';RED='#ff6a4a'
rn=random.Random(5);r3=lambda v:round(v,4)
GRD=[hx(r[1]) for r in RG];FOG=[hx(r[2]) for r in RG];SKY=[hx(r[3]) for r in RG];NT=[r[4] for r in RG]
def sky(i):
  lo,hi=FOG[i],SKY[i];b=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".3" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient></defs>'+rect(0,0,480,420,'url(#g)')
  if NT[i]>.7:b+=''.join(circ(rn.randint(4,476),rn.randint(10,340),rn.choice([.7,1,1.4]),'#fff','fill-opacity=".85"') for _ in range(80))+(circ(370,215,34,'#5a9ad8')+path('M345,205 q20,-20 38,-4 q-4,18 -22,14 q-6,14 -16,-10','#6ab86a')+elli(385,232,10,6,'#6ab86a') if i==6 else circ(370,215,22,'#ffe8c8' if i==4 else '#ff9ab0'))
  else:
    b+=circ(372,225,22,'#ffc080' if i in(1,5) else '#fffbe0','fill-opacity=".95"')
    for _ in range(9):
      x,y,s=rn.randint(20,460),rn.randint(170,345),rn.uniform(.6,1.5);c=mix('#ffffff',lo,.25) if i!=5 else '#6a3038'
      b+=elli(x,y,34*s,8*s,c,'fill-opacity=".6"')+elli(x+14*s,y-6*s,18*s,9*s,c,'fill-opacity=".6"')
  return pic(480,420,b,240,290)
MC=[0x7fa088,0x8a5a50,0xf0f6fa,0xc89a60,0x20243c,0x3a2424,0x83858f,0x3a2030]
def mount(i):
  far=mix(hx(MC[i]),FOG[i],.45);nr=mix(hx(MC[i]),FOG[i],.2)
  def ridge(c,h,n):
    ys=[rn.uniform(.3,1)*h for _ in range(n)];ys.append(ys[0]);w=490/n
    return poly('0,90 '+' '.join(f'{k*w:.0f},{90-ys[k]:.0f} {(k+.5)*w:.0f},{90-rn.uniform(.2,.5)*h:.0f}' for k in range(n))+f' 490,{90-ys[0]:.0f} 490,90',c)
  b=ridge(far,58,9)
  if i==5:b+=poly('150,90 225,14 265,14 340,90',mix(far,'#000000',.3))+path('M225,14 L245,26 L265,14 L256,34 L248,60 L240,30 Z','#ff7a2a')
  return pic(490,90,b+ridge(nr,30,14),245,88)
def ground(i):
  a=GRD[i];f=FOG[i];b=mix(a,'#000000',.12)
  return pic(480,480,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(b,f,.75)}"/><stop offset=".06" stop-color="{mix(b,f,.4)}"/><stop offset=".2" stop-color="{b}"/><stop offset="1" stop-color="{mix(b,"#000000",.12)}"/></linearGradient></defs>'+rect(0,0,480,480,'url(#g)'),240,200)
TI=['ステージ','怪獣','強化','図かん']
row=lambda c,s:pic(216,32,rect(1,1,214,30,c,8,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('あそびかた',21),('機械帝国に とられた街を、大怪獣が とりもどす。',12.5),('街には ロボットしか いないので、思いきり こわして いい。',12.5),('W A S D 歩く　← → ↑ ↓ まわりを見る',13.5),('J か クリック ひっかく　　K 光線',13.5),('スペース ジャンプ（飛べる怪獣は おしっぱなしで 飛ぶ）',13),('E 必殺わざ（10種類）　R 超怪獣に 変身（ゲージ100で）',13),('T ほえて ちび怪獣を よぶ　F 次の怪獣に 交代',13.5),('V 怪獣の目から見る　Z オート　P 一時停止',13.5),('こわすほど 体が 大きくなる。20m から 76m まで！',12.5),('ビルは 下の階を こわすと、上が たおれて となりも こわれる。',12.5),('スペースで もどる',13)]
maru=lambda a:pic(44,44,circ(22,22,19,'#1c1030','fill-opacity=".8"')+circ(22,22,19,'none',f'stroke="{"#a0ffb0" if a else "#5a4f7a"}" stroke-width="{3 if a else 2}"'))
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('どっかん',30,'#ffffff'),('大怪獣',52,GOLD),('スクラッチ版',12,'#fff'),('怪獣 50種。ビルを なぎたおして、街を とりもどせ！',14),('こわすほど 大きくなって、さいごは 超怪獣に へんしん！',14)],460),'obi':pic(440,46,rect(0,0,440,46,PAN,12,'fill-opacity=".62"')),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#3a2050')+rect(10,8,460,344,PAN,16,st(RED,3))+''.join(txt(t,240,40+i*27,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,16,f'fill-opacity=".92" stroke="{RED}" stroke-width="3"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて もどる',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".88"')+rect(0,28,480,332,PAN,0,'fill-opacity=".6"')),
 'stage':pic(230,150,elli(115,126,94,10,'#000','fill-opacity=".35"')),'row0':row('#33244f','#5a4488'),'row1':row('#a03a2a',GOLD),'cur':pic(42,42,rect(2,2,38,38,'none',12,'stroke="#fff" stroke-width="5"')),
 'bl':bt('← 前',100,22,'#f6f0ff',12),'br':bt('次 →',100,22,'#f6f0ff',12),'end0':bt('∞ 終わらない大あばれ（F）',200,20,'#8a80a4',11),'end1':bt('∞ 終わらない大あばれ（F）',200,20,GOLD,11),
 'bgo':bt('あばれる！（スペース）',200,32,GOLD,15),'bbuy':bt('仲間にする（スペース）',190,28,GOLD,13),'bup':bt('強くする（スペース）',190,28,GOLD,13),'bbuy0':bt('コインが たりない',190,28,'#8a80a4',13),
 'bsen':bt('リーダーにする（T）',150,22,'#8fd0ff',12),'bin':bt('チームに 入れる（スペース）',200,28,GOLD,12),'bout':bt('チームから 外す（スペース）',200,28,'#f6f0ff',12),
 'bnext':bt('次の話へ（スペース）',150,30,GOLD,12.5),'bagain':bt('もう一度（スペース）',150,30,GOLD,12.5),'bbase':bt('基地に もどる（Q）',150,30,'#f6f0ff',12.5),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#4a2a00',.8))),
 'result':pic(420,290,rect(2,2,416,286,PAN,16,f'fill-opacity=".9" stroke="{RED}" stroke-width="3"')),
 'map':pic(82,82,rect(1,1,80,80,'#100a1e',4,'fill-opacity=".75" stroke="#8a7ab0" stroke-width="1.2"')),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2','#ff8a60',st('#2a1010',2.5)),17,15),'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".45" stop-color="#ff3c3c" stop-opacity="0"/><stop offset="1" stop-color="#ff3c3c" stop-opacity=".9"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'aim0':pic(18,18,circ(9,9,7,'none','stroke="#fff" stroke-opacity=".85" stroke-width="1.5"')+circ(9,9,1,'#fff')),'aim1':pic(30,30,circ(15,15,10,'none','stroke="#ff5a4a" stroke-width="1.8"')+''.join(line(15+math.cos(a)*7,15+math.sin(a)*7,15+math.cos(a)*14,15+math.sin(a)*14,'#ff5a4a',1.8) for a in(0,1.571,3.142,4.712))),'maru0':maru(0),'maru1':maru(1)})
for i,n in enumerate(TI):
  for q,c,t in((0,'#33244f','#cfc0f0'),(1,GOLD,'#3a1c00')):art[f't{q}{i+1}']=pic(82,24,rect(1,1,80,22,c,7,'stroke="#150c24" stroke-width="1.5"')+txt(f'{i+1} {n}',41,16,11.5,t,None))
for i,r in enumerate((7,13,24)):art[f'kE{i+1}']=pic(102,r*2+4,elli(51,r+2,50,r,'#101018','fill-opacity=".34"'))
for i in range(8):art[f'sky{i+1}']=sky(i);art[f'mt{i+1}']=mount(i);art[f'gr{i+1}']=ground(i)
cm=lambda k:r3(PM[k][4]*100)
DRAW=DR
for a,b in(('怪比',cm('k1_000')),('卵比',cm('egg')),('瓦比',cm('rb1'))):DRAW=DRAW.replace(a,str(b))
DRAW+=TEXT
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'break','札':1,'金':0,'進み':0,'最高':0,'ねだん':0,'かせぎ':0,'新':0,'星':0,'視点':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','無限':0,'地平':0,'拡':325,'s1':0,'c1':1,'sp':0,'cp':1,'機最':60,'子最':50,'自':1,'カ大':1,'軍余':1,'軍強':1}
V.update({k:0 for k in '終 勝 時 時番 難 倒数 点数 稼ぎ 倒れ数 成長 段階 段進 超力 吠待 波 揺 自動 続自動 敵数 機数 子数 子生 王数 王の番 赤み 目 俯 目x cx cz 高c 見下 狙い 必要 品数 塔数 塔済 街全 こわれ 卵命 卵最 卵光 文t 文T 文1 文2'.split()})
MD=M['MD'];col=lambda c:'#%02x%02x%02x'%tuple(int(min(1,v)*255) for v in c)
kp=[0 if i==0 else round((FM[i//5]['p']+500)*[.7,1,1.25,1.5,2.6][i%5]/50)*50 for i in range(50)]
ET=['ほのお: 当てた機械を もやす','こおり: 当てた機械を おそくする','いかずち: 近くの機械にも とぶ','どく: じわじわ 長く きく','黄金: とにかく 強い']
KD={'shell':'shell'}
L={'持ち':[1]+[0]*49,'組':[1],'選記':[1]*4,'星面':[0]*40,'強':[0]*7,'強最':[u[3] for u in UPS],'強名':[u[1] for u in UPS],'強文':[u[2] for u in UPS],'段':[1,5,1,1],'横段':[6,1,6,6],'頁数':[6,25,6,6],
 '型順':MD,'話名':M['SN'],'話文':[M['MN'][m] for m in MD],'国名':[r[0] for r in RG],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'子値':kp,
 '形名':[f['n'] for f in FM],'形命':[f['hp'] for f in FM],'形攻':[f['a'] for f in FM],'形速':[f['sp'] for f in FM],'形飛':[int(f.get('fly',0)) for f in FM],'形文':[f['t'] for f in FM],'技名':[f['s'] for f in FM],'形技t':[.95,1.7,0,1.15,0,2.6,1.5,0,0,1.6],
 '属名':[e['n'] for e in EL],'属色':[col(e['g']) for e in EL],'属相':[0,106,136,48,16],'属倍':[1,1.04,1.08,1.12,1.35],'属文':ET,'王形':[b+1 for b in M['BF']],'機頭':['k','m'],
 '背':[1,1.3,1.7,2.2,2.9,3.8],'背成':[0,70,240,620,1350,2500],
 '型名':[u['n'] for u in UN],'型命':[u['hp'] for u in UN],'型力':[u['d'] for u in UN],'型間':[u['cd'] for u in UN],'型速':[u['sp'] for u in UN],'型遠':[u['r'] for u in UN],'型価':[u['v'] for u in UN],'型初':[u['u'] for u in UN],'型飛':[u.get('fly',0) for u in UN],'型手':[u['k'] for u in UN],'型半':[u['rad'] for u in UN],
 '機比':[cm(f'u{i+1}_0') for i in range(15)],'大見':[11,12,16,9,10,7,9,10,9,7,9,5.5,5,4.2],'階比':[0]+[cm(f's11{w}_00') for w in(2,3,4,5)],'木比':[cm(f't{i+1}') for i in range(5)],
 '街色':[hx(c) for r in RG for c in r[5][:3]],'木型':[x+1 for x in(0,1,0,2,0,3,4,3)],'瓦':[1,1,1,1,2,2,1,2],'道色':['#3a3c42','#40383a','#5a626c','#6a5c4a','#171a28','#241c1e','#4c4e58','#1c1620'],
 '区大':[0]*64,'階命':[0]*4096,'階絵':[0]*4096,'倒番':[],'木x':[],'木z':[],'木大':[],'建箱':[0]*256,'頭':[0]*150,'次':[0]*660,'深':[1]*660,'横':[0]*660,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','brk','roar','warp','zap','ui'],'音時':[0]*15}
for q in 'w x z 階 命 最 残 元 塔 絵 色 倒 折 v 落 主 fx fz'.split():L['建'+q]=[0]*256
L['建倒v']=L.pop('建v')
for q in '種 形 属 機 組 x y z f 最 命 攻 速 大 段 力 技 値 名 撃 番 間 術待 光線 光間 技t 技n 超 光 倒 遅 歩 動 壊 vy 地 回 的 考 跳 俯'.split():L['怪'+q]=[0]*6
for q in '種 x y z f 最命 命 間 考 的 光 痺 遅 燃 癖 vx vz 歩 nx nz'.split():L['機'+q]=[0]*60
for q in '種 x z f 命 力 歩 間 考 的 光 動 gx gz'.split():L['子'+q]=[0]*50
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',92,[69,0,0,72,0,0,71,0,67,0,0,0,64,0,0,0],[45,41,48,43],'triangle'),song('war',138,[62,0,65,0,69,0,0,67,65,0,64,0,65,0,57,0],[38,38,34,36],'square'),song('bossm',156,[72,0,71,72,0,67,0,0,75,0,74,0,72,0,68,67],[36,37,36,34],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='怪獣基地',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='戦い',cos=dot(RED),src=LOGIC,vars=loc(LOGIC,前鍵='')),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW,鏡=1))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#3a2050'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='どっかん大怪獣 スクラッチ版\n\n機械帝国に とられた街を、大怪獣が とりもどす！ 怪獣50種、40話、必殺わざ10種、超怪獣への変身、ちび怪獣の群れ、終わらない大あばれ。\n\nW A S D 歩く　矢印 まわりを見る　J ひっかく　K 光線　スペース ジャンプ・飛ぶ\nE 必殺わざ　R 超怪獣　T ほえる　F 交代　V 怪獣の目　Z オート　P 一時停止\n基地: 矢印とスペース　1〜4 画面　T リーダー　C あいことば　H あそびかた')
if __name__=='__main__':build(H+'/../kaiju-rampage.sb3',GAME)
