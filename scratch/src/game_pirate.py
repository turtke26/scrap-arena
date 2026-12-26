"""七つの海の大海賊 スクラッチ版。7つの海を自由に冒険する3D海賊ゲーム。長さはブラウザ版と同じ単位（x だけ左右が反対）、1秒30コマ。
絵(pirate-art.zip)は、ブラウザ版の3Dモデルを写真にとったもの。"""
from kit import *
import re
H=os.path.dirname(os.path.abspath(__file__))
Z=zipfile.ZipFile(H+'/pirate-art.zip');M=json.loads(Z.read('meta.json'));PM=M['pics'];IS=M['IS'];SH=M['SH'];EN=M['EN'];SEA=M['SEA']
MS={k:round(v[4]*2,5) for k,v in PM.items()} # 絵の1ドットが何メートルか
hx=lambda c:'#%06x'%c
argb=lambda c,a:(a<<24)|(int(c[1:],16))
r1=lambda v,n=1:round(v,n)
NL=len(IS);assert NL==77 and all(o['q']==i//11 for i,o in enumerate(IS));SUNK=M['SUNK'];NI=NL+len(SUNK);assert NI==98
SC=[(r1(-x),r1(z)) for x,z in M['SC']]
# ---- 港の前の、船が出てくる場所
def dock(o):
  best=None
  for i in range(72):
    a=i*5;x=-o['x']+math.sin(math.radians(a))*(o['r']+42);z=o['z']+math.cos(math.radians(a))*(o['r']+42)
    m=min(math.hypot(x+p['x'],z-p['z'])-p['r'] for p in IS if p is not o);c=SC[o['q']];m-=max(0,math.hypot(x-c[0],z-c[1])-600)
    if best is None or m>best[0]:best=(m,round(x),round(z),a)
  return best[1:]
DOCK=[dock(next(o for o in IS if o['q']==q and o['k']==0)) for q in range(7)]
TWR=[(i+1,r1(-t[0]),r1(t[2]),r1(t[1]),round(t[3]),6 if t[4]==2 else 5) for i,o in enumerate(IS) for t in o['tw']]
first=lambda i:next(j+1 for j,t in enumerate(TWR) if t[0]==i)
UPS=[('じょうぶな船体','船の体力 +10%',15),('大きな砲弾','大砲の強さ +10%',15),('すばやい たまごめ','大砲をうつ間かくが 4% 短く',12),('よく走る帆','速さ +4%',10),('艦隊のわく','仲間の船の数がふえる',8),('仲間の訓練','仲間の船の強さ +10%',15),('空と海の力','ふうせん・潜水艦の時間 +15%',8),('海竜の心ぞう','海竜の時間 +2秒・強さ +10%',10)]
CK=[('船の体力',4),('大砲の強さ',4),('速さ',3),('たまごめ',3),('もらうお金',5),('仲間の強さ',5)];CV=[CK[c%6][1]*(2 if c%5==4 else 1) for c in range(42)]
# ---- 絵
def ph(k):x=PM[k];return (Z.read(k+'.png'),x[2],x[3])
glow=lambda n,c:f'<defs><radialGradient id="{n}"><stop offset="0" stop-color="#fff"/><stop offset=".28" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
fire=lambda k:pic(100,100,f'<defs><radialGradient id="a"><stop offset="0" stop-color="#fffbe0" stop-opacity="{[1,1,.7,.25][k]}"/><stop offset=".4" stop-color="{["#ffe08a","#ffb040","#ff7a2a","#a04028"][k]}" stop-opacity="{[1,.95,.7,.4][k]}"/><stop offset="1" stop-color="{["#ffb040","#ff6a20","#c03018","#402020"][k]}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)')+''.join(circ(r1(50+math.cos(a*2.4+k)*(14+k*7)),r1(50+math.sin(a*2.4+k)*(14+k*7)),13-k*1.5,'url(#a)') for a in range(7)))
star=lambda r,q,n=5,x=50,y=50:' '.join(f'{x+math.sin(i*math.pi/n)*(r if i%2==0 else q):.1f},{y-math.cos(i*math.pi/n)*(r if i%2==0 else q):.1f}' for i in range(n*2))
lerpc=lambda a,b,t:'#'+''.join('%02x'%int(((a>>s&255)*(1-t)+(b>>s&255)*t)) for s in(16,8,0))
def sea(q):
  """空と海。まん中(高さ360)が水平線"""
  n,dp,hz_,sk=SEA[q][:4];o=f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hx(sk)}"/><stop offset=".55" stop-color="{lerpc(sk,hz_,.45)}"/><stop offset="1" stop-color="{hx(hz_)}"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lerpc(dp,hz_,.7)}"/><stop offset=".06" stop-color="{lerpc(dp,hz_,.3)}"/><stop offset=".3" stop-color="{hx(dp)}"/><stop offset="1" stop-color="{lerpc(dp,0,.35)}"/></linearGradient></defs>'
  return pic(490,430,o+rect(0,0,490,165,'url(#s)')+rect(0,164.5,490,265.5,'url(#w)')+rect(0,164.2,490,1.2,'#ffffff',0,'fill-opacity=".45"'),245,165)
cloud=lambda s:pic(200,70,''.join(elli(r1(100+math.sin(i*2.1+s)*70*(i/9)),r1(46-math.cos(i*1.7+s)*8-(9-i)*1.5),r1(34-i*1.9),r1(17-i*.8),'#fff','fill-opacity=".5"') for i in range(9)))
rg=random.Random(4)
storm=pic(380,300,'<defs><radialGradient id="c"><stop offset="0" stop-color="#4a4662" stop-opacity=".95"/><stop offset=".6" stop-color="#565270" stop-opacity=".6"/><stop offset="1" stop-color="#4a4662" stop-opacity="0"/></radialGradient><radialGradient id="d"><stop offset="0" stop-color="#9a96b8" stop-opacity=".55"/><stop offset="1" stop-color="#6a6688" stop-opacity="0"/></radialGradient></defs>'+elli(190,215,180,84,'url(#c)')+''.join(elli(r1(190+rg.uniform(-1,1)*(125-y*.15)),y,rg.randint(50,80),rg.randint(26,44),'url(#c)') for y in range(50,256,9))+''.join(elli(rg.randint(80,300),rg.randint(50,230),rg.randint(30,60),rg.randint(12,24),'url(#d)') for _ in range(16))+poly('200,60 170,150 192,150 160,250 226,130 200,130 224,60','#fff6b0','fill-opacity=".8"'),190,292)
under=pic(480,360,'<defs><linearGradient id="q" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ae8ff"/><stop offset=".18" stop-color="#2a9ac0"/><stop offset=".45" stop-color="#0e4a6c"/><stop offset=".5" stop-color="#1c5468"/><stop offset="1" stop-color="#8a9a70"/></linearGradient></defs>'+rect(0,0,480,360,'url(#q)')+''.join(poly(f'{x},0 {x+30},0 {x+w+60},230 {x+w-40},230','#e0fbff','fill-opacity=".07"') for x,w in((20,-60),(120,-20),(210,20),(320,40),(410,80))))
rock=pic(200,130,'<defs><linearGradient id="q" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a7080"/><stop offset="1" stop-color="#4a5a4c"/></linearGradient></defs>'+poly('0,130 14,86 30,60 44,20 62,0 140,0 158,28 176,66 188,96 200,130','url(#q)')+poly('62,0 84,50 70,130 44,130 44,20','#000','fill-opacity=".14"')+poly('140,0 122,60 136,130 170,130 158,28','#fff','fill-opacity=".07"'),100,130)
hull=pic(100,24,path('M2,6 Q50,2 98,4 Q86,24 50,23 Q14,22 2,6z','#0c2c3c')+path('M8,8 Q50,5 92,6','none','stroke="#4a90a8" stroke-width="2" stroke-opacity=".6"'),50,5)
fish=lambda c:pic(60,30,elli(26,15,20,10,c)+poly('42,15 58,4 58,26',c)+poly('22,6 32,0 34,8',c)+circ(14,12,2.6,'#fff')+circ(13.4,12,1.3,'#111'),30,15)
key_=lambda t,l,c:pic(30,34,circ(15,14,13.5,'#0c2a44','stroke="#ffe0a0" stroke-width="1.8" fill-opacity=".85"')+c+txt(t,24,10,9,'#ffe04a','#0c2a44')+txt(l,15,32,7.5,'#fff','#0c2a44'))
tip=lambda t:pic(170,28,rect(1,1,168,26,'#0a2238',9,'fill-opacity=".82" stroke="#ffe04a" stroke-width="1.8"')+circ(18,14,9.5,'#ffe04a')+txt('F',18,18.5,13,'#20222a',None)+txt(t,96,19,13.5,'#fff',None))
tag=lambda t,c,w=74:pic(w,20,rect(1,1,w-2,18,'#0a2238',7,f'fill-opacity=".8" stroke="{c}" stroke-width="1.5"')+txt(t,w/2,14.3,11,'#fff',None))
bar=lambda x,y,w,h:rect(x,y,w,h,'#0a2238',8,'fill-opacity=".62" stroke="#e8c878" stroke-width="1.4"')
FX={'big':pic(480,360,rect(0,0,480,360,'#fff',0,'fill-opacity="0.01"')),'e1':fire(0),'e2':fire(1),'e3':fire(2),'e4':fire(3),
 'smoke':pic(100,100,'<defs><radialGradient id="a"><stop offset="0" stop-color="#e8e4dc" stop-opacity=".9"/><stop offset="1" stop-color="#a8a49c" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)')),
 'splash':pic(100,100,'<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#f0fbff" stop-opacity=".95"/></linearGradient></defs>'+path('M10,98 Q18,40 26,60 Q34,10 42,46 Q50,-14 58,46 Q66,10 74,60 Q82,40 90,98z','url(#a)')+elli(50,95,44,6,'#fff','fill-opacity=".7"'),50,95),
 'bubble':pic(100,100,circ(50,50,40,'#d8f8ff','fill-opacity=".45" stroke="#fff" stroke-width="6"')),
 'spark':pic(100,100,poly(star(49,8,4),'#fff6c8')+poly(star(30,8,4,50,50),'#ffd84a','transform="rotate(45 50 50)"')),
 'xmark':pic(60,60,line(14,14,46,46,'#fff',16)+line(46,14,14,46,'#fff',16)+line(14,14,46,46,'#e8281a',10)+line(46,14,14,46,'#e8281a',10)),
 'storm':storm,'under':under,'rock':rock,'hull':hull,'fish1':fish('#ff9a4a'),'fish2':fish('#ffe04a'),'fish3':fish('#7ad8ff'),
 'cross':pic(40,40,circ(20,20,11,'none','stroke="#fff" stroke-width="2.4" stroke-opacity=".9"')+circ(20,20,2,'#fff')),
 'aim':pic(50,24,elli(25,12,22,9,'none','stroke="#ffe04a" stroke-width="2.6" stroke-opacity=".85"')+elli(25,12,3,1.6,'#ffe04a')),
 'lock':pic(100,100,''.join(path(f'M{50+sx*46},{50+sy*22} V{50+sy*46} H{50+sx*22}','none','stroke="#ff5a3a" stroke-width="6"') for sx in(-1,1) for sy in(-1,1))),
 'arrow':pic(30,30,poly('28,15 6,3 11,15 6,27','#ffe04a','stroke="#5a3a00" stroke-width="1.5"')),
 'g1':tag('とりで','#ff7a5a',52),'g2':tag('宝の島','#ffd84a',52),'g3':tag('海の主','#ff3a2a',52),'g4':tag('つぎの海','#7af0b0',60),
 'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".55" stop-color="#F00" stop-opacity="0"/><stop offset="1" stop-color="#F00" stop-opacity=".5"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'hud':pic(480,360,bar(4,4,136,72)+circ(18,14,6.5,'#ffd040','stroke="#a06a10" stroke-width="1.5"')+txt('船',18,34.5,10,'#c8ffd4',None)+txt('追風',21,46.5,8.5,'#c8f0ff',None)+txt('海竜',21,57.5,8.5,'#ffdca8',None)+txt('艦隊',21,70.5,9.5,'#fff',None)),
 'mini':pic(76,76,circ(38,38,35,'#0c3a58','stroke="#e8c878" stroke-width="3" fill-opacity=".85"')),
 'me':pic(16,16,poly('15,8 2,2 5,8 2,14','#fff','stroke="#0c3a58" stroke-width="1"')),'me2':pic(24,24,poly('23,12 3,3 8,12 3,21','#fff','stroke="#c02010" stroke-width="2.5"')),
 'prog':pic(150,24,bar(1,1,148,22)+txt('とりで　 /3　宝　 /3',76,16.5,11.5,'#ffe8b0',None)),
 'done':tag('制覇！','#7af0b0',46),'o2':tag('集まれ','#8fe0ff',54),'t1':tag('ふうせんの ガス','#ffb0a0',110),'t2':tag('空気','#7ae8ff',60),'t3':tag('大海竜','#ffc030',60),
 'f1':tip('宝を ほる'),'f2':tip('宝箱を 引き上げる'),'f3':tip('船を のっとる'),'f4':tip('のっとって 売る'),'f5':tip('港に はいる'),
 'k1':key_('1','空飛ぶ',elli(14,10,8,6.5,'#ff8a6a')+rect(10,18,8,4,'#c89a60',1)),'k2':key_('2','潜水艦',elli(14,15,8.5,5,'#ffc84a')+rect(12,8,4,4,'#ffc84a')),'k3':key_('R','大海竜',path('M5,18 Q9,8 14,14 T23,11','none','stroke="#5af0c0" stroke-width="4" stroke-linecap="round"')),'k4':key_('X','ロケット',poly('8,20 11,12 19,6 17,15','#ff7a4a')),'k5':key_('E','一斉砲撃',''.join(circ(8+i*6,17-i*3,2.8,'#d8e8f4') for i in range(3))),
 'q':pic(60,40,txt('???',30,28,24,'#fff','#5a5048')),
 'map':pic(480,360,rect(0,0,480,360,'#0a2238')+rect(62,4,356,352,'#e8d4a0',10,'stroke="#8a6a30" stroke-width="5"')+txt('B: とじる',32,350,11,'#fff',None)+''.join(circ(434,120+i*24,5,c)+txt(t,460,124+i*24,10,'#fff',None) for i,(c,t) in enumerate([('#1a9a5a','港'),('#d83a2a','とりで'),('#2a6ae0','味方'),('#f0b010','宝'),('#8a4ae0','海の底'),('#8a9a5a','島')]))),
 'tabs':pic(480,40,''.join(rect(5+i*96,4,92,30,'#0c2a44',8,'stroke="#e8c878" stroke-width="1.5" fill-opacity=".92"')+txt(t,51+i*96,24,12.5,'#fff4d8',None) for i,t in enumerate(['1 船','2 艦隊','3 強化','4 船員','5 きろく']))),
 'tabon':pic(96,34,rect(2,2,92,30,'none',8,'stroke="#ffd84a" stroke-width="3.5"')),
 'menuhint':pic(480,24,rect(0,0,480,24,'#081a2c',0,'fill-opacity=".85"')+txt('1〜5 ページ　矢印 えらぶ　スペース 決定　Q 海へ出る',240,17,12.5,'#fff4d8',None)),
 'owned':tag('もっている','#7af0b0',80),'riding':tag('のっている','#ffb04a',80),
 'bow':pic(480,360,'<defs><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b07a44"/><stop offset="1" stop-color="#6a4424"/></linearGradient></defs>'+poly('240,222 330,300 420,372 60,372 150,300','url(#d)')+''.join(line(240+d*.25,232,240+d*1.6,366,'#5a3818',1.5) for d in range(-90,91,30))+poly('240,214 262,226 440,366 400,366 240,232 80,366 40,366 218,226','#d8a860','stroke="#5a3818" stroke-width="2"')+poly('235,222 245,222 242,150 238,150','#7a5230')+rect(236,286,8,74,'#5a3818')+circ(240,312,34,'none','stroke="#8a5a2a" stroke-width="8"')+circ(240,312,34,'none','stroke="#c89050" stroke-width="2.5"')+''.join(line(240,312,r1(240+math.cos(i*.785)*46),r1(312+math.sin(i*.785)*46),'#8a5a2a',5) for i in range(8))+circ(240,312,8,'#ffd040')),
 'rail':pic(480,360,rect(-10,262,500,12,'#d8a860',3,'stroke="#5a3818" stroke-width="2"')+''.join(rect(20+i*56,274,9,50,'#a87440',2) for i in range(9))+rect(-10,318,500,50,'#7a5230')+''.join(rect(x-15,276,30,62,'#1c1e26',8)+circ(x,280,17,'#2c303c','stroke="#0c0e14" stroke-width="3"')+circ(x,280,8,'#07080c') for x in(105,240,375)))}
for c in '0123456789':FX['d'+c]=pic(14,20,txt(c,7,17,18,'#fff','#06202a',ow=3))
for q in range(7):FX[f'bg{q+1}']=sea(q);FX[f'mn{q+1}']=pic(110,20,txt(SEA[q][0],55,15,12.5,'#fff','#2a4a5a'));FX[f'bn{q+1}']=pic(220,22,txt(SEA[q][4],110,16,14,'#ffd0c0','#5a0c08'))
for i in range(3):FX[f'cl{i+1}']=cloud(i*2.2)
art=dict(FX)
for k in PM:
  assert k not in art or k in('big',),k
  art[k]=ph(k)
sub='はじめの海で うでをみがけ|夕日の海に イカがひそむ|きりの中から 幽霊船|宝がねむる 青い海|鉄のとりでと 火の山|氷の海の 三つ首竜|海賊王が 待っている'.split('|')
bn={'title':card([('七つの海の大海賊',46,'#FFD84A'),('スクラッチ版',15,'#E8F8FF'),('スペースキーで 船を出す',19)]),'dead':card([('しずんだ…',42,'#9ac8ff'),('港から やり直そう',17)]),'fort':card([('とりでを せんりょうした！',30,'#FFE060'),('この とりでは 仲間になる',15)]),'tre':card([('宝を 見つけた！',36,'#FFE060')]),'cap':card([('のっとり 成功！',32,'#8FE0FF')]),'fly':card([('空飛ぶ船！',36,'#FFB08A'),('クリックで ばくだんを落とす',14)]),'sub':card([('潜水艦！',36,'#FFD060'),('クリックで 魚らい。空気に 気をつけて',14)]),'drg':card([('大海竜へんしん！',38,'#5AF0C0'),('クリックで 火をはく。体当たりも 強い',14)]),'volley':card([('艦隊 いっせい砲撃！',28,'#8FE0FF')]),'fleet':card([('敵の 大艦隊が 来た！',30,'#FF8A6A')]),'beat':card([('海の主を たおした！',36,'#FFE060')]),'all':card([('七つの海を せいはした！',34,'#FFE060'),('きみが 本当の 海賊王だ！',22)]),
 'howto':card([('あそびかた',20,'#FFD84A'),('W A S D: 船を動かす　スペース: 追い風で加速',12),('マウス: ねらう（はしに寄せると 見回す）　クリック・J: 大砲',12),('F を長おし: 宝をほる・弱った敵の船を のっとる・港',12),('1: 空飛ぶ船　2: 潜水艦　R: 大海竜（オレンジの棒がたまったら）',12),('X: ロケット　E: 艦隊いっせい砲撃　T: 艦隊の命令',12),('B: 地図　V: 船長の視点　Z: オート操縦　C: 正面を見る',12),('とりで3つと 宝3つを 手に入れると 海の主が出る',13,'#7AFFD0'),('スペースキーで 出発！',18,'#FFE060')],440,'#0c2a44')}
for q in range(7):bn[f'sea{q+1}']=card([(SEA[q][0],38,'#FFFFFF'),(sub[q],15,'#DFF4FF')]);bn[f'boss{q+1}']=card([('海の主が あらわれた！',20,'#FFD0C0'),(SEA[q][4],40,'#FF6A4A')])
R_=random.Random(3)
SHIPB={3:16,5:20,7:24};SCB={3:2.1,5:1.8,7:1.9};BL=[42,40,SH[15][1]*2.1,46,SH[19][1]*1.8,46,SH[23][1]*1.9]
cost=[round(360*1.38**l/10)*10 for l in range(15)]
V={'状態':'title','遊んだ':0,'知らせ':'','こま':0,'金':200,'海':0,'今の海':1,'船':1,'見る船':1,'見る仲間':2,'見る強化':1,'見る船員':1,'ページ':1,'仲間数':0,'仲間わく':3,'地図':0,'モード':0,'視点':0,'オート':0,'命令':1,
 '自X':0,'自Y':0,'自Z':0,'自向':0,'自速':0,'自傾':0,'自HP':1,'自最大':1,'自威':9,'自最速':1,'自長':11,'自光':0,'自揺':0,'死待':0,'ずれ':0,'向き':0,'s向':0,'c向':1,'目X':0,'目Y':10,'目Z':0,'目高':14,'目離':33,'地平':30,'照X':0,'照Y':0,'狙X':0,'狙Z':0,'狙番':0,
 '追風':100,'ガス':100,'空気':100,'ゲージ':0,'竜時':0,'竜口':0,'竜角':0,'竜先':0,'ロ待':0,'一斉待':0,'一斉中':0,'案内':0,'掘り':0,'港の中':0,'今の砦':0,'主':0,'主撃':0,'オ種':0,'オX':0,'オZ':0,'縮塔':MS['tw1'],'縮城':MS['kp1']}
OF='機X 機Y 機Z 機HP 機最大 機型 機体 機種 機向 機望 機速 機行 機最速 機的 機間 機威 機長 機沈 機光 機商'.split()
RP=M['rep']
L={'強化':[0]*8,'持ち船':[1]+[0]*23,'仲間':[2]+[0]*13,'船員':[0]*42,'船員力':[0]*6,'島済':[0]*98,'主済':[0]*7,'港':[],
 '船名':[s[0] for s in SH],'船長':[s[1] for s in SH],'船砲':[s[4] for s in SH],'船体力':[s[5] for s in SH],'船速':[s[6] for s in SH],'船旋':[s[7] for s in SH],'船ねだん':[s[8] for s in SH],'やといね':[round(s[8]*.4/10)*10+150 for s in SH],'船縮':[MS[f's{i+1}h4'] for i in range(24)],
 '敵名':[e[1] for e in EN],'敵船':[e[0]+1 for e in EN],'敵海':[e[3] for e in EN],'敵金':[e[4] for e in EN],'敵縮':[MS[f'e{i+1}h4'] for i in range(15)],'敵上':[sum(e[3]<=q for e in EN) for q in range(7)],'敵下':[1+sum(e[3]<q-2 for e in EN) for q in range(7)],
 '海名':[s[0] for s in SEA],'海X':[c[0] for c in SC],'海Z':[c[1] for c in SC],'港X':[d[0] for d in DOCK],'港Z':[d[1] for d in DOCK],'港向':[d[2] for d in DOCK],
 '島X':[r1(-o['x']) for o in IS]+[r1(-s[2]) for s in SUNK],'島Z':[r1(o['z']) for o in IS]+[r1(s[3]) for s in SUNK],'島R':[r1(o['r']) for o in IS]+[0]*21,'島種':[o['k'] for o in IS]+[4]*21,'島海':[o['q'] for o in IS]+[s[1] for s in SUNK],
 '島絵':[f"i{o['q']+1}{o['k']}" for o in IS],'島縮':[round(MS[f"i{o['q']+1}{o['k']}0"]*o['r']/RP[f"{o['q']}{o['k']}"],4) for o in IS],
 '島宝X':[r1(-(o.get('tx') or o['x'])) for o in IS]+[r1(-s[2]) for s in SUNK],'島宝Z':[r1(o.get('tz') or o['z']) for o in IS]+[r1(s[3]) for s in SUNK],'島宝Y':[r1(o['th']) for o in IS]+[-56]*21,'島塔':[first(i+1) if o['k']==1 else 0 for i,o in enumerate(IS)],
 '塔島':[t[0] for t in TWR]+[0],'塔X':[t[1] for t in TWR],'塔Y':[t[2] for t in TWR],'塔Z':[t[3] for t in TWR],'塔HP':[t[4] for t in TWR],'塔種':[t[5] for t in TWR],
 '主名':[s[4] for s in SEA],'主HP':[3600,9000,19000,36000,60000,95000,160000],'主威':[12,18,26,36,48,62,80],'主船':[SHIPB.get(q+1,0) for q in range(7)],'主長':[r1(b) for b in BL],'主縮':[MS[f'b{q+1}h0'] for q in range(7)],'主金倍':[r1((q+1)**1.6,2) for q in range(7)],'主色':['#ff8a3a','#3a4a8a','#7affd0','#7ac84a','#303038','#9ae8ff','#303038'],'宝倍':[r1((q+1)**1.4,2) for q in range(7)],
 '強化名':[u[0] for u in UPS],'強化説明':[u[1] for u in UPS],'強化最大':[u[2] for u in UPS],'強化ねだん':cost,
 '船員名':M['CN'],'船員働':[f'{CK[c%6][0]} +{CV[c]}%' for c in range(42)],'船員値':[CV[c]/100 for c in range(42)],'波X':[R_.randint(0,220) for _ in range(34)],'波Z':[R_.randint(0,220) for _ in range(34)]}
for n in OF:L[n]=[0]*52
for n in '弾X 弾Y 弾Z 弾VX 弾VY 弾VZ 弾時 弾威 弾組 弾爆 弾的 弾種 効X 効Y 効Z 効え 効大 効時 効長 近島 敵番 味番 竜X 竜Z'.split():L[n]=[]
exec(open(H+'/pirate_code.py').read())
FLOW,LOGIC,DRAW=[re.sub(r'#(.+?)定数',lambda m:str(eval(m[1])),x) for x in (FLOW,LOGIC,DRAW)]
def v0(s):return {k:0 for k in s.split()}
SPR=[dict(name='ゲーム',cos={'k':FX['spark']},src=FLOW,vars=v0(FLOWV)),dict(name='海の計算',cos={'k':FX['bubble']},src=LOGIC,vars={k:v for k,v in v0(LOGICV).items() if k not in V}),dict(name='画面',cos=art,src=DRAW,vars={k:v for k,v in v0(DRAWV).items()},lists=['描奥','描X','描Y','描え','描大','描角','描傷','描影'])]
songs=[('title',108,[62,0,65,67,69,0,69,0,69,72,70,69,67,0,67,0,67,69,70,0,70,69,67,69,65,0,62,0,62,0,0,0],[38,34,31,38],'triangle'),
 ('sea',132,[57,60,62,0,62,0,62,64,65,0,65,0,65,67,64,0,64,0,62,60,60,62,0,0,57,60,62,0,62,0,60,59],[38,29,36,33],'triangle'),
 ('bosst',160,[50,50,0,51,50,0,57,56,50,50,0,51,53,0,51,0,50,50,0,51,50,0,62,60,58,0,57,0,51,0,50,0],[26,26,34,33],'sawtooth')]
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
SFX=[one('shot',('n',0,.22,.26),(130,0,.2,'triangle',.3,.4)),one('boom2',('n',0,.45,.3),(85,0,.4,'triangle',.28,.4)),one('warp',(200,0,.5,'sine',.2,3),(300,.05,.45,'triangle',.12,3)),one('cannon',(70,0,1.2,'sawtooth',.2,2.5),('n',0,1,.18)),one('form',(300,0,.12,'square',.1,1.5),(450,.12,.12,'square',.1,1.5),(700,.24,.25,'square',.1,1.4)),one('mis2',('n',0,.35,.14),(380,0,.35,'triangle',.14,2.2)),one('warn',(520,0,.22,'square',.1,.7),(520,.3,.22,'square',.1,.7),(520,.6,.3,'square',.1,.7))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners=bn,backdrops={'sea':pic(480,360,rect(0,0,480,360,'#1f86b0'))},mon=[('知らせ',4,86)],lmon=[('港',8,46,256,262)],songs=songs,sfx=SFX,
 about='七つの海の大海賊 スクラッチ版\n\nW A S D 船を動かす　スペース 追い風で加速　マウス ねらう　クリック・J 大砲\nF 長おし: 宝をほる・弱った敵の船をのっとる・港に入る\n1 空飛ぶ船　2 潜水艦　R 大海竜　X ロケット　E 艦隊いっせい砲撃　T 命令\nB 地図　V 船長の視点　Z オート操縦　C 正面を見る\n\nとりで3つと宝3つを手に入れると 海の主が出る。たおすと 次の海へ。\n\n改造のヒント\n・船の強さ: リスト「船体力」「船砲」「船速」\n・海の主: リスト「主HP」「主威」\n・島の場所: リスト「島X」「島Z」\n・絵は、ブラウザ版の3Dモデルを写真にとったものです')
if __name__=='__main__':build(H+'/../pirate-seas.sb3',GAME)
