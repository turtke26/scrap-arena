"""からくり城 大合戦 スクラッチ版。塔・かべ・兵を おいて、四方から来る 大軍から 城を守る。城は 巨大ロボに 変身する。
写真(castle-art.zip)は、ブラウザ版の 3D モデルを 48度 上から うつしたもの。建物24種・敵15種・40の合戦・強さ・ねだんも 同じデータ。"""
from common import *
import re
H=os.path.dirname(os.path.abspath(__file__))
M,PM,art=photos(H+'/castle-art.zip');RG=M['RG'];BK=M['BK'];BD=[M['BD'][k] for k in BK];UK=['yari','yumih','uma','nin','riki','kara'];UN=[M['UN'][k] for k in UK];EK=M['EKEY'];EN=[M['EN'][k] for k in EK];RB=M['RB'];UPS=M['UPS'];BO=M['BOSS']
from castle_code import FLOW,LOGIC,DRAW as DR,ALL
GOLD='#ffc84a';PAN='#241812';TXT='#fff6e6';RED='#e0523a';OFF='#9a8f80'
rn=random.Random(7);r3=lambda v:round(v,4)
GRD=[hx(r[1]) for r in RG];GR2=[hx(r[2]) for r in RG];LAVA=(4,7)
def ground(i):
  a,b=GRD[i],GR2[i]
  return pic(480,360,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(mix(a,b,.5),"#000000",.12)}"/><stop offset="1" stop-color="{mix(a,b,.35)}"/></linearGradient></defs>'+rect(0,0,480,360,'url(#g)'))
def spot(i):
  c=mix(GR2[i],GRD[i],.25);return pic(104,76,elli(52,38,50,35,c,'fill-opacity=".5"')+elli(44,34,34,22,GR2[i],'fill-opacity=".45"')+''.join(circ(rn.randint(20,84),rn.randint(16,60),rn.uniform(1,2.4),mix(GRD[i],'#ffffff',.25),'fill-opacity=".6"') for _ in range(9)),52,38)
RO=[mix(mix(GR2[i],'#8a6238',.62),'#000000',.1 if i not in(3,) else 0) for i in range(8)]
court=lambda i:pic(104,80,elli(52,40,51,38,mix(RO[i],GR2[i],.45))+elli(52,40,46,34,RO[i]),52,40)
def water(i):
  c='#ff6a20' if i in LAVA else '#a8dcf4' if i==3 else '#2f86c0';d=mix(c,'#ffffff',.35)
  return pic(104,78,rect(0,0,104,78,c)+line(14,24,40,24,d,3)+line(60,50,88,50,d,3)+line(24,64,38,64,d,2),52,39)
TI=['合戦','城ロボ','けんきゅう','図かん']
row=lambda c,s:pic(216,32,rect(1,1,214,30,c,8,f'fill-opacity=".92" stroke="{s}" stroke-width="1.6"'))
HELP=[('あそびかた',21),('敵の軍団が 赤い矢印の方から 来る。塔と かべを 建てて、城を 守ろう。',12),('下の札を えらんで（1〜9）、地面を クリックで 建てる（かべは おしたまま 続けて）',11.5),('Q かべ・塔・兵・たすけ を きりかえる　スペース 建てるのを やめる',12),('W A S D・矢印 画面を動かす　Z 近く　C 遠く（右上の地図も クリックできる）',11.5),('建物を クリック → U 強化　Y なおす　X 売る',13.5),('R 城が ロボに 変身（ゲージ100で）　E 矢の雨　T 騎馬隊　G 兵を集める',12),('ロボ：WASD 歩く　クリック こうげき　スペース ふみつけ　V オート',12),('N 次の軍団を すぐ呼ぶ　F 速さ　P 一時停止',13),('城を クリックして Uで、天守が 高くなって 強くなる。',12.5),('建物は 傷つくと かたむいて こわれる。けむりが 出たら なおそう。',12),('スペースで もどる',13)]
bt2=lambda t,c,ink:pic(43,17,rect(.8,.8,41.4,15.4,c,4,'stroke="#140c08" stroke-width="1.3"')+(txt(t,21.5,12.2,9.5,ink,None) if t else ''))
art.update({'big':pic(960,720,rect(0,0,960,720,'#fff',0,'fill-opacity="0.01"')),
 'title':card([('からくり城',46,GOLD),('大合戦',34,'#ffffff'),('スクラッチ版',12,'#fff'),('塔と かべと 兵で、四方から来る 大軍から 城を守れ！',14),('あぶなくなったら、城が 巨大ロボに 変身する。',14)],460),'obi':pic(440,46,rect(0,0,440,46,PAN,12,'fill-opacity=".62"')),'start':big('スペースキーで はじめる',20,GOLD,300),
 'help':pic(480,360,rect(0,0,480,360,'#4a3020')+rect(6,8,468,344,PAN,16,st(GOLD,3))+''.join(txt(t,240,40+i*27,z,GOLD if i==0 else TXT,None) for i,(t,z) in enumerate(HELP))),
 'pause':pic(300,150,rect(2,2,296,146,PAN,16,f'fill-opacity=".92" stroke="{GOLD}" stroke-width="3"')+txt('一時停止',150,48,26,GOLD,None)+txt('スペース か P　つづける',150,86,14,TXT,None)+txt('Q　やめて もどる',150,114,14,TXT,None)),
 'panel':pic(480,360,rect(0,0,480,28,PAN,0,'fill-opacity=".9"')+rect(0,28,240,332,PAN,0,'fill-opacity=".72"')+rect(240,28,240,332,PAN,0,'fill-opacity=".34"')),
 'stage':pic(230,150,elli(115,126,94,10,'#000','fill-opacity=".35"')),'row0':row('#4a3626','#7a6248'),'row1':row('#a8481e',GOLD),
 'bl':bt('← 前',100,22,'#fff4e0',12),'br':bt('次 →',100,22,'#fff4e0',12),'end0':bt('∞ 終わらない合戦（F）',200,20,OFF,11),'end1':bt('∞ 終わらない合戦（F）',200,20,GOLD,11),
 'bgo':bt('出陣！（スペース）',200,32,GOLD,15),'bbuy':bt('手に入れる（スペース）',190,28,GOLD,13),'bup':bt('強くする（スペース）',190,28,GOLD,13),'bbuy0':bt('両が たりない',190,28,OFF,13),'buse':bt('これを使う（スペース）',190,28,'#8fd0ff',13),
 'bnext':bt('次の合戦へ（スペース）',150,30,GOLD,12),'bagain':bt('もう一度（スペース）',150,30,GOLD,12.5),'bbase':bt('城に もどる（Q）',150,30,'#fff4e0',12.5),
 'star':pic(12,12,poly('6,0 7.8,4.2 12,4.6 8.8,7.5 9.8,12 6,9.6 2.2,12 3.2,7.5 0,4.6 4.2,4.2',GOLD,st('#4a2a00',.8))),
 'result':pic(420,290,rect(2,2,416,286,PAN,16,f'fill-opacity=".9" stroke="{GOLD}" stroke-width="3"')),
 'map':pic(82,82,rect(1,1,80,80,'#1c130c',4,'fill-opacity=".75" stroke="#a08a6a" stroke-width="1.2"')),
 'bar':pic(480,60,rect(0,0,480,60,PAN)),'info':pic(138,102,rect(1,1,136,100,PAN,8,f'fill-opacity=".88" stroke="{GOLD}" stroke-width="1.6"')),
 'ib0':pic(128,17,rect(1,1,126,15,OFF,4,'fill-opacity=".6"')),'ib1':pic(128,17,rect(1,1,126,15,'#a8481e',4,f'stroke="{GOLD}" stroke-width="1"')),
 'cd0':pic(38,38,rect(.8,.8,36.4,36.4,'#4a3626',5,'stroke="#7a6248" stroke-width="1.4"')),'cd1':pic(38,38,rect(.8,.8,36.4,36.4,'#a8481e',5,f'stroke="{GOLD}" stroke-width="2"')),
 'cm0':bt2('','#3a2c20',''),'cm1':bt2('','#8a5a1e',''),'kage':pic(104,72,elli(52,36,50,34,'#101410','fill-opacity=".3"')),
 'arrow':pic(34,30,poly('32,15 4,28 10,15 4,2','#ff5a3a',st('#2a0c08',2.5)),17,15),
 'aim1':pic(30,30,circ(15,15,10,'none','stroke="#ffe9a0" stroke-width="2"')+''.join(line(15+math.cos(a)*7,15+math.sin(a)*7,15+math.cos(a)*14,15+math.sin(a)*14,'#ffe9a0',2) for a in(0,1.571,3.142,4.712)))})
for i,n in enumerate(TI):
  for q,c,t in((0,'#4a3626','#d8c4a4'),(1,GOLD,'#2a1400')):art[f't{q}{i+1}']=pic(82,24,rect(1,1,80,22,c,7,'stroke="#140c08" stroke-width="1.5"')+txt(f'{i+1} {n}',41,16,11.5,t,None))
for i,n in enumerate(('かべ','塔','兵','たすけ')):
  art[f'g0{i+1}']=bt2(n,'#5a4430','#ead8b8');art[f'g1{i+1}']=bt2(n,GOLD,'#2a1400')
for i in range(8):art[f'gr{i+1}']=ground(i);art[f'p{i+1}']=spot(i);art[f'ct{i+1}']=court(i);art[f'wt{i+1}']=water(i)
cm=lambda k:r3(PM[k][4]*100)
DRAW=DR
for a,b in(('建比',cm('b1_0')),('城比',cm('k1_0')),('ロ比',cm('r1_00')),('木比',cm('t1')),('岩比',cm('o1'))):DRAW=re.sub(a,str(b),DRAW)
DRAW+=TEXT
# スプライトどうしで いっしょに使う変数は、使われ方から 自動で見つける
names=lambda s:{n.id for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Name)}
V={'状態':'title','こま':0,'選':1,'面':1,'域':1,'型':'stage','札':1,'城型':1,'金':0,'進み':0,'最高':0,'ねだん':0,'かせぎ':0,'新':0,'星':0,'品数':40,'新建':'','細い字':'0123456789:./-+%ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ','無限':0,'敵限':130,'兵限':60,'建限':150,'速さ':1}
V.update({k:0 for k in '終 勝 波 cx cz 変中 変入 ロx ロz ロ動 ロ振 ロ回 ロ向'.split()})
AS={k:set(assigned(s)) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))};US={k:names(s) for k,s in(('f',FLOW),('l',LOGIC),('d',DRAW))}
BT=lambda k,d=0:[b.get(k,d) for b in BD]
ET=lambda k,d=0:[e.get(k,d) for e in EN]
upc=lambda l:round(200*1.36**l/10)*10
def icon(i):
  w,h=PM[f'b{i+1}_0'][:2];return r3(min(33/w,30/h)*100)
L={'持ち':[1]+[0]*7,'選記':[1]*4,'星面':[0]*40,'強':[0]*8,'強最':[u[3] for u in UPS],'強名':[u[1] for u in UPS],'強文':[u[2] for u in UPS],'強値':[upc(l) for l in range(21)],
 '話名':M['SN'],'国名':[r[0] for r in RG],'字表':list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 'ロ名':[r['n'] for r in RB],'ロ文':[r['t'] for r in RB],'ロ値':[r['p'] for r in RB],'ロ力':[r['d'] for r in RB],'ロ待':[r['cd'] for r in RB],
 '建名':BT('n'),'建文':BT('t'),'建価':BT('c'),'建体':BT('hp'),'建初':BT('u'),'建力':BT('d'),'建間':BT('cd'),'建遠':BT('r'),'建人':[b['m'] for b in BD[15:21]],'札比':[icon(i) for i in range(24)],'組初':[1,4,16,22],'組数':[3,12,6,3],'天値段':[260,560,1100],
 '兵名':[u['n'] for u in UN],'兵体':[u['hp'] for u in UN],'兵力':[u['d'] for u in UN],'兵あい':[u['cd'] for u in UN],'兵早':[u['sp'] for u in UN],'兵大':[u['z'] for u in UN],'兵比':[cm(f'a{i+1}_00') for i in range(6)],
 '型名':ET('n'),'型命':ET('hp'),'型力':ET('d'),'型間':ET('cd'),'型速':ET('sp'),'型大':ET('z'),'型価':ET('v'),'型初':ET('u'),'型遠':ET('r'),'型鎧':ET('arm',1),'型飛':ET('fly'),'型比':[cm(f'e{i+1}_00') for i in range(15)],
 '王種':[EK.index(b[0])+1 for b in BO],'王名':[b[1] for b in BO],'王大':[b[2] for b in BO],'手下種':[1,2,3,14,13,7],
 '道色':[c for i in range(8) for c in(mix(RO[i],GR2[i],.45),RO[i])],'花色':['#ff6a6a','#6ad0ff','#ffe66a','#9aff80','#ff80ff','#ffffff'],
 '隣i':[1,-1,0,0,1,1,-1,-1],'隣j':[0,0,1,-1,1,-1,1,-1],'隣升':[1,-1,56,-56,57,-57,55,-55],
 '地種':[0]*1936,'地建':[0]*1936,'道次':[0]*1936,'道遠':[0]*1936,'新次':[0]*1936,'新遠':[0]*1936,'桶頭':[0]*512,'項升':[],'項次':[],'項遠':[],'道順':[0]*4,'道残':[0]*4,'候':[],'混':[],
 '升頭':[0]*3136,'頭':[0]*300,'次':[0]*645,
 '音名':['shot','heavy','boom','bigboom','hit','mis','slash','get','form','warn','warp','zap','ui','win','lose'],'音時':[0]*15}
for q in 'i j x z 種 段 命 最 待 向 光 的 考 速 費'.split():L['建'+q]=[0]*150
for q in '種 x y z f 高 王 大 S 命 最 攻 速 値 待 間 歩 動 振 光 遅 燃 燃力 痺 考 kx kz ox oz 的種 的 急 升 次'.split():L['敵'+q]=[0]*130
for q in '種 x z f 命 最 攻 速 間 歩 動 振 光 家 的 考 ax az 寿 荒'.split():L['兵'+q]=[0]*60
for p,qs in ALL.items():
  for q in qs.split():L[p+q]=[]
for a in 'fld':
  for b in 'fld':
    if a!=b:
      for n in AS[a]&US[b]:
        if n not in V and n not in BVARS and n not in AS[b]:V[n]=0
SH=[n for n in (AS['f']&AS['l']|AS['f']&AS['d']|AS['l']&AS['d']) if n not in V]
glyphs(art,[FLOW,LOGIC,DRAW],L)
loc=lambda src,**k:dict({n:0 for n in assigned(src) if n not in V and n not in BVARS},**k)
songs=[song('base',84,[69,0,71,0,72,0,71,69,64,0,65,0,64,0,0,0],[45,41,38,40],'triangle'),song('war',144,[69,0,69,71,72,0,71,69,65,0,64,65,69,0,64,0],[45,45,41,40],'square'),song('bossm',158,[74,0,74,75,74,0,70,0,67,0,69,70,69,0,62,0],[38,34,31,33],'square')]
dot=lambda c:{'k':pic(18,18,circ(9,9,8,c))}
SPR=[dict(name='お城',cos=dot(GOLD),src=FLOW,vars=loc(FLOW)),dict(name='合戦',cos=dot(RED),src=LOGIC,vars=loc(LOGIC,前鍵='')),dict(name='画面',cos=art,src=DRAW,vars=loc(DRAW))]
GAME=dict(vars=V,lists=L,sprites=SPR,banners={'x':pic(4,4,rect(0,0,4,4,'#fff',0,'fill-opacity="0.01"'))},backdrops={'大地':pic(480,360,rect(0,0,480,360,'#4a3020'))},mon=[],lmon=[],songs=songs,sfx=SFX,
 about='からくり城 大合戦 スクラッチ版\n\n塔・かべ・兵を おいて、四方から来る 大軍から 城を守る ゲーム。40の合戦、建物24種、敵15種、大将8人、城が 変身する 巨大ロボ8種、終わらない合戦。\n\n下の札と 地面を クリックして 建てる　Q しゅるい　WASD 画面を動かす　Z C 近く・遠く\nU 強化　Y なおす　X 売る　R 変身　E 矢の雨　T 騎馬隊　G 兵を集める　N 次の軍団　F 速さ　P 一時停止\n基地: 矢印とスペース　1〜4 画面　C あいことば　H あそびかた')
if __name__=='__main__':
  build(H+'/../castle-battle.sb3',GAME)
