"""3Dのゲームを スクラッチにする時の 共通の部品（文字・ボタン・曲・効果音・写真）"""
from kit import *
INK='#20222a'
st=lambda c=INK,w=2.5:f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'
big=lambda t,z,c,w=440:pic(w,z*1.6,txt(t,w/2,z*1.15,z,c,INK,ow=z*.22))
bt=lambda t,w,h,c='#ffd23f',z=14,y=0:pic(w,h+4,rect(1.5,4,w-3,h-2,INK,5)+rect(1.5,1.5,w-3,h-4,c,5,st())+txt(t,w/2,h/2+z*.33-1+y,z,INK,None))
hx=lambda n:'#%06x'%n
def mix(a,b,t):return '#%02x%02x%02x'%tuple(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
def photos(path):
  Z=zipfile.ZipFile(path);M=json.loads(Z.read('meta.json'));return M,M['pics'],{k:(Z.read(k+'.png'),x[2],x[3]) for k,x in M['pics'].items()}
def strs(src):return ''.join(n.value for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Constant) and isinstance(n.value,str))
def glyphs(art,srcs,L):
  CH=set('0123456789:.+-/×→？！。、・ABCDEFGHIJKLMNOPQRSTUVWXYZ')
  for x in [strs(s) for s in srcs]+[str(v) for k in L for v in L[k] if isinstance(v,str)]:CH|=set(x)
  for c in sorted(c for c in CH if not c.isspace()):art['じ'+c]=pic(26,26,txt(c,13,20.2,20,'#fff',None))
def assigned(src):
  o=[]
  for n in ast.walk(ast.parse(src)):
    for t in (n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,ast.AugAssign) else []):
      if isinstance(t,ast.Name) and t.id not in o:o.append(t.id)
  return o
def one(n,*parts):
  def f(put):
    b=[]
    for p in parts:(noise if p[0]=='n' else tone)(b,*(p[1:] if p[0]=='n' else p))
    return snd(put,n,b)
  return f
SFX=[one('shot',(880,0,.1,'square',.07,.3)),one('heavy',(190,0,.25,'sawtooth',.13,.3),('n',0,.18,.1)),one('boom',('n',0,.45,.28),(80,0,.3,'sine',.2,.5)),one('bigboom',('n',0,1.4,.4),(90,0,1.1,'sine',.4,.3)),one('hit',(140,0,.12,'square',.14,.5),('n',0,.09,.12)),
 one('mis',('n',0,.35,.12),(400,0,.35,'sine',.08,3)),one('slash',('n',0,.2,.2),(1300,0,.2,'sawtooth',.07,.2)),one('zap',(1500,0,.12,'square',.08,.2),('n',0,.12,.12)),one('warp',(180,0,.5,'sine',.16,5),('n',0,.4,.06)),
 one('form',(330,0,.2,'sawtooth',.08),(440,.06,.2,'sawtooth',.08),(587,.12,.2,'sawtooth',.08),(880,.18,.25,'sawtooth',.08)),one('get',(990,0,.08,'triangle',.18),(1480,.06,.14,'triangle',.18)),one('warn',(620,0,.18,'square',.09,.8),(620,.28,.18,'square',.09,.8),(620,.56,.18,'square',.09,.8)),
 one('win',*[(f,i*.13,.4,'triangle',.2) for i,f in enumerate([523,659,784,1047,784,1047,1319])]),one('lose',*[(f,i*.26,.5,'triangle',.2) for i,f in enumerate([392,349,311,262])]),one('ui',(740,0,.06,'triangle',.14)),
 one('roar',(150,0,1.1,'sawtooth',.22,.5),(97,0,1.2,'square',.12,.6),('n',.05,.9,.18))]
def song(n,bpm,m,ch,w):
  me=[]
  for b in range(8):
    c=ch[b%4];s=c-ch[0];s=s-12 if s>4 else s+12 if s<-6 else s;v=b>=4
    me+=[(m[(i+8)%16 if v else i]+s) if m[(i+8)%16 if v else i] else 0 for i in range(16)]
  return (n,bpm*2,me,[ch[b%4] for b in range(8)],w)
# 画面のスプライトで つかう、置く・文字・輪
TEXT='''
@warp
def 置く(X,Y,おおきさ,え):
    """外にはみ出しても ずれないように、大きい絵に かえてから 動く"""
    costume('big')
    size(100)
    goto(X,Y)
    costume(え)
    size(おおきさ)
    stamp()

@warp
def 文(ことば,X,Y,おおきさ,よせ):
    """文字を 1字ずつ スタンプして 書く。よせ 0=左 1=まん中 2=右"""
    幅計=0
    字番=1
    for i in range(strlen(ことば)):
        if letter(字番,ことば) in 細い字:
            幅計+=0.58
        else:
            幅計+=1
        字番+=1
    字x0=X-幅計*おおきさ*よせ/2
    字番=1
    costume(join('じ',letter(1,ことば)))
    size(おおきさ*5)
    for i in range(strlen(ことば)):
        字=letter(字番,ことば)
        字幅=1
        if 字 in 細い字:
            字幅=0.58
        if not 字==' ' and not 字=='　':
            costume(join('じ',字))
            goto(字x0+字幅*おおきさ/2,Y)
            stamp()
        字x0+=字幅*おおきさ
        字番+=1

@warp
def 文せまく(ことば,X,Y,おおきさ,よせ,はば):
    仮文=strlen(ことば)*おおきさ
    if 仮文>はば:
        文(ことば,X,Y,はば/strlen(ことば),よせ)
    else:
        文(ことば,X,Y,おおきさ,よせ)

@warp
def 縁文(ことば,X,Y,おおきさ,よせ,はば):
    """ふちが ついた文字"""
    effect('BRIGHTNESS',-92)
    文せまく(ことば,X+1,Y-1,おおきさ,よせ,はば)
    effect('BRIGHTNESS',0)
    文せまく(ことば,X,Y,おおきさ,よせ,はば)

@warp
def 棒(X,Y,はば,ふとさ,わり,いろ):
    """ゲージ。X は 左のはし"""
    pen_color('#1a2010')
    pen_size(ふとさ+3)
    goto(X,Y)
    pen_down()
    goto(X+はば,Y)
    pen_up()
    if わり>0.01:
        pen_color(いろ)
        pen_size(ふとさ)
        goto(X,Y)
        pen_down()
        if わり>1:
            goto(X+はば,Y)
        else:
            goto(X+はば*わり,Y)
        pen_up()
'''
