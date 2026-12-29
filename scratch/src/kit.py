"""スクラッチのゲームを組み立てる共通の道具（絵・文字・音・曲・.sb3 への書き出し）"""
import ast,hashlib,io,json,math,os,random,struct,wave,zipfile
from array import array
import scratchc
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
def snd(put,name,b,gain=2.2):
  a=array('h',[int(max(-1,min(1,x*gain))*32000) for x in b]);o=io.BytesIO();w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes(a.tobytes());w.close()
  m=put(o.getvalue(),'wav');return {'name':name,'assetId':m,'dataFormat':'wav','format':'','rate':R,'sampleCount':len(a),'md5ext':m+'.wav'}
def seq(ns,gap,d,w,v):
  b=[]
  for i,n in enumerate(ns):tone(b,hz(n),i*gap,d,w,v)
  return b
def sfx(put):
  o=[]
  def one(n,*parts):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    o.append(snd(put,n,b))
  one('jump',(330,0,.16,'square',.1,2.2));one('acorn',(1175,0,.06,'square',.08),(1568,.06,.18,'square',.08));one('stomp',(220,0,.12,'square',.14,.4),('n',0,.06,.1));one('bump',(110,0,.08,'triangle',.25,.7))
  one('brk',('n',0,.25,.25),(140,0,.15,'square',.1,.5));one('hurt',(500,0,.35,'square',.12,.3));one('fire',(900,0,.08,'square',.06,.4),('n',0,.05,.06));one('spring',(200,0,.3,'triangle',.25,4));one('boss',(90,0,.4,'sawtooth',.18,.6),('n',0,.3,.15))
  for n,a in {'power':([60,64,67,72,76,79,84],.05,.09,'square',.08),'appear':([67,71,74,79],.06,.1,'triangle',.15),'oneup':([76,79,88,84,86,91],.08,.1,'square',.08),'check':([72,76,79,84],.09,.18,'triangle',.18),'die':([71,70,69,68,62,58,55],.11,.12,'square',.1),'clear':([60,64,67,72,67,72,76,79,84],.12,.2,'square',.09)}.items():o.append(snd(put,n,seq(*a)))
  b=[]
  for k in range(4):tone(b,hz(84),k*.45,1.2,'sine',.25);tone(b,hz(91),k*.45,1,'sine',.1)
  o.append(snd(put,'bell',b,1.5))
  return o

def tune(put,name,bpm,mel,ch,wv='square'):
  """メロディ（8分音符の番号 0=休み）と、小節ごとの低い音から、くり返せる曲を作る"""
  e=60/bpm/2;n=len(mel);N=int(e*n*R);b=[0.]*N;per=max(1,n//len(ch))
  for i in range(n):
    if mel[i]:tone(b,hz(mel[i]),i*e,e*1.6,wv,.075 if wv!='triangle' else .13)
    r=ch[min(len(ch)-1,i//per)]
    if i%2==0:tone(b,hz(r+(0 if i%4==0 else 7)),i*e,e*1.5,'triangle',.13)
    else:tone(b,hz(r+24+(7 if i%4==3 else 0)),i*e,e*.8,'triangle',.045)
    if i%4==2:noise(b,i*e,.05,.03)
  for i in range(N,len(b)):b[i-N]+=b[i]
  return snd(put,name,b[:N],1.6)
# ---- 絵（SVG）。1つの絵 = (中身, はば, 高さ, 中心X, 中心Y)
def pic(w,h,body,cx=None,cy=None):return (body,w,h,w/2 if cx is None else cx,h/2 if cy is None else cy)
def rect(x,y,w,h,c,r=0,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
def circ(x,y,r,c,e=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
def elli(x,y,a,b,c,e=''):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
def poly(p,c,e=''):return f'<polygon points="{p}" fill="{c}" {e}/>'
def line(x1,y1,x2,y2,c,w=2):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def path(d,c='none',e=''):return f'<path d="{d}" fill="{c}" {e}/>'
F='font-family="Hiragino Maru Gothic ProN, Hiragino Sans, Yu Gothic, Meiryo, sans-serif" font-weight="bold"'
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
def txt(s,x,y,z,c='#fff',o='#20222a',a='middle',ow=None):
  k=f'font-size="{z}" x="{x}" y="{y}" text-anchor="{a}"';s=esc(s)
  return (f'<text {F} {k} fill="none" stroke="{o}" stroke-width="{ow or z*.16}" stroke-linejoin="round">{s}</text>' if o else '')+f'<text {F} {k} fill="{c}">{s}</text>'
def card(lines,w=440,bg=None,pad=8,edge=None):
  """何行かの文字を1まいの絵にする。lines=[(文字,大きさ,色)]"""
  h=sum(l[1]*1.45 for l in lines)+pad*2;y=pad;b=rect(1.5,1.5,w-3,h-3,bg,12,f'stroke="{edge or "#ffffff"}" stroke-width="2.5"') if bg else ''
  for l in lines:
    y+=l[1]*1.45;z=l[1];ww=sum(1 if ord(q)>255 else .58 for q in str(l[0]))*z
    if ww>w-14:z=z*(w-14)/ww
    b+=txt(l[0],w/2,y-l[1]*.38,z,l[2] if len(l)>2 else '#fff',None if bg and len(l)>3 else '#20222a')
  return pic(w,h,b)
def grad(top,mid,bot='#ffffff',hz_=.5,body='',ground=None):
  """背景: 空のグラデーション + 地面"""
  return pic(480,360,f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="{hz_}" stop-color="{mid}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'+rect(0,0,480,360,'url(#g)')+(rect(0,360*hz_,480,360*(1-hz_),ground) if ground else '')+body)
class Alias(ast.NodeTransformer):
  def __init__(s,m):s.m=m
  def visit_Name(s,n):n.id=s.m.get(n.id,n.id);return n
MUSIC="""
@flag
def 音のかかり():
    '「効果音」リストにたまった音を鳴らす。「曲変更」が1なら曲をかえる'
    hide()
    empty(効果音)
    while True:
        音を鳴らす()

@warp
def 音を鳴らす():
    if 曲変更==1:
        曲変更=0
        stop_all_sounds()
        broadcast('曲を流す')
    while count(効果音)>0:
        sound(効果音[1])
        remove(効果音,1)

@receive('曲を流す')
def 曲を流す():
    while not 曲=='':
        sound_wait(曲)
"""
BANNER="""
@flag
def 文字を出す():
    '「表示」に入っている名前のコスチュームを出す'
    size(100)
    while True:
        if 表示=='' or 表示時間<=0:
            hide()
        else:
            goto(0,表示Y)
            costume(表示)
            show()
            layer('front')

@receive('フレーム')
def へらす():
    表示時間-=1/30
"""
BVARS={'曲':'','曲変更':0,'表示':'','表示時間':0,'表示Y':60}
def build(out,g):
  """g: vars / lists / sprites / backdrops / songs / mon / lmon / about"""
  files={}
  def put(d,ext):m=hashlib.md5(d).hexdigest();files[f'{m}.{ext}']=d;return m
  def cos(name,p):
    if isinstance(p[0],bytes): # 写真（PNG、2倍の細かさ）= (データ, 中心X, 中心Y)
      e='jpg' if p[0][:2]==b'\xff\xd8' else 'png';m=put(p[0],e);return {'name':name,'bitmapResolution':2,'dataFormat':e,'assetId':m,'md5ext':m+'.'+e,'rotationCenterX':p[1]*2,'rotationCenterY':p[2]*2}
    b,w,h,cx,cy=p;s=f'<svg version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'.encode();m=put(s,'svg')
    return {'name':name,'bitmapResolution':1,'dataFormat':'svg','assetId':m,'md5ext':m+'.svg','rotationCenterX':cx,'rotationCenterY':cy}
  V=dict(BVARS,**g['vars']);L=dict({'効果音':[]},**g['lists']);msgs=set();ts=[]
  SP=g['sprites']+[dict(name='バナー',cos=g['banners'],src=BANNER),dict(name='音楽',cos={'音':pic(20,20,circ(10,10,8,'#5a8ae0'))},src=MUSIC)]
  for i,sp in enumerate(SP):
    src=sp['src']+'\n'.join(g.get('shared',{})[n] for n in sp.get('shared',[]));t=ast.parse(src)
    if sp.get('alias'):t=Alias(sp['alias']).visit(t)
    v=sp.get('vars',{});c=scratchc.C(sp['name'],set(V),set(L),set(v),set(sp.get('lists',[])),msgs);c.compile(t)
    cs=[cos(k,p) for k,p in sp['cos'].items()];assert len(set(x['name'] for x in cs))==len(cs)
    ts.append({'isStage':False,'name':sp['name'],'variables':{f'v_{sp["name"]}_{k}':[k,q] for k,q in v.items()},'lists':{f'l_{sp["name"]}_{k}':[k,[]] for k in sp.get('lists',[])},'broadcasts':{},'blocks':c.b,'comments':c.comments,'currentCostume':0,'costumes':cs,
     'sounds':(sfx(put)+[f(put) for f in g.get('sfx',[])]+[tune(put,*s) for s in g['songs']]) if sp['name']=='音楽' else [f(put) for f in sp.get('snd',[])],'volume':100,'layerOrder':i+1,'visible':False,'x':0,'y':0,'size':100,'direction':90,'draggable':False,'rotationStyle':'all around'})
    if sp['name']=='音楽':
      n=[x['name'] for x in ts[-1]['sounds']];assert len(set(n))==len(n),'同じ名前の音'
  st={'isStage':True,'name':'Stage','variables':{f'g_{k}':[k,q] for k,q in V.items()},'lists':{f'gl_{k}':[k,list(q)] for k,q in L.items()},'broadcasts':{'m_'+m:m for m in sorted(msgs)},'blocks':{},'comments':{'about':{'blockId':None,'x':40,'y':40,'width':440,'height':320,'minimized':False,'text':g['about']}},
    'currentCostume':0,'costumes':[cos(k,p) for k,p in g['backdrops'].items()],'sounds':[],'volume':100,'layerOrder':0,'tempo':60,'videoTransparency':50,'videoState':'off','textToSpeechLanguage':g.get('tts')}
  mon=[{'id':'g_'+n,'mode':'default','opcode':'data_variable','params':{'VARIABLE':n},'spriteName':None,'value':V[n],'width':0,'height':0,'x':x,'y':y,'visible':False,'sliderMin':0,'sliderMax':100,'isDiscrete':True} for n,x,y in g.get('mon',[])]
  mon+=[{'id':'gl_'+n,'mode':'list','opcode':'data_listcontents','params':{'LIST':n},'spriteName':None,'value':[],'width':w,'height':h,'x':x,'y':y,'visible':False} for n,x,y,w,h in g.get('lmon',[])]
  p=json.dumps({'targets':[st]+ts,'monitors':mon,'extensions':g.get('ext',['pen']),'meta':{'semver':'3.0.0','vm':'5.0.300','agent':''}},ensure_ascii=False,separators=(',',':'))
  with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    def w(n,d):z.writestr(zipfile.ZipInfo(n,(2026,1,1,0,0,0)),d,zipfile.ZIP_DEFLATED)
    w('project.json',p)
    for n,d in sorted(files.items()):w(n,d)
  print(os.path.basename(out),'ブロック',sum(len(t['blocks']) for t in ts),'スクリプト',sum(b['topLevel'] for t in ts for b in t['blocks'].values()),'絵',sum(len(t['costumes']) for t in ts),os.path.getsize(out)//1024,'KB')
