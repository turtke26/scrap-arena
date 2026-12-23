"""一人称3Dゲームの共通エンジン。物はすべて「足もとが(x,y,z)で高さが○m」の1まい絵。
画面のX = 横のずれ×焦点÷奥行き、画面のY = 地平線 + (高さ-目の高さ)×焦点÷奥行き。遠い順にスタンプすれば3Dに見える。"""
from kit import *
def bb(w,h,body):
  """高さが必ず100ドットになる絵。中心は足もと"""
  k=100/h;return pic(round(w*k,1),100,f'<g transform="scale({k:.4f})">{body}</g>',round(w*k/2,1),100)
EV={'目X':0,'目Y':1.7,'目Z':0,'向き':0,'地平':0,'焦点':300,'背景':'day','地面色':'#6E8E4E','遠い色':'#9AB48A','草色':'#587A3C','明るさ':0,'草':'tuft'}
EL={'木X':[],'木Z':[],'木え':[],'木高さ':[],'木太さ':[],'山向き':[i*24+(i*7)%13 for i in range(15)],'山え':[f'mt{i%3+1}' for i in range(15)],'草X':[(i*37.3)%60 for i in range(44)],'草Z':[(i*23.7+i*i*3.1)%60 for i in range(44)]}
DV={'sin向き':0,'cos向き':1,'奥':0,'sx':0,'sy':0,'ばい':0,'数':0,'場所':0,'dx':0,'dz':0,'よこ':0,'x1':0,'y1':0,'z1':0,'z2':0,'x2':0,'y2':0,'割合':0,'色':'#ffffff'}
DL=['描X','描Y','描え','描ばい','描奥','描角']
DRAW='''
@warp
def カメラ():
    """空・遠くの山・地面・草を描く"""
    pen_clear()
    hide()
    sin向き=sin(向き)
    cos向き=cos(向き)
    empty(描X)
    empty(描Y)
    empty(描え)
    empty(描ばい)
    empty(描奥)
    empty(描角)
    point(90)
    effect('brightness',明るさ)
    数=1
    for i in range(count(山向き)):
        dx=(山向き[数]-向き+180)%360-180
        if abs(dx)<62 and abs(地平)<280:
            画面へ(sin(dx)/cos(dx)*焦点,地平-1)
            costume(山え[数])
            size(焦点/3)
            stamp()
        数+=1
    effect('brightness',0)
    画面へ(0,0)
    if 地平>-340:
        pen_color(地面色)
        pen_size((地平+345)*2)
        横線(地平-(地平+345))
        pen_color(遠い色)
        pen_size(9)
        横線(地平-4)
        pen_size(3)
        横線(地平-13)
    if 地平>-150:
        effect('brightness',明るさ)
        数=1
        for i in range(count(草X)):
            dx=(草X[数]-目X)%60-30
            dz=(草Z[数]-目Z)%60-30
            奥=dx*sin向き+dz*cos向き
            if 奥>2.5:
                画面へ((dx*cos向き-dz*sin向き)*焦点/奥,地平-目Y*焦点/奥)
                costume(草)
                size(0.35*焦点/奥)
                stamp()
            数+=1

@warp
def 横線(y):
    goto(-450,y)
    pen_down()
    goto(450,y)
    pen_up()

@warp
def 画面へ(x,y):
    """大きな透明の絵にかえてから動くと、画面の外にもはみ出せる"""
    size(100)
    costume('big')
    goto(x,y)

@warp
def 見せる(x,y,z,え,高さm,かたむき):
    """画面に入る物だけを、遠い順の列に入れておく"""
    dx=x-目X
    dz=z-目Z
    奥=dx*sin向き+dz*cos向き
    if 奥>0.8:
        ばい=焦点/奥
        sx=(dx*cos向き-dz*sin向き)*ばい
        if abs(sx)<260+高さm*ばい:
            sy=地平+(y-目Y)*ばい
            if sy<200 and sy+高さm*ばい>-190:
                場所=1
                while 描奥[場所]>奥:
                    場所+=1
                入れる(え,高さm*ばい,かたむき)

@warp
def 入れる(え,大きさ,かたむき):
    insert(描奥,場所,奥)
    insert(描X,場所,sx)
    insert(描Y,場所,sy)
    insert(描え,場所,え)
    insert(描ばい,場所,大きさ)
    insert(描角,場所,かたむき)

@warp
def 木を見せる():
    数=1
    for i in range(count(木X)):
        見せる(木X[数],0,木Z[数],木え[数],木高さ[数],90)
        数+=1

@warp
def 全部スタンプ():
    effect('brightness',明るさ)
    数=1
    for i in range(count(描え)):
        if 描ばい[数]>0:
            画面へ(描X[数],描Y[数])
            costume(描え[数])
            size(描ばい[数])
            point(描角[数])
            stamp()
        数+=1
    point(90)
    effect('brightness',0)

@warp
def 線3D(ax,ay,az,bx,by,bz,太さ):
    """3Dの線。目の後ろにある部分は切りとる"""
    x1=(ax-目X)*cos向き-(az-目Z)*sin向き
    z1=(ax-目X)*sin向き+(az-目Z)*cos向き
    x2=(bx-目X)*cos向き-(bz-目Z)*sin向き
    z2=(bx-目X)*sin向き+(bz-目Z)*cos向き
    y1=ay
    y2=by
    if z1>0.4 or z2>0.4:
        if z1<0.4:
            割合=(0.4-z1)/(z2-z1)
            x1+=(x2-x1)*割合
            y1+=(y2-y1)*割合
            z1=0.4
        if z2<0.4:
            割合=(0.4-z2)/(z1-z2)
            x2+=(x1-x2)*割合
            y2+=(y1-y2)*割合
            z2=0.4
        x1=x1*焦点/z1
        y1=地平+(y1-目Y)*焦点/z1
        x2=x2*焦点/z2
        y2=地平+(y2-目Y)*焦点/z2
        if (abs(x1)<450 or abs(x2)<450 or x1*x2<0) and (abs(y1)<340 or abs(y2)<340 or y1*y2<0):
            割合=太さ*焦点*2/(z1+z2)
            if 割合<1:
                割合=1
            if 割合>90:
                割合=90
            pen_size(割合)
            画面へ(x1,y1)
            pen_down()
            goto(x2,y2)
            pen_up()
'''
LOOK='''
@warp
def 見回す(はやさ):
    """マウスを動かした分だけ向きを変える。はしに寄せると回り続ける"""
    向き+=(mousex()-前のマウス)*0.3*300/焦点
    前のマウス=mousex()
    if mousex()>170:
        向き+=(mousex()-170)*0.06*300/焦点
    if mousex()<-170:
        向き+=(mousex()+170)*0.06*300/焦点
    if key('l'):
        向き+=はやさ*300/焦点
    if key('j'):
        向き-=はやさ*300/焦点
    向き=向き%360
    反動=反動*0.86
    地平=mousey()*(-1.25)*焦点/300+(見上げ+反動)*焦点/300
    if key('i'):
        見上げ-=6
    if key('k'):
        見上げ+=6
'''
def man(c,c2,hat,pose,skin='#F0C8A0',gun='#2a2a2e',extra='',w=70):
  """正面向きの人。pose: 1 2=歩く a=弓 g=銃 d=たおれた"""
  l=[(0,6),(6,0)][0 if pose!=2 else 1];o='stroke="#0007" stroke-width="1.6"'
  b=rect(24,92-l[0]-26,9,28,c2,3,o)+rect(37,92-l[1]-26,9,28,c2,3,o)+rect(22,90-l[0],12,7,'#2a2420',3)+rect(36,90-l[1],12,7,'#2a2420',3)
  b+=rect(20,34,30,36,c,8,o)+rect(20,62,30,5,'#0004')
  if pose=='g':b+=path('M20,40 L30,50 M50,40 L38,50','none',f'stroke="{c}" stroke-width="8" stroke-linecap="round"')+circ(31,51,4,skin)+circ(39,51,4,skin)+rect(31,40,8,15,gun,2)+circ(35,45,3.5,'#000')
  elif pose=='a':b+=path('M20,40 L10,48 M50,40 L36,46','none',f'stroke="{c}" stroke-width="8" stroke-linecap="round"')+path('M10,18 Q-3,48 10,78','none','stroke="#6A3A1A" stroke-width="4"')+path('M10,18 L34,47 L10,78','none','stroke="#fff" stroke-width="1"')+line(4,48,34,47,'#D8C8A0',2)+circ(10,48,4,skin)+circ(35,46,4,skin)
  else:b+=rect(12,38,9,26,c,4,o)+rect(49,38,9,26,c,4,o)+circ(16,66,4.5,skin)+circ(53,66,4.5,skin)+(rect(51,40,6,34,gun,2) if gun else '')
  b+=circ(35,21,12.5,skin,o)+circ(31,22,1.7,'#222')+circ(39,22,1.7,'#222')+hat+extra
  if pose=='d':return pic(100,100,f'<g transform="translate(0,80) rotate(-90 0 0) translate(-10,0) scale(.9)">{b}</g>',50,96)
  return bb(w,99,b)
helm=lambda c:path('M21,20 Q22,5 35,5 Q48,5 49,20 z',c,'stroke="#0007" stroke-width="1.6"')+rect(19,17,32,4,c,2,'stroke="#0005"')
hood=lambda c:path('M20,28 Q18,4 35,4 Q52,4 50,28 Q46,12 35,12 Q24,12 20,28z',c,'stroke="#0007" stroke-width="1.6"')
def tree(k,c='#4E7A34'):
  d='#0002';tr='<g>'+rect(43,60,14,40,'#6A4A2A',3)
  if k=='pine':return bb(100,100,rect(45,80,10,20,'#5A3E24')+poly('50,2 72,36 60,34 82,62 66,60 92,88 8,88 34,60 18,62 40,34 28,36',c,'stroke="#0004"')+poly('50,2 72,36 60,34 82,62 66,60 92,88 50,88',d))
  if k=='snow':return bb(100,100,rect(45,80,10,20,'#5A3E24')+poly('50,2 72,36 60,34 82,62 66,60 92,88 8,88 34,60 18,62 40,34 28,36','#3A6A5A')+poly('50,2 72,36 60,30 50,34 38,30 28,36','#fff')+poly('60,40 82,62 66,58 50,62 34,58 18,62 40,40','#fff')+poly('66,68 92,88 70,83 50,88 30,83 8,88 34,68','#fff'))
  if k=='cactus':return bb(60,100,rect(22,6,16,94,'#4E8A4A',8,'stroke="#0004"')+path('M22,60 H10 V34 M38,50 H50 V24','none','stroke="#4E8A4A" stroke-width="10" stroke-linecap="round"'))
  if k=='dead':return bb(80,100,path('M40,100 V40 M40,62 L18,34 M40,52 L62,22 M40,40 L32,10 M28,46 L10,44 M52,36 L70,38','none','stroke="#4A4038" stroke-width="7" stroke-linecap="round"'))
  return bb(100,100,rect(44,58,12,42,'#6A4A2A',3)+circ(50,34,32,c,'stroke="#0004"')+circ(26,46,19,c)+circ(74,46,19,c)+circ(40,24,12,'#fff2')+elli(56,56,30,10,d))
ART={'big':pic(480,360,rect(0,0,480,360,'#fff',0,'fill-opacity="0.01"')),
 'mt1':pic(260,70,poly('0,70 60,18 92,42 140,2 190,40 214,26 260,70','#6A7F8E','fill-opacity=".8"'),130,70),'mt2':pic(300,46,path('M0,46 Q50,4 110,26 T210,16 T300,46z','#7A9084','fill-opacity=".8"'),150,46),'mt3':pic(220,60,poly('0,60 40,30 80,8 120,34 160,14 220,60','#74858E','fill-opacity=".8"'),110,60),
 'tuft':bb(100,100,path('M20,100 L10,40 M35,100 L36,10 M50,100 L56,34 M65,100 L74,14 M80,100 L92,48','none','stroke="#5E8A3E" stroke-width="9" stroke-linecap="round"')),'stone':bb(140,100,poly('6,98 20,40 60,14 110,30 134,98','#8A8680','stroke="#0005" stroke-width="3"')+poly('60,14 74,60 134,98 110,30','#0002')),
 'crys':bb(100,100,poly('30,100 18,40 34,8 48,42 46,100','#6AE0FF')+poly('52,100 54,50 70,24 84,56 78,100','#B08AFF')+poly('34,8 36,60 46,100 48,42','#fff5')),
 'oak':tree('oak'),'oak2':tree('oak','#C8702A'),'oak3':tree('oak','#6E8A2E'),'pine':tree('pine','#2E5A34'),'snowp':tree('snow'),'cactus':tree('cactus'),'dead':tree('dead'),
 'wall':bb(200,100,rect(0,0,200,100,'#A89C88',4,'stroke="#0006" stroke-width="3"')+''.join(line(0,y,200,y,'#7A7060',2) for y in(25,50,75))+''.join(line(x+(20 if y%2 else 0),y*25,x+(20 if y%2 else 0),y*25+25,'#7A7060',2) for y in range(4) for x in range(20,200,40))),
 'keep':bb(60,100,rect(4,14,52,86,'#8E8878',0,'stroke="#0006" stroke-width="2"')+''.join(rect(x,4,10,12,'#8E8878',0,'stroke="#0006"') for x in(3,18,33,47))+rect(24,30,10,16,'#2a2a30',5)+rect(22,72,16,28,'#3a2a20',8)),
 'pillar':bb(60,100,path('M6,0 H54 Q38,30 40,50 Q38,74 58,100 H2 Q22,74 20,50 Q22,30 6,0z','#5A5048','stroke="#0007" stroke-width="2"')+path('M34,0 Q28,40 34,100 H58 Q38,74 40,50 Q38,30 54,0z','#0003')),
 'boom':bb(100,100,circ(50,50,48,'#FF7A20','fill-opacity=".8"')+circ(50,54,34,'#FFC040')+circ(50,58,18,'#FFF6C0')),'smoke':bb(100,100,circ(36,60,30,'#666','fill-opacity=".45"')+circ(62,44,34,'#777','fill-opacity=".4"')),'hit':bb(100,100,poly('50,0 60,38 100,50 60,62 50,100 40,62 0,50 40,38','#FFE880')),'blood':bb(100,100,poly('50,0 60,38 100,50 60,62 50,100 40,62 0,50 40,38','#FF7050')),
 'cross':pic(40,40,line(20,3,20,14,'#fff')+line(20,26,20,37,'#fff')+line(3,20,14,20,'#fff')+line(26,20,37,20,'#fff')+circ(20,20,1.6,'#FF4040')),'hitx':pic(40,40,line(8,8,15,15,'#FF4040',3)+line(32,8,25,15,'#FF4040',3)+line(8,32,15,25,'#FF4040',3)+line(32,32,25,25,'#FF4040',3)),
 'scope':pic(960,720,f'<path fill-rule="evenodd" d="M0,0H960V720H0Z M480,200 a160,160 0 1,0 .1,0Z" fill="#050505"/>'+circ(480,360,160,'none','stroke="#222" stroke-width="5"')+line(320,360,640,360,'#000',1.4)+line(480,200,480,520,'#000',1.4)+circ(480,360,2.4,'#F22')),
 'red':pic(480,360,'<defs><radialGradient id="r"><stop offset=".55" stop-color="#F00" stop-opacity="0"/><stop offset="1" stop-color="#F00" stop-opacity=".6"/></radialGradient></defs>'+rect(0,0,480,360,'url(#r)'))}
def skies():
  st=''.join(circ((i*97)%480,(i*53)%200,(i%3)*.5+.6,'#fff') for i in range(60));sun=lambda x,y,c,r=22:circ(x,y,r*1.8,c,'fill-opacity=".25"')+circ(x,y,r,c)
  return {'day':grad('#4D85CC','#C3D3DA','#D8E4E8',.6,sun(380,60,'#FFF6D0')),'morning':grad('#6A94CC','#F0D6B6','#F8E4CC',.6,sun(90,130,'#FFD890')),'evening':grad('#3A4A7A','#F0A060','#F8C080',.6,sun(400,140,'#FFB060',28)),'cloudy':grad('#7A8690','#AEB6BA','#C0C6C8',.6,''.join(elli(60+i*90,50+i%2*40,70,18,'#fff','fill-opacity=".25"') for i in range(6))),'fog':grad('#A0A8AC','#BCC4C4','#C8CECE'),
   'moon':grad('#06091A','#1C2640','#26324E',.6,st+circ(360,70,20,'#F4F0D8')),'dark':grad('#030510','#10162A','#1A2238',.6,st),'sunset':grad('#2A3060','#FF8A4A','#FFB070',.6,sun(240,150,'#FFE090',30)),'dusk':grad('#1E2448','#C86A5A','#D8887A',.6,st),
   'cave':pic(480,360,rect(0,0,480,360,'#1A1418')+''.join(poly(f'{i*40-10},0 {i*40+30},0 {i*40+10},{60+(i*37)%110}','#2E262A') for i in range(13)))}
