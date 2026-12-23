#!/usr/bin/env python3
"""blocks.py（スクリプト）+ assets.json（絵・ステージ）→ ../donguri-jump.sb3"""
import ast,base64,hashlib,io,json,math,os,random,struct,sys,wave,zipfile
from array import array
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import scratchc,blocks as B
A=json.load(open(os.path.join(H,'assets.json'),encoding='utf-8'));IMG=A['img'];ST=A['stages'];files={}
def put(data,ext):
  m=hashlib.md5(data).hexdigest();files[f'{m}.{ext}']=data;return m
# ---- 絵
def costume(name,key):
  v=IMG[key];r=1 if key=='dark/dark' else 2;m=put(base64.b64decode(v['d'].split(',')[-1]),'png')
  return {'name':name,'bitmapResolution':r,'dataFormat':'png','assetId':m,'md5ext':m+'.png','rotationCenterX':v['cx'],'rotationCenterY':v['cy']}
def big():
  s=b'<svg version="1.1" width="480" height="360" viewBox="0 0 480 360" xmlns="http://www.w3.org/2000/svg"><rect width="480" height="360" fill="#fff" fill-opacity="0.01"/></svg>'
  m=put(s,'svg');return {'name':'big','dataFormat':'svg','assetId':m,'md5ext':m+'.svg','rotationCenterX':240,'rotationCenterY':180}
PRE={'T:':'tile/','B:':'boss/','E:':'en/','I:':'item/','S:':'shot/','Q:':'eshot/','P:':'pl/','N:':'ban/'}
def costumes(l):
  o=[]
  for c in l:
    if c=='big':o.append(big())
    elif c in PRE:o+=[costume(k[len(PRE[c]):],k) for k in IMG if k.startswith(PRE[c])]
    else:o.append(costume(c.split('/')[-1],c))
  return o
# ---- 音（ぜんぶ計算で作る）
R=22050;hz=lambda n:440*2**((n-69)/12);rng=random.Random(5)
def osc(w,p):
  p%=1
  return (1 if p<.5 else -1) if w=='square' else 4*abs(p-.5)-1 if w=='triangle' else 2*p-1 if w=='sawtooth' else math.sin(p*6.2832)
def tone(b,f,t,d,w='square',v=.15,slide=0):
  p=0.;n=int(d*R);s=int(t*R);need=s+n-len(b)
  if need>0:b.extend([0.]*need)
  k=6.2/n;step=(slide**(1/n)) if slide else 1
  for i in range(n):
    p+=f/R;f*=step;b[s+i]+=osc(w,p)*v*math.exp(-k*i)*min(1,i/40)
def noise(b,t,d,v):
  n=int(d*R);s=int(t*R);need=s+n-len(b)
  if need>0:b.extend([0.]*need)
  for i in range(n):b[s+i]+=rng.uniform(-1,1)*v*math.exp(-6*i/n)
def snd(name,b,gain=2.2):
  a=array('h',[int(max(-1,min(1,x*gain))*32000) for x in b]);o=io.BytesIO();w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes(a.tobytes());w.close()
  m=put(o.getvalue(),'wav');return {'name':name,'assetId':m,'dataFormat':'wav','format':'','rate':R,'sampleCount':len(a),'md5ext':m+'.wav'}
def seq(ns,gap,d,w,v):
  b=[]
  for i,n in enumerate(ns):tone(b,hz(n),i*gap,d,w,v)
  return b
def sounds():
  o=[]
  def one(n,*parts):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    o.append(snd(n,b))
  one('jump',(330,0,.16,'square',.1,2.2));one('acorn',(1175,0,.06,'square',.08),(1568,.06,.18,'square',.08));one('stomp',(220,0,.12,'square',.14,.4),('n',0,.06,.1));one('bump',(110,0,.08,'triangle',.25,.7))
  one('brk',('n',0,.25,.25),(140,0,.15,'square',.1,.5));one('hurt',(500,0,.35,'square',.12,.3));one('fire',(900,0,.08,'square',.06,.4),('n',0,.05,.06));one('spring',(200,0,.3,'triangle',.25,4));one('boss',(90,0,.4,'sawtooth',.18,.6),('n',0,.3,.15))
  for n,a in {'power':([60,64,67,72,76,79,84],.05,.09,'square',.08),'appear':([67,71,74,79],.06,.1,'triangle',.15),'oneup':([76,79,88,84,86,91],.08,.1,'square',.08),'check':([72,76,79,84],.09,.18,'triangle',.18),'die':([71,70,69,68,62,58,55],.11,.12,'square',.1),'clear':([60,64,67,72,67,72,76,79,84],.12,.2,'square',.09)}.items():o.append(snd(n,seq(*a)))
  b=[]
  for k in range(4):tone(b,hz(84),k*.45,1.2,'sine',.25);tone(b,hz(91),k*.45,1,'sine',.1)
  o.append(snd('bell',b,1.5))
  # 曲名はテーマ名とそろえる（beach だけ sea の曲）
  for name,S in A['songs'].items():
    e=60/S['bpm']/2;N=int(e*32*R);b=[0.]*N
    for i in range(32):
      if S['mel'][i]:tone(b,hz(S['mel'][i]),i*e,e*1.6,S['wave'],.075 if S['wave']!='triangle' else .13)
      r=S['ch'][i//8]
      if i%2==0:tone(b,hz(r+(0 if i%4==0 else 7)),i*e,e*1.5,'triangle',.13)
      else:tone(b,hz(r+24+(4 if S['bpm']>120 else 7)*(i%4==3)),i*e,e*.8,'triangle',.045)
      if i%4==2:noise(b,i*e,.05,.03)
    for i in range(N,len(b)):b[i-N]+=b[i] # 終わりの余いんを頭にまわしてつなぎ目を消す
    s=snd('bossbgm' if name=='boss' else name,b[:N],1.6);o.append(s)
    if name=='sea':o.append(dict(s,name='beach'))
  return o
# (同じ名前の音が2つあると先のほうが鳴るので、名前はかならず変える)
# ---- ステージのデータ
L={n:[] for n in B.G_LISTS}
for i,s in enumerate(ST):
  L['地形データ']+=s['rows'];L['ステージテーマ'].append(s['theme']);L['ステージ幅一覧'].append(len(s['rows'][0]));L['ボス部屋一覧'].append(s['bx'] if s['boss'] else 0)
  L['ステージ設定'].append(''.join(str(int(bool(s[k]))) for k in('water','low','ice','dark')))
  assert not s['boss'] or (s['be']-s['bx']==46 and s['boss']*4==i+1)
  P=[e for e in s['ents'] if e['t'] in('mplat','vplat')];E=[e for e in s['ents'] if e['t'] not in('mplat','vplat')]
  L['敵開始'].append(len(L['敵データ種類'])+1);L['敵の数'].append(len(E));L['足場開始'].append(len(L['足場データX'])+1);L['足場の数'].append(len(P))
  for e in E:L['敵データ種類'].append(e['t']);L['敵データX'].append(e['x']);L['敵データY'].append(e['y'])
  for e in P:
    assert (e.get('w') or 3)==3
    L['足場データX'].append(e['x']);L['足場データY'].append(e['y']);L['足場データ横'].append((e.get('dx') or 0) if e['t']=='mplat' else 0);L['足場データ縦'].append((e.get('dy') or 0) if e['t']=='vplat' else 0)
L['くじ']='berry berry ice ice bomb boom boom rabbit rabbit shield shield balloon magnet pepper feather stop thunder clock bag bag gem'.split()
L['ボスの型']='charge jump cast jump charge cast charge cast jump fly'.split();L['ボス体力一覧']=[6,6,6,8,8,8,8,10,10,12]
# ---- まとめ
msgs=set();targets=[]
class Alias(ast.NodeTransformer):
  def __init__(s,m):s.m=m
  def visit_Name(s,n):n.id=s.m.get(n.id,n.id);return n
def make(sp,layer):
  src='\n'.join(B.SHARED[n] for n in sp['shared']);src=sp['src']+src
  t=ast.parse(src);t=Alias(sp['alias']).visit(t) if sp['alias'] else t
  c=scratchc.C(sp['name'],set(B.G_VARS),set(B.G_LISTS),set(sp['vars']),set(sp.get('lists',[])),msgs)
  c.compile(t)
  return {'isStage':False,'name':sp['name'],'variables':{f'v_{sp["name"]}_{k}':[k,v] for k,v in sp['vars'].items()},'lists':{f'l_{sp["name"]}_{k}':[k,[]] for k in sp.get('lists',[])},'broadcasts':{},'blocks':c.b,'comments':c.comments,
    'currentCostume':0,'costumes':costumes(sp['costumes']),'sounds':sounds() if sp['name']=='音楽' else [],'volume':100,'layerOrder':layer,'visible':False,'x':0,'y':0,'size':100,'direction':90,'draggable':False,'rotationStyle':'left-right' if sp['name'] in('クルル','敵','ボス') else 'all around'}
for i,sp in enumerate(B.SPRITES):targets.append(make(sp,i+1))
stage={'isStage':True,'name':'Stage','variables':{f'g_{k}':[k,v] for k,v in B.G_VARS.items()},'lists':{f'gl_{k}':[k,v] for k,v in L.items()},'broadcasts':{'m_'+m:m for m in sorted(msgs)},'blocks':{},
  'comments':{'about':{'blockId':None,'x':40,'y':40,'width':420,'height':260,'minimized':False,'text':'どんぐりジャンプ大冒険 スクラッチ版\n\n← → いどう / スペース か ↑ ジャンプ / X ダッシュ・ぶき / Q やめる\n\n改造のヒント\n・高くとびたい: クルルの「たての動き」の -285 を -350 に\n・のこりをふやす: ゲームの「遊ぶ」の のこり を 99 に\n・ステージを変える: リスト「地形データ」の文字（1ステージ17行）をかえる\n・アイテムの力: アイテムの「アイテムの力」'}},
  'currentCostume':0,'costumes':[dict(costume(k[3:],k),rotationCenterX=480,rotationCenterY=360) for k in IMG if k.startswith('bg_')],'sounds':[],'volume':100,'layerOrder':0,'tempo':60,'videoTransparency':50,'videoState':'off','textToSpeechLanguage':None}
mon=[{'id':'g_'+n,'mode':'default','opcode':'data_variable','params':{'VARIABLE':n},'spriteName':None,'value':B.G_VARS[n],'width':0,'height':0,'x':x,'y':y,'visible':False,'sliderMin':0,'sliderMax':100,'isDiscrete':True} for n,x,y in B.MONITORS]
proj={'targets':[stage]+targets,'monitors':mon,'extensions':['pen'],'meta':{'semver':'3.0.0','vm':'5.0.300','agent':''}}
out=os.path.join(H,'..','donguri-jump.sb3')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  def w(n,d):z.writestr(zipfile.ZipInfo(n,(2026,1,1,0,0,0)),d,zipfile.ZIP_DEFLATED)
  w('project.json',json.dumps(proj,ensure_ascii=False,separators=(',',':')))
  for n,d in sorted(files.items()):w(n,d)
print('ブロック',sum(len(t['blocks']) for t in targets),'スクリプト',sum(1 for t in targets for b in t['blocks'].values() if b['topLevel']),'ファイル',len(files),'サイズ',os.path.getsize(out)//1024,'KB')
