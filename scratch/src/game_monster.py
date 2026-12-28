"""まぜまぜモンスター王国 スクラッチ版。黒くされたモンスターを助けて仲間を ふやし、体と頭を まぜて 900種を つくる 3D の冒険。
写真(monster-art.zip)は、ブラウザ版の 3D モデルの 体と 頭を べつべつに 5方向から うつしたもの。40話・強さ・ねだんも 同じデータ。"""
from common import *
import colorsys
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/monster-art.zip');AR=M['AR'];SP=M['SP'];AN=M['AN'];EL=M['EL'];UPS=M['UPS']
from monster_code import FLOW,LOGIC,DRAW as DR,ALL
GOLD='#ffd23f';PAN='#2e1c58';TXT='#fff8ff';PINK='#ff7ab0'
rn=random.Random(8);r3=lambda v:round(v,4)
SKY=[(hx(a['s'][0]),hx(a['s'][1])) for a in AR];GRD=[(hx(a['g'][0]),hx(a['g'][1])) for a in AR]
def sky(i):
  lo,hi=SKY[i];b=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hi}"/><stop offset=".4" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></linearGradient></defs>'+rect(0,0,480,420,'url(#g)')
  if AR[i]['nt']>.5:b+=''.join(circ(rn.randint(4,476),rn.randint(10,360),rn.choice([.7,1,1.5]),'#fff','fill-opacity=".85"') for _ in range(80))+circ(370,235,26,'#fff6d8')+circ(362,228,5,'#e8dcb0')+circ(378,246,7,'#e8dcb0')
  else:
    b+=circ(380,235,18,'#fffbe0','fill-opacity=".9"')
    for _ in range(8):
      x,y,s=rn.randint(20,460),rn.randint(180,350),rn.uniform(.6,1.4);c='#ffffff' if i!=5 else '#6a3038'
      b+=elli(x,y,34*s,8*s,c,'fill-opacity=".6"')+elli(x+14*s,y-6*s,18*s,9*s,c,'fill-opacity=".6"')
  return pic(480,420,b,240,290)
def mount(i):
  far=mix(GRD[i][0],SKY[i][0],.6);nr=mix(GRD[i][0],SKY[i][0],.3)
  def ridge(c,h,n):
    ys=[rn.uniform(.3,1)*h for _ in range(n)];ys.append(ys[0]);w=490/n;d=f'M0,90 L0,{90-ys[0]:.0f} '
    for k in range(n):d+=f'C{(k+.5)*w:.0f},{90-ys[k]:.0f} {(k+.5)*w:.0f},{90-ys[k+1]:.0f} {(k+1)*w:.0f},{90-ys[k+1]:.0f} '
    return path(d+'L490,90 Z',c)
  if i==1:b=rect(0,72,490,18,'#2a9cd0')+rect(0,72,490,3,'#8ae0f0')+elli(130,74,60,12,far)+elli(390,74,80,16,far)
  elif i in(5,7):b=poly('0,90 40,50 90,70 150,90 225,14 265,14 340,90 400,40 490,90',mix(far,'#000000',.25))+path('M225,14 L245,26 L265,14 L256,34 L248,60 L240,30 Z','#ff7a2a')+ridge(nr,24,12)
  elif i==4:b=ridge(far,56,8)+''.join(elli(40+k*82,60-(k%2)*8,26,20,c)+rect(36+k*82,60,8,30,'#fff4e4') for k,c in enumerate(['#ff5a9a','#6ad8f0','#ffd84a','#a07af0','#ff8a5a','#8ae07a']))+ridge(nr,20,12)
  else:b=ridge(far,70 if i==3 else 54,8)+(poly('150,90 245,8 340,90',mix(far,'#4a6a9a',.35))+poly('222,28 245,8 268,28 258,34 250,27 242,36 234,27','#ffffff') if i==3 else '')+ridge(nr,28,13)
  return pic(490,90,b,245,88)
def ground(i):
  a,b_=GRD[i];f=SKY[i][0];m=mix(b_,a,.5)
  return pic(480,480,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(m,f,.5)}"/><stop offset=".05" stop-color="{mix(m,f,.22)}"/><stop offset=".16" stop-color="{m}"/><stop offset="1" stop-color="{a}"/></linearGradient></defs>'+rect(0,0,480,480,'url(#g)'),240,200)
FL=['#ff8ab0','#ffffff','#ffe05a','#a88aff','#8ae0ff']
def tuft(i):
  a,b_=GRD[i]
  if i in(3,5,7):c=mix(a,'#000000',.2);return pic(20,8,elli(6,5,5,3,c)+elli(14,6,4,2,mix(c,'#ffffff',.2)),10,7)
  if i==4:return pic(20,14,rect(2,4,4,8,'#ff6a9a',2)+rect(9,2,4,8,'#6ad8f0',2)+rect(14,6,4,7,'#ffd84a',2),10,13)
  c,d=mix(b_,'#ffffff',.15),mix(a,'#000000',.12);return pic(24,18,''.join(poly(f'{12+x*2.2-1.6},17 {12+x*2.2+1.6},17 {12+x*4.4},{h}',d if x%2 else c) for x,h in((-2,7),(-1,4),(1,5),(2,8)))+rect(11.3,6,1.4,11,'#3a8a3a')+''.join(circ(12+3*math.cos(k*1.257),5+3*math.sin(k*1.257),2,FL[i%5]) for k in range(5))+circ(12,5,1.6,'#ffd84a'),12,17)
TI=['ステージ','まぜる','チーム','図かん','強化']
row=lambda c,s:pic(216,32,rect(1,1,214,30,c,9,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('あそびかた',21),('黒くされた モンスターは、たおすと 元の色に もどって 仲間になる。',12.5),('ふえた仲間で お城へ せめこもう！',12.5),('W A S D 走る　← → ↑ ↓ まわりを見る',13.5),('J か クリック こうげき　　K たいあたり',13.5),('スペース ジャンプ（飛ぶ子は 長おしで 空へ）',13.5),('Q とつげき・あつまれ　　E 大わざ（頭の力で 6種類）',13.5),('R みんなで 大がったい（力が たまったら）',13.5),('1〜5 のりかえ　V 目線　Z オート　P 一時停止',13.5),('まぜる: 体と 頭を えらんで 新しい子を つくる。ぜんぶで 900種。',12.5),('30組だけ ★でんせつ が かくれている。',12.5),('スペースで もどる',13)]
maru=lambda a:pic(44,44,circ(22,22,19,'#34225f','fill-opacity=".85"')+circ(22,22,19,'none',f'stroke="{"#ffffff" if a else "#7a68b0"}" stroke-width="{3 if a else 2}"'))
card2=lambda c,s,w=1.4:pic(38,38,rect(1.5,1.5,35,35,c,8,f'fill-opacity=".9" stroke="{s}" stroke-width="{w}"'))
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('まぜまぜ',30,'#ffffff'),('モンスター王国',46,GOLD),('スクラッチ版',12,'#fff'),('体と 頭を まぜて 900種。黒い軍団を 助けて 仲間に しよう。',14),('ふえた みんなで お城へ とつげき、さいごは 大がったい！',14)],460),'obi':pic(440,46,rect(0,0,440,46,PAN,12,'fill-opacity=".62"')),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#5a3a9a')+rect(10,8,460,344,PAN,16,st(PINK,3))+''.join(txt(t,240,40+i*27,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,16,f'fill-opacity=".92" stroke="{PINK}" stroke-width="3"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて もどる',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".85"')+rect(0,28,480,332,PAN,0,'fill-opacity=".55"')),
 'stage':pic(230,150,elli(115,126,94,10,'#000','fill-opacity=".3"')),'row0':row('#4a3480','#7a5ac0'),'row1':row('#c0407c',GOLD),
 'cd0':card2('#4a3480','#7a5ac0'),'cd1':card2('#7a5a20',GOLD,2.4),'cd2':card2('#c0407c','#ff9ac8',2.4),'cd3':card2('#2a6ab0','#8ad0ff',2.4),'cur':pic(42,42,rect(2,2,38,38,'none',9,'stroke="#fff" stroke-width="3"')),
 'ko0':pic(28,30,rect(1,1,26,28,'#4a3480',7,'fill-opacity=".85" stroke="#7a5ac0" stroke-width="1.5"')),'ko1':pic(28,30,rect(1,1,26,28,GOLD,7,'fill-opacity=".9" stroke="#fff" stroke-width="2"')),
 'bl':bt('← 前',100,22,'#f6f0ff',12),'br':bt('次 →',100,22,'#f6f0ff',12),'bomk':bt('おまかせ（T）',104,24,'#f6f0ff',12),'bmz':bt('まぜる！（F）',104,24,GOLD,12.5),'bmae':bt('← 前の体（T）',104,24,'#f6f0ff',11.5),'btug':bt('次の体 →（F）',104,24,'#f6f0ff',11.5),
 'end0':bt('∞ 終わらない ぼうえい戦（F）',210,20,'#a8a0c4',11),'end1':bt('∞ 終わらない ぼうえい戦（F）',210,20,GOLD,11),
 'bgo':bt('冒険へ！（スペース）',200,32,GOLD,16),'bbuy':bt('強くする（スペース）',190,28,GOLD,13),'bbuy0':bt('コインが たりない',190,28,'#a8a0c4',13),
 'bsd1':bt('そだてる（F）',100,24,'#8affd0',12),'bsd0':bt('そだてる（F）',100,24,'#a8a0c4',12),'bsen':bt('先頭にする（T）',108,24,'#8fd0ff',11.5),'bin':bt('チームに 入れる（スペース）',200,28,GOLD,12),'bout':bt('チームから 外す（スペース）',200,28,'#f6f0ff',12),
 'bnext':bt('次の話へ（スペース）',136,30,GOLD,12),'bagain':bt('もう一度（スペース）',136,30,GOLD,12),'bmix':bt('まぜに行く（F）',116,30,PINK,12.5),'bbase':bt('もどる（Q）',116,30,'#f6f0ff',12.5),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#4a2a00',.8))),
 'result':pic(420,290,rect(2,2,416,286,PAN,16,f'fill-opacity=".9" stroke="{PINK}" stroke-width="3"')),
 'heart':pic(24,22,path('M12,21 C-4,10 2,0 8,2 C11,3 12,6 12,6 C12,6 13,3 16,2 C22,0 28,10 12,21 Z','#ff7ab0',st('#ffffff',1.6))),
 'map':pic(80,80,circ(40,40,38,'#34225f','fill-opacity=".75" stroke="#d8c8ff" stroke-opacity=".7" stroke-width="1.5"')+poly('40,33 44,45 36,45',GOLD)),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2',GOLD,st('#2a1848',2.5)),17,15),'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".45" stop-color="#ff3c3c" stop-opacity="0"/><stop offset="1" stop-color="#ff3c3c" stop-opacity=".9"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'aim0':pic(16,16,circ(8,8,5,'none','stroke="#fff" stroke-opacity=".9" stroke-width="1.6"')+circ(8,8,1,'#fff')),'maru0':maru(0),'maru1':maru(1)})
for i,n in enumerate(TI):
  for q,c,t in((0,'#4a3480','#d8ccff'),(1,GOLD,'#3a1c00')):art[f't{q}{i+1}']=pic(66,24,rect(1,1,64,22,c,7,'stroke="#24143f" stroke-width="1.5"')+txt(f'{i+1} {n}',33,16,10.5,t,None))
for n,c in(('A','#5affc8'),('E','#ff4a5a'),('B','#ffc832')):
  for i,r in enumerate((7,13,24)):art[f'k{n}{i+1}']=pic(102,r*2+4,elli(51,r+2,50,r,'#101018','fill-opacity=".36"')+elli(51,r+2,48,r-1.5,'none',f'stroke="{c}" stroke-width="4" stroke-opacity=".85"'))
for i in range(8):
  art[f'sky{i+1}']=sky(i);art[f'mt{i+1}']=mount(i);art[f'gr{i+1}']=ground(i);art[f'tf{i+1}']=tuft(i)
  art[f'pt{i+1}']=pic(200,50,elli(100,25,96,22,mix(GRD[i][0],'#000000',.1),'fill-opacity=".3"')+elli(70,22,50,12,GRD[i][1],'fill-opacity=".4"'))
cm=lambda k:r3(PM[k][4]*100)
DRAW=DR.replace('頭比',str(cm('h1_0')))
for k,p in(('kid','kid_2'),('crown','crown'),('egg','egg'),('cage','cage'),('tent','tent'),('r','r1')):DRAW=DRAW.replace(f"図比['{k}']",str(cm(p)))
DRAW+=TEXT
# ---- 建物の形: (半はばx, 半はばz, 下, ふちの高さ, 頂上の高さ, 屋根か)  1家 2とう 3かどの とう 4へい 5門 6〜13お城
def keep(a):
  w=10+a*.7;t=17.2+a*.6;return [((w+5)/2,)*2+(0,2.2,2.2,0),(w*.52+1.8,)*2+(2.2,8.7,8.7,0),(w*.31,)*2+(8.7,t,t,0),(w*.42,)*2+(t,t,t+w*.72,1)]
BT=[[(3.2,3.2,0,3.4,3.4,0),(3.9,3.9,3.4,3.4,6.46,1)],[(2.5,2.5,0,7,7,0),(3.4,3.4,7,7,12.7,1)],[(2.7,2.7,0,9,9,0),(3.7,3.7,9,9,15.2,1)],[(4.55,.9,0,3.6,3.6,0)],[(7.2,1.9,0,7.5,7.5,0)]]+[keep(a) for a in range(8)]
flat=[t for b in BT for t in b];WD=[max(t[0] for t in b)+.9 for b in BT];WD[3]=4.6;WZ=[max(t[1] for t in b)+.9 for b in BT];KN=['ie','tw','ct','wa','ga']+['ka']*8
col=lambda c:'#%02x%02x%02x'%tuple(int(min(1,v)*255) for v in c)
def hsv(c):return colorsys.rgb_to_hsv((c>>16)/255,(c>>8&255)/255,(c&255)/255)
EXT={'cap':.7,'wool':.35}
own=[0]*900
for i in(0,7,10,12,15):own[i*31]=1
TB=[[0,0],[21,6],[2,15],[15,13],[28,28],[11,12],[8,8],[20,20],[5,5],[12,12],[16,27],[29,29],[24,24],[25,2],[23,18],[27,27]]
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'cap','札':1,'金':500,'進み':0,'最高':0,'ねだん':0,'かせぎ':0,'新':0,'星':0,'視点':0,'細い字':'0123456789:./-+ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','無限':0,'地平':0,'拡':300,'s1':0,'c1':1,'sp':0,'cp':1,'カ距':9.5,'体選':1,'頭選':8,'枠':1,'図体':1,'見種':1,'混種':8,'混t':0,'自名':''}
V.update({k:0 for k in '見つけ 伝数 品数 時 時番 終 勝 倒数 稼ぎ 波 揺 自動 続自動 敵数 味数 赤み 無敵 目 俯 目x cx cz 高c 見下 倒れ 狙い 突き 突待 術待 号令 号x 号z 合力 合体中 合t 合T 今子 仲間数 倒余 続数 最続 交代 必要 開数 門番 天番 城L 城z 文t 文T 文1 文2'.split()})
MD=M['MD'];HD=[s['h'] for s in SP]
L={'育':own,'持順':[],'組':[1,218,311],'組命':[1,1,1],'選記':[1]*5,'星面':[0]*40,'強':[0]*7,'強最':[u[3] for u in UPS],'強名':[u[1] for u in UPS],'強文':[u[2] for u in UPS],'段':[1,6,1,6,1],'頁数':[5,1,6,1,6],
 '型順':MD,'話名':M['SN'],'話文':[M['MN'][m] for m in MD],'国名':[a['n'] for a in AR],'国種':[x+1 for a in AR for x in a['sp']],'王種':[k+1 for k in M['BK']],'題種':[a*30+b+1 for a,b in TB],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 '前名':[s['p'] for s in SP],'後名':[s['q'] for s in SP],'属名':[e['n'] for e in EL],'属文':[e['t'] for e in EL],'技名':M['SK'],'属色':[col(e['c']) for e in EL],
 '種属':[s['e']+1 for s in SP],'種命':[s['hp'] for s in SP],'種攻':[s['a'] for s in SP],'種速':[s['sp'] for s in SP],'種遠':[s['at'] for s in SP],'種飛':[int(s['rig'] in 'fd') for s in SP],'種高':[r3(h) for h in M['HT']],
 '体比':[cm(f'b{i+1}_00') for i in range(30)],'頭高':[r3(a['hy']) for a in AN],'頭奥':[r3(a['hz']) for a in AN],'頭大':[a['hs'] for a in AN],'頭前':[0 if s['rig'] in 'bs' else .35 for s in SP],'頭r':[h['r'] for h in HD],
 'のり高':[r3(h['r']*(.86*h.get('s',[1,1])[1]+EXT.get(h.get('ear'),0))) for h in HD],'のり奥':[0 if s['rig'] in 'bs' else .3 for s in SP],'かむり':[r3(h['r']*(1.5 if h.get('ear')=='cap' else .92)) for h in HD],
 '色相':[r3(hsv(s['c'])[0]*200) for s in SP],'白':[int(hsv(s['c'])[1]<.22) for s in SP],
 '層w':[r3(t[0]) for t in flat],'層d':[r3(t[1]) for t in flat],'層下':[r3(t[2]) for t in flat],'層頂':[r3(t[4]) for t in flat],'層屋':[t[5] for t in flat],'層始':[1+sum(len(b) for b in BT[:i]) for i in range(13)],'層数':[len(b) for b in BT],'層高':[r3(max(t[4] for t in b)) for b in BT],'層ひろw':[r3(v) for v in WD],'層ひろd':[r3(v) for v in WZ],
 '建絵':KN,'建比':[cm(f'{k}{max(1,i-4)}_00') for i,k in enumerate(KN)],'地図ます':[],'建箱':[0]*120,'建間':[],
 '木数':[int(a['tn']*.55) for a in AR],'木比':[cm(f't{i+1}') for i in range(8)],
 '模x':[rn.randint(0,99)*1.5%72 for _ in range(48)],'模z':[rn.randint(0,99)*1.5%72 for _ in range(48)],'頭':[0]*150,'次':[0]*530,'深':[0]*530,'横':[0]*530,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','brk','roar','warp','zap','ui'],'音時':[0]*15}
for q in '種 甲 乙 組 x y z f 命 最 攻 速 大 半 高 間 撃 考 癖 歩 光 燃 燃d 凍 vx vy vz 死 的 見 長 飛 遠 属 守 家x 家z 浮 壊 波'.split():L['体'+q]=[0]*120
for q in 'x z 大 倒 岩'.split():L['木'+q]=[-1 if q=='倒' else 0]*150
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',116,[72,0,76,79,76,0,74,72,69,0,72,74,76,0,74,0],[48,45,41,43],'triangle'),song('war',150,[67,0,67,69,72,0,71,69,67,0,64,65,67,0,62,0],[48,43,45,41],'square'),song('bossm',164,[57,0,58,57,64,0,62,58,57,0,53,52,57,0,56,0],[45,46,41,40],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='王国',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='戦い',cos=dot(PINK),src=LOGIC,vars=loc(LOGIC,前鍵='',カ高=3.8)),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW,鏡=1))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#5a3a9a'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='まぜまぜモンスター王国 スクラッチ版\n\n黒くされた モンスターを たおすと 仲間になる。ふえた みんなで お城へ とつげき！ 体30種と 頭30種を まぜて、ぜんぶで 900種。40話・大わざ6種・大がったい・終わらない ぼうえい戦。\n\nW A S D 走る　矢印 まわりを見る　J こうげき　K たいあたり　スペース ジャンプ・飛ぶ\nQ とつげき　E 大わざ　R 大がったい　1〜5 のりかえ　V 目線　Z オート　P 一時停止\n王国: 矢印とスペース　1〜5 画面　F T ボタン　C あいことば　H あそびかた')
if __name__=='__main__':build(H+'/../monster-mix.sb3',GAME)
