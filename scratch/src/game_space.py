"""銀河大艦隊 スクラッチ版。100ステージ・味方100種類・自分の船100せき・ボス20体の3D宇宙バトル。長さはブラウザ版と同じ単位、1秒30コマ。
絵(space-art.zip)は、ブラウザ版の3Dモデルを写真にとったもの。"""
from kit import *
import re
H=os.path.dirname(os.path.abspath(__file__))
Z=zipfile.ZipFile(H+'/space-art.zip');M=json.loads(Z.read('meta.json'));PM=M['pics'];D=M['data'];TY=D['ty'];SHIPS=D['ships'];FLEET=D['fleet'];STG=D['stg'];BOSS=D['boss']
r2=lambda v,n=2:int(v) if v==int(v) else round(v,n)
# ---- 船の型 115種（味方100 + 敵15）。番号は 1 から
TK=[f[0] for f in FLEET]+[k for k in TY if TY[k].get('e')];TI={k:i+1 for i,k in enumerate(TK)}
def role(k):
  t=TY[k];o=[]
  for a,b in (('heal','なおす'),('prot','まもる'),('haste','おうえん'),('slowA','のろのろ'),('gold','コイン'),('chg','ためる'),('rev','よみがえる'),('bm','大ばくはつ'),('las','光線'),('beam','太ビーム'),('ram','体当たり'),('lau','母艦'),('hide','かくれる'),('lure','おとり'),('rage','いかり')):
    if t.get(a):o.append(b)
  if t.get('k')==4:o.append('いなずま')
  if t.get('k')==2:o.append('ばくだん')
  if t.get('k')==1:o.append('ミサイル')
  if t.get('k')==5:o.append('こおり')
  if (t.get('w') or {}).get('dot'):o.append('もやす')
  return ' '.join(o) or '-'
PX=lambda k:84 if TY[k].get('small') else 130 if TY[k]['L']<100 else 190
T=lambda f:[f(TY[k]) for k in TK]
DPS=lambda t:t['d']*t['g']+(t.get('ram',0)*.5 if t.get('ram') else 0)
# ---- 自分の船 100せき。とくべつな技は「技」の番号で持つ
WZ=['跳','貫','追','爆','電','戻','波','割','渦','育','止','金','穴','時','押','処','満','毒','召','守','癒','剣','後','環','副','雨','坂','賽','命','虹','線','雷','形','列','超','急']
WI={k:i+1 for i,k in enumerate(WZ)}
def wz(s):
  w=s['w'];o=dict.fromkeys(WZ,0);k=w.get('k',0)
  o.update({'跳':w.get('bn',0),'貫':1 if k==3 or w.get('pc') else 0,'追':1 if k==1 else 0,'爆':w.get('a',0) if k in(2,3,4,1) else 0,'電':1 if k==4 else 0,'戻':w.get('ret',0),'波':w.get('wave',0),'割':w.get('split',0),'渦':w.get('swirl',0) or w.get('wob',0),'育':w.get('grow',0),'止':w.get('stun',0) or (1 if w.get('ice') else 0),
   '金':w.get('gold',0),'穴':w.get('hole',0),'時':1 if w.get('time') else 0,'押':w.get('push',0),'処':w.get('exec',0),'満':w.get('full',0),'毒':r2(w.get('dot',0)),'召':w.get('sum',0),'守':w.get('def',0),'癒':w.get('ah',0),'剣':w.get('swd',0),'後':w.get('back',0),'環':w.get('ring',0),'副':w.get('opt',0),'雨':w.get('rain',0),
   '坂':w.get('ramp',0),'賽':w.get('dice',0),'命':w.get('lv',0),'虹':w.get('hue',0),'線':1 if w.get('beam') else 0,'雷':w.get('mine',0),'形':{'heart':1,'star':2,'x':3,'line':4}.get(w.get('pat'),0),'超':w.get('nova',0),'急':w.get('f',0)})
  if o['割'] or o['雷'] or o['穴']:o['爆']=o['爆'] or 30
  return o
SW=[]
for s in SHIPS:
  w=s['w'];o=wz(s);n=w['n'];cd=w['cd']*30;d=w['d'];v=w['v'];life=900/v if not o['雷'] else 3
  tot=n+o['環']+o['副']+(1 if o['後'] else 0)
  if o['形']==1:n=12;d=d*w['n']/12
  if tot>12 and not o['形']:n=max(3,12-o['環']-o['副']);d=d*tot/(n+o['環']+o['副']+(1 if o['後'] else 0));tot=12
  f=1
  if o['線']:f=max(1,3/cd)
  else:
    f=max(1,tot/cd*30*life/26,2/cd)
  SW.append((n,max(1,round(cd*f)),round(d*max(1,round(cd*f))/cd,1),v,w['s'],w['sp'],o))
hx=lambda c:'#%06x'%c if isinstance(c,int) else '#'+''.join('%02x'%int(max(0,min(1,x))*255) for x in c)
argb=lambda c,a:(a<<24)|(int(c[1:],16))
# ---- 強化
UP=[['攻撃','弾・剣が強くなる',20],['装甲','体力がふえる',20],['エンジン','速くなり、加速が長く続く',10],['ミサイル','ミサイルの数と威力がふえる',20],['銀河砲','必殺のビームが強くなる',20],['自動修理','体力が少しずつ回復する',10],['艦隊の強さ','味方の船ぜんぶが強くなる',20]]
cost=lambda l:round(500*1.62**min(l,10)*1.24**max(0,l-10)/50)*50
# ---- ステージ 100。敵の出る順番を文字の列にしておく（a=ドローン b=レイダー …、| で次の波）
EK=[k for k in TK if TY[k].get('e') and k!='tower'];EC={k:chr(97+i) for i,k in enumerate(EK)}
pwf=lambda i:1.107**min(29,i)*(1+.022*max(0,min(i,29)-8))*1.07**max(0,i-29)
def plan(i):
  c=i//5;m=STG[i][1];W=[];nw=1 if m in('boss','ace') else 3 if m in('tower','guard') else 3+(c>2);k=i if i<40 else 40+(i-40)*.2;R=lambda v:int(v+.5)
  for j in range(nw):
    g=1+j*.25;q=.62 if i>=30 else 1;w={'drone':R((12+k*2.4)*g*q),'raider':R((2+k*1.3)*g*q) if i else 0,'gun':R((1 if i else 0)+k*.32*g*q),'ecru':max(0,R((k-1)*.26*g*q)),'ebat':max(0,R((k-4)*.17*g)),'ecar':3 if i==17 else max(0,R((k-7)*.07*g))}
    if i>=30:
      A=['esh','ebo','emo'];B=['ecb','esq','ecu'];w[A[c%3]]=R((14+k*.25)*g)
      if i>=45:w[A[(c+1)%3]]=R((8+k*.2)*g)
      w[B[(c+j)%3]]=R(2+k*.07*g)
      if i>=40:w[B[(c+j+1)%3]]=w.get(B[(c+j+1)%3],0)+R(1+k*.05*g)
      if i>=35:w[['edr','etu'][(c+j)%2]]=R(1+(i-35)*.03*g)
    W.append(w)
  return W
sr=random.Random(7);STR=[];SCO=[]
MAXN=lambda i:55+min(85,i*1.7)
for i in range(100):
  W=plan(i);N=sum(sum(w.values()) for w in W);f=min(1.8,MAXN(i)/N);full=sum(TY[k]['coin']*n for w in W for k,n in w.items());o=[];got=0
  for w in W:
    l=[]
    for k,n in w.items():
      c=int(n*f+.5) if n*f>=.5 else (1 if n and sr.random()<n*f*1.5 else 0);l+=[k]*c
    sr.shuffle(l);l.sort(key=lambda k:sr.random()+(0 if TY[k].get('small') else .5));got+=sum(TY[k]['coin'] for k in l);o.append(''.join(EC[k] for k in l) or 'aaa')
  if STG[i][1]=='ace':
    n=8 if i>90 else 6 if i>60 else 5;tt=['esh','ecb','edr','esq','etu','edr','ecu','etu'] if i>=60 else ['raider','ecru','ebat','raider','ecar'];o=[''.join(EC[k] for k in tt[:n])];got=full
  STR.append('|'.join(o));SCO.append(round(full/max(1,got)*1.1*math.sqrt(pwf(i)),2))
MN={'kill':'敵をぜんぶたおせ','guard':'ステーションを守れ','tower':'エネルギー塔をこわせ','boss':'ボスをたおせ','ace':'強敵をぜんぶたおせ','survive':'90秒 生きのこれ','collect':'星のかけらを集めろ','escort':'輸送船を守れ'}
NT=[(8 if i==18 else min(8,3+i//5)) if STG[i][1]=='tower' else 0 for i in range(100)]
# ---- 絵
def ph(k):x,y,w,h=PM[k];return (Z.read(k+'.png'),x,y)
glow=lambda n,c,s=.5:f'<defs><radialGradient id="{n}"><stop offset="0" stop-color="#fff"/><stop offset=".28" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
fire=lambda k:pic(100,100,f'<defs><radialGradient id="a"><stop offset="0" stop-color="#fffbe0" stop-opacity="{[1,1,.7,.25][k]}"/><stop offset=".4" stop-color="{["#ffe08a","#ffb040","#ff7a2a","#a04028"][k]}" stop-opacity="{[1,.95,.7,.4][k]}"/><stop offset="1" stop-color="{["#ffb040","#ff6a20","#c03018","#402020"][k]}" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#a)')+''.join(circ(50+math.cos(a*2.4+k)*(14+k*7),50+math.sin(a*2.4+k)*(14+k*7),13-k*1.5,'url(#a)') for a in range(7)))
star=lambda r,q,n=5,x=50,y=50:' '.join(f'{x+math.sin(i*math.pi/n)*(r if i%2==0 else q):.1f},{y-math.cos(i*math.pi/n)*(r if i%2==0 else q):.1f}' for i in range(n*2))
FX={'big':pic(480,360,rect(0,0,480,360,'#fff',0,'fill-opacity="0.01"')),
 'e1':fire(0),'e2':fire(1),'e3':fire(2),'e4':fire(3),
 'ring':pic(100,100,circ(50,50,44,'none','stroke="#9fe0ff" stroke-width="4" stroke-opacity=".75"')+circ(50,50,39,'none','stroke="#fff" stroke-width="1.5" stroke-opacity=".6"')),
 'spark':pic(60,60,poly(star(29,5,4,30,30),'#fff6c8')+circ(30,30,7,'#fff')),
 'shot':pic(60,60,glow('q','#ff4a5a')+circ(30,30,29,'url(#q)')),'mis':pic(60,60,glow('q','#ffa030')+circ(30,30,29,'url(#q)')),'hole':pic(100,100,'<defs><radialGradient id="q"><stop offset=".25" stop-color="#05000c"/><stop offset=".5" stop-color="#8a3aff" stop-opacity=".9"/><stop offset="1" stop-color="#5a20c0" stop-opacity="0"/></radialGradient></defs>'+circ(50,50,49,'url(#q)')+elli(50,50,44,11,'none','stroke="#d0a0ff" stroke-width="3" stroke-opacity=".7"')),
 'crystal':pic(60,100,'<defs><linearGradient id="q" x1="0" x2="1"><stop offset="0" stop-color="#e0a0ff"/><stop offset=".5" stop-color="#9a3cff"/><stop offset="1" stop-color="#4a10a0"/></linearGradient></defs>'+poly('30,1 57,36 46,78 30,99 14,78 3,36','url(#q)','stroke="#fff" stroke-width="2"')+poly('30,1 38,38 30,99 22,38','#fff','fill-opacity=".35"')),
 'shard':pic(100,100,glow('q','#ffd84a')+circ(50,50,49,'url(#q)','fill-opacity=".8"')+poly(star(34,14),'#fff0a0','stroke="#fff" stroke-width="2"')),
 'i1':pic(60,60,circ(30,30,27,'#123c2a','stroke="#5affa0" stroke-width="4"')+rect(25,13,10,34,'#7affb0',2)+rect(13,25,34,10,'#7affb0',2)),'i2':pic(60,60,circ(30,30,27,'#0c2c4c','stroke="#5ac8ff" stroke-width="4"')+poly('34,8 16,34 28,34 24,52 44,26 32,26','#8ae0ff')),'i3':pic(60,60,circ(30,30,27,'#4c2c0c','stroke="#ffb05a" stroke-width="4"')+poly('30,8 38,22 38,44 46,52 14,52 22,44 22,22','#ffd08a')),
 'cross':pic(50,50,circ(25,25,13,'none','stroke="#9ff0ff" stroke-width="2" stroke-opacity=".9"')+''.join(line(25+math.cos(a)*17,25+math.sin(a)*17,25+math.cos(a)*23,25+math.sin(a)*23,'#9ff0ff',2) for a in(0,1.5708,3.1416,4.7124))+circ(25,25,1.8,'#fff')),
 'lock':pic(100,100,''.join(path(f'M{50+sx*46},{50+sy*22} V{50+sy*46} H{50+sx*22}','none','stroke="#ff5a4a" stroke-width="5"') for sx in(-1,1) for sy in(-1,1))),
 'arrow':pic(40,40,poly('38,20 8,4 15,20 8,36','#ff6a4a','stroke="#fff" stroke-width="2"')),'arrow2':pic(40,40,poly('38,20 8,4 15,20 8,36','#ffe04a','stroke="#fff" stroke-width="2"')),
 'slash':pic(300,150,'<defs><linearGradient id="q" x1="0" x2="1"><stop offset="0" stop-color="#8ff" stop-opacity="0"/><stop offset=".6" stop-color="#bff" stop-opacity=".8"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>'+path('M6,120 Q150,-70 294,60 Q160,0 6,120z','url(#q)')),
 'flame':pic(60,60,glow('q','#5ac8ff')+circ(30,30,29,'url(#q)')),'goldg':pic(100,100,glow('q','#ffc030')+circ(50,50,49,'url(#q)','fill-opacity=".55"')),
 'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".55" stop-color="#F00" stop-opacity="0"/><stop offset="1" stop-color="#F00" stop-opacity=".6"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)')),
 'hud':pic(480,360,rect(6,304,150,50,'#061028',8,'fill-opacity=".62" stroke="#4a78c8" stroke-width="1.5"')+txt('体力',22,320,10,'#bfe0ff',None)+txt('加速',22,333,10,'#bfe0ff',None)+txt('銀河砲',25,347,9.5,'#bfe0ff',None)+rect(324,304,150,50,'#061028',8,'fill-opacity=".62" stroke="#4a78c8" stroke-width="1.5"')+txt('ミサイル E',330,320,10,'#ffd8a0',None,'start')+txt('のこりの船',330,334,10,'#bfe0ff',None,'start')+txt('援軍 T',330,348,10,'#a0ffc0',None,'start')
   +rect(6,6,116,34,'#061028',8,'fill-opacity=".62" stroke="#4a78c8" stroke-width="1.5"')+txt('味方の艦隊',12,20,10,'#8ad8ff',None,'start')+txt('敵',12,34,10,'#ff9a8a',None,'start')),
 'ready':pic(120,24,txt('銀河砲 R !!',60,18,16,'#7affff','#0a3a5a')),
 'tabs':pic(480,40,''.join(rect(6+i*79,4,75,30,'#0c1c40',8,'stroke="#4a78c8" stroke-width="1.5" fill-opacity=".9"')+txt(t,43.5+i*79,24,11.5,'#dfeeff',None) for i,t in enumerate(['1 出撃','2 自分の船','3 味方','4 強化','5 エンドレス','6 きろく']))),
 'tabon':pic(79,34,rect(2,2,75,30,'none',8,'stroke="#ffd84a" stroke-width="3.5"')),
 'menuhint':pic(480,24,rect(0,0,480,24,'#050a1c',0,'fill-opacity=".8"')+txt('1〜6 ページ　← → 1つ　↑ ↓ 10こ　スペース 決定',240,17,12.5,'#dfeeff',None)),
 'lockb':pic(120,120,rect(30,54,60,48,'#c8a040',8,'stroke="#fff" stroke-width="3"')+path('M42,54 V36 Q60,10 78,36 V54','none','stroke="#e0e8f0" stroke-width="9"')+circ(60,74,7,'#402c08')+rect(57,76,6,14,'#402c08')),
 'owned':pic(90,26,rect(1,1,88,24,'#1a7a4a',8,'stroke="#fff" stroke-width="2"')+txt('もっている',45,18,13,'#fff',None)),'riding':pic(90,26,rect(1,1,88,24,'#c86a1a',8,'stroke="#fff" stroke-width="2"')+txt('のっている',45,18,13,'#fff',None)),'cleared':pic(90,26,rect(1,1,88,24,'#c8901a',8,'stroke="#fff" stroke-width="2"')+txt('クリア!',45,18,14,'#fff',None))}
for i,t in enumerate(['攻撃','集まれ','守れ','ねらえ']):FX[f'o{i+1}']=pic(70,20,rect(1,1,68,18,'#0c1c40',7,'stroke="#8ad8ff" stroke-width="1.5" fill-opacity=".8"')+txt('命令 '+t,35,14,11,'#fff',None))
for c in '0123456789/':FX['d'+c]=pic(14,20,txt(c,7,17,18,'#fff','#06102a',ow=3))
# 運転席: まどわく・計器と、ガラスのひび
WIN='M82,38 Q240,16 398,38 L448,244 Q360,262 326,286 Q240,270 154,286 Q120,262 32,244 Z'
FX['cockpit']=pic(480,360,'<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2136"/><stop offset=".5" stop-color="#2f3856"/><stop offset=".78" stop-color="#242c46"/><stop offset="1" stop-color="#0c1020"/></linearGradient><linearGradient id="g" x1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe0ff" stop-opacity=".2"/><stop offset=".3" stop-color="#bfe0ff" stop-opacity="0"/></linearGradient></defs>'
 +path(WIN,'url(#g)')+path('M0,0 H480 V360 H0 Z '+WIN,'url(#f)','fill-rule="evenodd"')+path(WIN,'none','stroke="#0a0e1c" stroke-width="5"')+path(WIN,'none','stroke="#6c7ba6" stroke-width="1.6"')
 +''.join(poly(f'{240+s*70},27 {240+s*78},27 {240+s*166},262 {240+s*156},266','#2a3350','stroke="#6c7ba6" stroke-width="1" fill-opacity=".92"')+line(240+s*224,262,240+s*140,282,'#5ac8ff',2)+circ(240+s*51,306,9,'#0b1a26','stroke="#5a6a94" stroke-width="2"')+line(240+s*51,306,240+s*51+4,299,'#ff8a4a',1.6) for s in(-1,1))
 +path('M0,250 Q110,268 154,290 Q240,274 326,290 Q370,268 480,250','none','stroke="#7c8cba" stroke-width="2"')+''.join(rect(204+i*6,300,4,3,['#5ac8ff','#3a5a80','#3a5a80','#ffb04a'][i%4]) for i in range(12)))
def crack(x,y,R,n,seed):
  g=random.Random(seed);o=''
  for i in range(n):
    a=i/n*6.283+g.random()*.4;l=R*(.5+g.random()*.7);d=f'M{x},{y}'
    for j in(1,2,3):
      b=a+(g.random()-.5)*.5;d+=f' L{x+math.cos(b)*l*j/3:.1f},{y+math.sin(b)*l*j/3:.1f}'
    o+=path(d,'none','stroke="#10182c" stroke-opacity=".4" stroke-width="2.4"')+path(d,'none','stroke="#eef6ff" stroke-opacity=".85" stroke-width="1"')
  return o+poly(' '.join(f'{x+math.cos(i/n*6.283)*R*.28:.1f},{y+math.sin(i/n*6.283)*R*.28:.1f}' for i in range(n)),'none','stroke="#eef6ff" stroke-opacity=".5" stroke-width="1"')
for i,c in enumerate([(118,90,58,8,1),(350,120,70,9,2),(190,215,66,9,5)]):FX[f'crack{i+1}']=pic(480,360,rect(0,0,480,360,'#fff',0,'fill-opacity="0"')+crack(*c)+(crack(270,60,40,7,9) if i==2 else ''))
art=dict(FX)
for k in PM:
  if isinstance(PM[k],list) and len(PM[k])==4:art[k]=ph(k)
BM=[max(PM[f'bossm{i+1}'],150) for i in range(20)];BS=[PM[f'bossm{i+1}']/165 for i in range(20)] # 1ドットが何メートルか
avg=['#%02x%02x%02x'%tuple(int(v*.22) for v in PM[f'avg{i+1}']) for i in range(20)]
bn={'title':card([('銀河大艦隊',56,'#FFD84A'),('スクラッチ版',16,'#CFE8FF'),('スペースキーで スタート',20)]),
 'win':card([('勝利！',60,'#FFE060'),('コインを手に入れた',17),('スペースキーで 基地へ',15)]),'lose':card([('負けてしまった…',42,'#8AB8FF'),('コインはもらえる。強くして もう一度！',16),('スペースキーで 基地へ',15)]),'end':card([('戦い終わり',48,'#FFE060'),('スペースキーで 基地へ',15)]),
 'all':card([('全ステージクリア！',42,'#FFE060'),('銀河に平和がもどった',20),('スペースキーで 基地へ',15)]),
 'boss':card([('WARNING',44,'#FF5A4A'),('ボスがあらわれた！',22),('紫の水晶をぜんぶこわせ',16,'#E0B0FF')]),'open':card([('まもりが消えた！',34,'#7AFFFF'),('本体をねらえ！',22)]),'wave':card([('敵の援軍が来た！',28,'#FF8A6A')]),'help':card([('援軍がワープしてきた！',26,'#7AFFB0')]),'can':card([('銀河砲 発射！',34,'#7AFFFF')]),'dead':card([('船がこわれた…',30,'#FF8A6A'),('予備の船で すぐもどる',16)]),'go':card([('出撃！',46,'#7AFFFF')]),
 'howto':card([('そうじゅう',20,'#FFD84A'),('マウス・矢印: 向き　クリック・J: 撃つ　E: ミサイル（ロボは剣）',12),('W S: 速さ　A D: 横　スペース: 加速　F: ロボットに変身',12),('R: 銀河砲　T: 援軍　Z: オート操縦　V: 運転席の視点',12),('艦隊への命令 1: 攻撃　2: 集まれ　3: 守れ　4: ねらえ　Q: 基地へ',12),('スペースキーで 出撃！',18,'#7AFFFF')],430,'#081430')}
bn={k:(v if k not in('wave','help','can','dead') else v) for k,v in bn.items()}
R_=random.Random(3)
def uni():
  z=R_.uniform(-1,1);a=R_.uniform(0,6.283);q=math.sqrt(1-z*z);return (round(q*math.cos(a),3),round(z,3),round(q*math.sin(a),3))
US=[uni() for _ in range(56)]
V={'状態':'title','ページ':1,'ステージ':1,'進んだ':0,'コイン':0,'合計コイン':0,'船':1,'見る船':1,'見る味方':1,'見る強化':1,'終わらない記録':0,'終わらない':0,'知らせ':'','知らせ時間':0,'こま':0,'世界':1,'しゅるい':'kill',
 '自X':0,'自Y':0,'自Z':0,'自速':0,'横速':0,'自HP':100,'自最大':100,'向き':0,'仰ぎ':0,'照X':0,'照Y':0,'加速':100,'加速中':0,'ゲージ':0,'ミサイル':4,'援軍待ち':0,'予備':3,'無敵':0,'ロボ':0,'変身中':0,'痛い':0,'死んだ':0,'剣ふり':0,'自光線':0,'狙X':0,'狙Y':0,'狙Z':0,'ロック':0,'命令':1,'オート':0,'マウス操作':1,
 's向':0,'c向':1,'s仰':0,'c仰':1,'目X':0,'目Y':0,'目Z':0,'前X':0,'前Y':0,'前Z':1,
 'ボス':0,'ボスR':0,'ボス時':0,'水晶数':0,'ビ時':0,'ビX':0,'ビY':0,'ビZ':1,'ビ二':0,'砲時':0,'基地最大':0,'塔数':0,'敵のこり':0,'味方のこり':0,'残り合計':0,'出番':1,'波':1,'戦い時間':0,'終わり':0,'勝った':0,'撃破':0,'戦いコイン':0,'集める':0,'穴X':0,'穴Y':0,'穴Z':0,'穴時':0,'敵倍':1,'敵威倍':1,'艦倍':1,'仮':0,'守り':0,'視点':0,'応援':0,'時止め':0}
N100=lambda f:[f(i) for i in range(100)]
OF='機X 機Y 機Z 機VX 機VY 機VZ 機HP 機最大 機型 機的 機間 機逃 機のろ 機もえ 機もえ威 機威 機現 機幅 機距 機金'.split()
L={'強化':[0]*7,'持ち船':[1]+[0]*99,'艦隊':[{'fighter':30,'frigate':5,'cruiser':2,'battle':1}.get(f[0],0) for f in FLEET],'残り艦隊':[],'技':[0]*len(WZ),'敵番':[],'味方番':[],'基地':[],
 '強化名':[u[0] for u in UP],'強化説明':[u[1] for u in UP],'強化最大':[u[2] for u in UP],'強化ねだん':[cost(l) for l in range(20)],
 '船名':[s['n'] for s in SHIPS],'船説明':[s['t'] for s in SHIPS],'船ねだん':[s['p'] for s in SHIPS],'船体力':[s['hp'] for s in SHIPS],'船速さ':[r2(s['sp']) for s in SHIPS],'船旋':[r2(s['tr']) for s in SHIPS],'船格':[r2(s['rk']) for s in SHIPS],'船数':[w[0] for w in SW],'船間':[w[1] for w in SW],'船威':[w[2] for w in SW],'船弾速':[w[3] for w in SW],'船太さ':[r2(w[4]) for w in SW],'船散':[r2(w[5]*57.3) for w in SW],
 '船色':[hx(s['c'][2]) for s in SHIPS],'船技':[w[6][k] for w in SW for k in WZ],'船火力':[round(s['w']['d']*(s['w']['n']+wz(s)['環']+wz(s)['副'])/s['w']['cd']) for s in SHIPS],
 '味方説明':[f[1] for f in FLEET],'味方ねだん':[f[2] for f in FLEET],'味方数':[f[3] for f in FLEET],'味方最大':[f[4] for f in FLEET],
 '型名':T(lambda t:t['n']),'型え':TK,'型長':T(lambda t:t['L']),'型縮':[round(TY[k]['L']/(PX(k)/2)*(2.1 if TY[k].get('small') else 1.35 if TY[k]['L']<100 else 1.1),3) for k in TK],'型HP':T(lambda t:r2(t['hp'])),'型速':T(lambda t:t['v']),'型旋':T(lambda t:t['tr']),'型間':T(lambda t:min(60,max(6,round(t['cd']*30)))),'型威':[r2(DPS(TY[k])*(min(60,max(6,round(TY[k]['cd']*30)))/(TY[k]['cd']*30) if not TY[k].get('ram') else 1)) for k in TK],'型弾速':T(lambda t:t['bv']),'型射程':T(lambda t:max(t['rg'],60)),
 '型コイン':T(lambda t:t.get('coin',0)),'型小':T(lambda t:t.get('small',0)),'型働':[role(k) for k in TK],'型大':T(lambda t:'小型機' if t.get('small') else '中型艦' if t['L']<100 else '大型艦'),
 'ステージ名':[s[0] for s in STG],'ステージ種':[s[1] for s in STG],'ステージ目標':[MN[s[1]] for s in STG],'段の敵':STR,'段コイン':SCO,'段の塔':NT,
 'ボス名':[b['n'] for b in BOSS],'ボスHP':[round(b['hp']*.9**max(0,i-12)) for i,b in enumerate(BOSS)],'ボス大':[round(m) for m in BM],'ボス縮':[round(x,3) for x in BS],'ボス技':[b.get('x','-') for b in BOSS],'世界色':avg,'星X':[u[0] for u in US],'星Y':[u[1] for u in US],'星Z':[u[2] for u in US],
 'ちりX':[R_.randint(0,400) for _ in range(20)],'ちりY':[R_.randint(0,400) for _ in range(20)],'ちりZ':[R_.randint(0,400) for _ in range(20)]}
for n in OF+'弾X 弾Y 弾Z 弾VX 弾VY 弾VZ 弾時 弾種 弾威 弾的 弾数 効X 効Y 効Z 効え 効大 効時 効長 物X 物Y 物Z 物種 光X 光Y 光Z 光A 光B 光C 光時 光色 岩X 岩Y 岩Z 岩R 節X 節Y 節Z'.split():L[n]=[]
exec(open(H+'/space_code.py').read())
FLOW,LOGIC,DRAW=[re.sub(r'技\.(\w)',lambda m:f'技[{WI[m[1]]}]',re.sub(r'#(.+?)定数',lambda m:str(eval(m[1])),x)) for x in (FLOW,LOGIC,DRAW)]
def v0(s):return {k:0 for k in s.split()}
SPR=[dict(name='ゲーム',cos={'k':FX['shard']},src=FLOW,vars=v0(FLOWV)),dict(name='戦い',cos={'k':FX['spark']},src=LOGIC,vars=v0(LOGICV)),dict(name='画面',cos=art,src=DRAW,vars=v0(DRAWV),lists=['描奥','描X','描Y','描え','描大','描角','描傷'])]
songs=[('title',96,[57,0,64,0,69,0,67,64,65,0,60,0,64,62,60,0,57,0,64,0,72,0,71,67,69,0,0,0,0,0,0,0],[33,29,36,28],'triangle'),
 ('battle',152,[69,0,69,72,0,69,76,0,74,72,0,69,67,0,69,0,65,0,65,69,0,65,72,0,71,69,0,67,64,0,67,0],[33,33,29,28],'square'),('bosst',164,[57,57,0,58,57,0,64,63,57,57,0,58,60,0,58,0,57,57,0,58,57,0,67,65,64,0,63,0,58,0,57,0],[33,33,34,28],'sawtooth')]
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
SFX=[one('laser',(1500,0,.09,'square',.05,.35)),one('boom2',('n',0,.4,.3),(90,0,.35,'triangle',.25,.4)),one('warp',(180,0,.6,'sawtooth',.08,5),(270,.05,.5,'triangle',.12,4)),one('cannon',(70,0,1.4,'sawtooth',.2,2.5),('n',0,1.2,.16),(140,.1,1.2,'square',.07,2)),one('form',(300,0,.12,'square',.1,1.5),(450,.12,.12,'square',.1,1.5),(700,.24,.25,'square',.1,1.4)),one('sword',('n',0,.14,.2),(1400,0,.2,'sawtooth',.09,.3)),one('mis2',('n',0,.3,.12),(400,0,.3,'triangle',.14,2.2)),one('get',(900,0,.07,'triangle',.16),(1350,.07,.14,'triangle',.16)),one('warn',(620,0,.22,'square',.1,.7),(620,.3,.22,'square',.1,.7),(620,.6,.3,'square',.1,.7))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners=bn,backdrops={'space':pic(480,360,rect(0,0,480,360,'#04050d'))},mon=[('知らせ',4,44)],lmon=[('基地',8,46,250,274)],songs=songs,sfx=SFX,
 about='銀河大艦隊 スクラッチ版\n\nマウス・矢印 向きを変える　クリック・J 撃つ　E ミサイル（ロボットのとき 剣）\nW S 速く・おそく　A D 横へ　スペース 加速　F ロボットに変身\nR 銀河砲　T 援軍　1〜4 艦隊への命令　Z オート操縦　V 運転席から見る　Q 基地へもどる\n\n基地: 1〜6でページ、← → ↑ ↓ でえらぶ、スペースで決定\n\n改造のヒント\n・自分の船: リスト「船威」「船間」「船数」「船技」\n・味方と敵: リスト「型HP」「型威」「型速」\n・敵の出る順番: リスト「段の敵」（文字1つが敵1せき、| で次の波）\n・絵は、ブラウザ版の3Dモデルを写真にとったものです')
if __name__=='__main__':build(H+'/../space-fleet.sb3',GAME)
