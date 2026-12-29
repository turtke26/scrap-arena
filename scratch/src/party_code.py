"""ドタバタ！100人サバイバル スクラッチ版の プログラム（流れ・ゲーム・絵）。
足場は ぜんぶ まっすぐな箱と丸。カメラは いつも 奥(-z)を見るので、台形を ペンで ぬるだけで 3Dに見える。"""
import dino_code as D,ninja_code as N
from ninja_code import take
FLOW=take(D.FLOW,'はじまり 音 字をたす 数をとる けいさん')+take(N.FLOW,'タイトル')+'''
def はなす():
    wait_until(not key('space') and not mousedown() and not key('p') and not key('q') and not key('h') and not key('c') and not key('up arrow') and not key('down arrow'))

@warp
def キーを見る():
    今=''
    if key('right arrow') or key('d'):
        今='右'
    if key('left arrow') or key('a'):
        今='左'
    if key('up arrow') or key('w'):
        今='上'
    if key('down arrow') or key('s'):
        今='下'
    if key('space'):
        今='決'
    if key('q'):
        今='戻'
    if key('1'):
        今='1'
    if key('2'):
        今='2'
    if mousedown():
        今='ク'
    押=''
    if 今=='':
        待ち=0
    elif not 今==前キー or 待ち==0:
        押=今
        待ち=9
    else:
        待ち-=1
        if 待ち<=0 and (今=='右' or 今=='左' or 今=='上' or 今=='下'):
            押=今
            待ち=2
    前キー=今
    if 押=='ク':
        クリック()

@warp
def クリック():
    押=''
    if 札==1:
        if mousex()>20:
            仮行=floor((118-mousey())/38)+1
            if 仮行>0 and 仮行<7:
                行=仮行
                押='決'
    elif mousey()>146:
        if mousex()<-150:
            押='戻'
        elif mousex()<60:
            押='1'
    elif 札==2:
        if mousex()<30:
            仮行=floor((140-mousey())/26)
            if 仮行>=0 and 仮行<11:
                if mousex()<-105:
                    仮行=仮行+1
                else:
                    仮行=仮行+12
                if 仮行==選:
                    押='決'
                選=仮行
        elif mousey()<-90:
            押='決'
    else:
        if mousey()>-108:
            仮行=floor((142-mousey())/42)
            仮列=floor((mousex()+235)/47)
            if 仮行>=0 and 仮行<6 and 仮列>=0 and 仮列<10:
                仮行=仮行*10+仮列+1
                if 仮行==服選:
                    押='決'
                服選=仮行
        else:
            押='決'

def 基地():
    状態='base'
    if not 曲=='base':
        曲='base'
        曲変更=1
    こま+=1/30
    キーを見る()
    broadcast('描く')
    if 札==1:
        if 押=='上':
            行=(行+4)%6+1
            音('ui')
        if 押=='下':
            行=行%6+1
            音('ui')
        if 押=='決':
            音('form')
            if 行==1:
                人=1
                大会(0)
            elif 行==2:
                人=2
                大会(0)
            elif 行==3:
                札=2
            elif 行==4:
                札=3
            elif 行==5:
                説明()
            else:
                合言葉()
            前キー='決'
    elif 押=='戻':
        札=1
        音('ui')
    elif 札==2:
        if 押=='上':
            選=(選+20)%22+1
        if 押=='下':
            選=選%22+1
        if 押=='右' or 押=='左':
            選=(選+10)%22+1
        if 押=='1':
            人=3-人
            音('ui')
        if 押=='決':
            音('form')
            大会(選)
            前キー='決'
    else:
        if 押=='上':
            服選=(服選+49)%60+1
        if 押=='下':
            服選=(服選+9)%60+1
        if 押=='右':
            服選=服選%60+1
        if 押=='左':
            服選=(服選+58)%60+1
        if 押=='1':
            服人=3-服人
            音('ui')
        if 押=='決':
            着る()

@warp
def 着る():
    if 持ち[服選]==1:
        if 着た[3-服人]==服選:
            着た[3-服人]=着た[服人]
        着た[服人]=服選
        音('get')
    elif 服値[服選]<0 or 金<服値[服選]:
        音('lose')
    else:
        金-=服値[服選]
        持ち[服選]=1
        着る2()

@warp
def 着る2():
    着た[服人]=服選
    音('win')

def 説明():
    状態='help'
    broadcast_wait('描く')
    はなす()
    wait_until(key('space') or mousedown() or key('q'))
    はなす()

@warp
def 面をえらぶ():
    """何回戦かで 出てくる面が ちがう。同じ面は 1回だけ"""
    if 練>0:
        面=練
        通る=面通[面]
    else:
        よい=0
        while よい==0:
            仮=rnd(1,strlen(出番[回])/2)
            面=letter(仮*2-1,出番[回])*10+letter(仮*2,出番[回])
            if not 面 in 出た or strlen(出番[回])<6:
                よい=1
            if 回==1 and 遊数<2 and 面>2:
                よい=0
        add(出た,面)
        通る=letter(回*2-1,'60301201')*10+letter(回*2,'60301201')

def 大会(どれ):
    練=どれ
    回=1
    自動=0
    勝=0
    empty(出た)
    broadcast_wait('大会の用意')
    曲='race'
    曲変更=1
    状態='play'
    while 状態=='play':
        面をえらぶ()
        broadcast_wait('面の用意')
        相=1
        はなす()
        while 相<5 and 状態=='play':
            broadcast('フレーム')
            if key('p'):
                一時停止()
        if 状態=='play':
            if 練>0 or 回==4 or 自残==0:
                状態='over'
            else:
                回+=1
                if 回==4:
                    曲='final'
                    曲変更=1
    結果()
    状態='base'

def 一時停止():
    状態='pause'
    broadcast_wait('描く')
    はなす()
    wait_until(key('p') or key('space') or key('q') or mousedown())
    if key('q'):
        状態='quit'
    else:
        状態='play'
    はなす()

@warp
def ごほうび():
    よい順=順位[1]
    if 人==2 and 順位[2]<よい順:
        よい順=順位[2]
    新服=0
    if 練>0:
        もらい=10
        if 自残>0:
            もらい=25
    else:
        遊数+=1
        もらい=100-よい順
        if 回==1:
            もらい+=40
        if 回==2:
            もらい+=120
        if 回==3:
            もらい+=250
        if 回==4:
            もらい+=400
        if よい順==1:
            もらい+=600
            勝数+=1
            if 勝数>4 and 持ち[60]==0:
                持ち[60]=1
                新服=1
    金+=もらい

def 結果():
    if 状態=='over':
        ごほうび()
        if よい順==1:
            音('win')
        else:
            音('get')
        状態='result'
        はなす()
        for i in range(15):
            broadcast('描く')
        while not key('space') and not key('q') and not mousedown():
            broadcast('描く')
        はなす()

@warp
def 合言葉を作る():
    合言=''
    仮=金
    if 仮>11000000:
        仮=11000000
    字をたす(仮,5)
    仮=勝数
    if 仮>600:
        仮=600
    字をたす(仮,2)
    番2=1
    for i in range(15):
        字をたす(持ち[番2]*8+持ち[番2+1]*4+持ち[番2+2]*2+持ち[番2+3],1)
        番2+=4
    字をたす(着た[1],2)
    字をたす(着た[2],2)
    けいさん(strlen(合言))
    字をたす(しるし,2)

@warp
def 合言葉を読む():
    よい=0
    長=strlen(合言)
    if 長==28:
        けいさん(長-2)
        位置=長-1
        数をとる(2)
        if 数==しるし:
            よい=1
            位置=1
            数をとる(5)
            金=数
            数をとる(2)
            勝数=数
            遊数=2
            番2=1
            for i in range(15):
                数をとる(1)
                持ち[番2]=floor(数/8)%2
                持ち[番2+1]=floor(数/4)%2
                持ち[番2+2]=floor(数/2)%2
                持ち[番2+3]=数%2
                番2+=4
            数をとる(2)
            着た[1]=数
            数をとる(2)
            着た[2]=数

def 合言葉():
    """スクラッチは とじると きろくが消えるので、字をコピーしておくと つづきから遊べる"""
    合言葉を作る()
    ask(join('あなたの あいことば（コピーして とっておいてね）: ',join(合言,'　つづきから遊ぶときは、その字を ここに入れてね')))
    合言=answer()
    if not 合言=='':
        合言葉を読む()
        if よい==1:
            音('win')
        else:
            音('lose')
'''
# ================= ゲームの中身 =================
CH='x y z vx vy vz 向 着 気 飛 猶 無 品 効 効t 大 死 順 腕 路 狙x 癖a 癖r 癖o 癖p 服 コ 尾 cp 転 歩 床b 影 入x 入z 跳 突 考 的 前x 前z 止 rx rz'.split()
LOGIC=take(D.LOGIC,'はじめ 音 言う 粒 散る').replace('count(粒x)<110','count(粒x)<70')+'''
@receive('大会の用意')
def 用意1():
    全員を作る()

@receive('面の用意')
def 用意2():
    面を作る()

@receive('フレーム')
def コマ():
    if 状態=='play':
        一歩()
    broadcast('描く')

@warp
def 粒を動かす():
    番=count(粒x)
    for i in range(count(粒x)):
        粒t[番]-=0.0333
        if 粒t[番]<=0:
            remove(粒x,番)
            remove(粒y,番)
            remove(粒z,番)
            remove(粒vx,番)
            remove(粒vy,番)
            remove(粒vz,番)
            remove(粒大,番)
            remove(粒t,番)
            remove(粒T,番)
            remove(粒色,番)
            remove(粒g,番)
        else:
            粒x[番]+=粒vx[番]
            粒y[番]+=粒vy[番]
            粒z[番]+=粒vz[番]
            粒vy[番]-=粒g[番]
        番-=1

@warp
def 全員を作る():
    番=1
    for i in range(100):
        子死[番]=0
        子腕[番]=rnd(30,95)/100
        子癖a[番]=rnd(1,360)
        子癖r[番]=sqrt(rnd(1,1000)/1000)
        子癖o[番]=rnd(-100,100)/100
        子癖p[番]=rnd(-100,100)/100
        子服[番]=rnd(1,58)
        番+=1
    子服[1]=着た[1]
    if 人==2:
        子服[2]=着た[2]
    順位[1]=100
    順位[2]=100
    残=100
    自残=人

@warp
def 面を作る():
    番=1
    元=図箱[面]
    箱数=図箱[面+1]-元
    for i in range(箱数):
        箱x[番]=元箱x[元+番]
        箱z[番]=元箱z[元+番]
        箱w[番]=元箱w[元+番]
        箱d[番]=元箱d[元+番]
        箱上[番]=元箱上[元+番]
        箱厚[番]=元箱厚[元+番]
        箱種[番]=元箱種[元+番]
        箱色[番]=元箱色[元+番]
        箱a[番]=元箱a[元+番]
        箱b[番]=元箱b[元+番]
        箱c[番]=元箱c[元+番]
        箱危[番]=元箱危[元+番]
        箱丸[番]=元箱丸[元+番]
        箱vx[番]=0
        箱vy[番]=0
        箱vz[番]=0
        箱傾[番]=0
        箱t[番]=0
        番+=1
    帯元=図帯[面]
    帯数=図帯[面+1]-帯元-1
    路元=図路[面]
    路数=図路[面+1]-路元
    点元=図点[面]
    点数=図点[面+1]-点元
    扉を決める()
    #EMPTY#
    番=1
    元=図玉[面]
    for i in range(図玉[面+1]-元):
        玉を足す(元玉x[元+番],元玉y[元+番],元玉z[元+番],元玉r[元+番],元玉種[元+番],元玉a[元+番],元玉b[元+番])
        番+=1
    番=1
    元=図棒[面]
    for i in range(図棒[面+1]-元):
        add(棒x,元棒x[元+番])
        add(棒y,元棒y[元+番])
        add(棒z,元棒z[元+番])
        add(棒長,元棒長[元+番])
        add(棒速,元棒速[元+番])
        add(棒角,90)
        番+=1
    番=1
    元=図品[面]
    for i in range(図品[面+1]-元):
        品を置く(元品x[元+番],元品y[元+番],元品z[元+番])
        番+=1
    種別=面種[面]
    格=面格[面]
    ゴール=面終[面]
    頂=面頂[面]
    経=0
    時=0
    相t=0
    着数=0
    溶=-99
    命色=0
    命文=''
    段=0
    段t=2
    波数=0
    王y=0
    王x=0
    王z=0
    王行x=0
    王行z=0
    傾x=0
    傾z=0
    傾vx=0
    傾vz=0
    揺れ=0
    文t=0
    通数=残
    if 種別==3:
        溶=-7
    if 面==13:
        段t=3
    ならぶ()
    カメラ初=1

@warp
def 扉を決める():
    """5まいの とびらの うち どれが ニセモノか"""
    番=1
    for i in range(箱数):
        if 箱種[番]==8 and 箱c[番]==1:
            k=0
            仮=箱b[番]
            while k<仮:
                q=番+rnd(0,4)
                if 箱a[q]==0:
                    箱a[q]=1
                    k+=1
        番+=1

@warp
def 玉を足す(X,Y,Z,おお,たね,A,B):
    add(玉x,X)
    add(玉y,Y)
    add(玉z,Z)
    add(玉0x,X)
    add(玉0y,Y)
    add(玉0z,Z)
    add(玉r,おお)
    add(玉種,たね)
    add(玉a,A)
    add(玉b,B)
    add(玉vx,0)
    add(玉vz,0)
    add(玉転,0)

@warp
def 品を置く(X,Y,Z):
    add(品x,X)
    add(品y,Y)
    add(品z,Z)
    add(品t,0)

@warp
def ならぶ():
    """生きのこった人だけ まぜて ならべる"""
    empty(列)
    番=1
    for i in range(100):
        if 子死[番]==0:
            insert(列,rnd(1,count(列)+1),番)
        番+=1
    k=1
    for i in range(count(列)):
        番=列[k]
        if 種別==1 or 種別==3:
            置く子((k-1)%11*2.2-11,0.05,-4-floor((k-1)/11)*2.2)
            子向[番]=180
        else:
            仮r=16.5
            if 種別==4:
                仮r=21
            仮r=sqrt((k-0.4)/count(列))*仮r
            仮a=k*137.5
            if 仮r<5.5 and (面==11 or 面==19):
                仮r=5.5
            仮x=sin(仮a)*仮r
            仮z=cos(仮a)*仮r
            if 面==14:
                仮x=(k*7)%29-14
                仮z=k%13*1.1-6
            見る(仮x,仮z,20)
            if 見高<-50:
                見高=0
            置く子(仮x,見高+0.05,仮z)
            向き(0-仮x,0-仮z)
            子向[番]=向
        k+=1
    if 面==22:
        k=1
        for i in range(通る):
            子尾[列[k]]=1
            k+=1

@warp
def 置く子(X,Y,Z):
    子x[番]=X
    子y[番]=Y
    子z[番]=Z
    子vx[番]=0
    子vy[番]=0
    子vz[番]=0
    子着[番]=1
    子気[番]=0
    子飛[番]=0
    子猶[番]=0
    子無[番]=0
    子品[番]=0
    子効[番]=0
    子効t[番]=0
    子大[番]=1
    子順[番]=0
    子路[番]=1
    子狙x[番]=X
    子コ[番]=0
    子尾[番]=0
    子cp[番]=1
    子転[番]=0
    子歩[番]=rnd(0,9)
    子床b[番]=0
    子影[番]=Y
    子入x[番]=0
    子入z[番]=0
    子跳[番]=0
    子突[番]=0
    子考[番]=rnd(0,20)/20
    子的[番]=0
    子前x[番]=X
    子前z[番]=Z
    子止[番]=0

@warp
def 向き(X,Z):
    """(X,Z) の方角。180=奥(-z) 90=右(+x)"""
    if abs(Z)<0.0001:
        if X>0:
            向=90
        else:
            向=270
    else:
        向=atan(X/Z)
        if Z<0:
            向+=180

@warp
def 候補(X,Z):
    """この場所に ありそうな 足場だけ しらべる（帯 か 格子）"""
    if 格>0:
        候数=0
        格i=floor(X/格+格半+0.5)
        格j=floor(Z/格+格半+0.5)
        if 格i>=0 and 格i<=格半*2 and 格j>=0 and 格j<=格半*2:
            候数=格層
            格i=格j*(格半*2+1)+格i+1
            帯箱[1]=格i
            帯箱[2]=格i+(格半*2+1)*(格半*2+1)
            帯箱[3]=帯箱[2]*2-格i
        候始=0
    else:
        候数=0
        格i=floor((32-Z)/4)+1
        if 格i>0 and 格i<=帯数:
            候始=帯頭[帯元+格i]
            候数=帯頭[帯元+格i+1]-候始

@warp
def 上の高さ(X,Z):
    """箱 b の その場所の 高さ → 上"""
    上=箱上[b]
    if 箱種[b]==4:
        仮=箱z[b]+箱d[b]-Z
        if 仮<0:
            仮=0
        if 仮>箱d[b]*2:
            仮=箱d[b]*2
        上+=仮*箱a[b]
    elif 箱種[b]==11:
        上+=(X-箱x[b])*箱傾[b]
    elif 箱種[b]==17:
        上-=X*傾x+Z*傾z

@warp
def 見る(X,Z,Y):
    """(X,Z) の ゆかの高さ → 見高（なければ -999）"""
    見高=-999
    候補(X,Z)
    j=1
    for i in range(候数):
        b=帯箱[候始+j]
        if 箱種[b]>0 and 箱種[b]<14 or 箱種[b]>14:
            仮x=X-箱x[b]
            仮z=Z-箱z[b]
            if abs(仮x)<=箱w[b] and abs(仮z)<=箱d[b]:
                if 箱丸[b]==0 or 仮x*仮x+仮z*仮z<箱w[b]*箱w[b]:
                    上の高さ(X,Z)
                    if 上<=Y+0.8 and 上>見高:
                        見高=上
        j+=1

# ---------------- 足場や しかけを 動かす ----------------
@warp
def 箱を動かす():
    番=1
    元=図動[面]
    for i in range(図動[面+1]-元):
        b=動箱[元+番]
        k=箱種[b]
        if k==5:
            仮=元箱x[図箱[面]+b]+sin((時*箱a[b]+箱b[b])*57.3)*箱c[b]
            箱vx[b]=(仮-箱x[b])*30
            箱x[b]=仮
        elif k==6:
            仮=(時*0.55+箱a[b])%2
            if 仮<0.25:
                仮=仮*4
            elif 仮<0.8:
                仮=1
            elif 仮<1.4:
                仮=1-(仮-0.8)/0.6
            else:
                仮=0
            仮=箱b[b]*(13.5-仮*9)
            箱vx[b]=(仮-箱x[b])*30
            箱x[b]=仮
        elif k==7:
            仮=(時*0.6+箱a[b])%2
            if 仮<1:
                仮=4.6
            elif 仮<1.12:
                仮=4.6*(1-(仮-1)/0.12)
            elif 仮<1.4:
                仮=0
            else:
                仮=4.6*(仮-1.4)/0.6
            仮+=箱b[b]+3.05
            箱vy[b]=(仮-箱上[b])*30
            箱上[b]=仮
        elif k==11:
            箱傾[b]=0-sin((時*箱a[b]+箱b[b])*57.3)*0.3
        elif k==13:
            仮=(時*箱b[b]+箱a[b])*57.3
            仮x=箱c[b]+sin(仮)*4.6
            仮z=元箱z[図箱[面]+b]+cos(仮)*4.6
            箱vx[b]=(仮x-箱x[b])*30
            箱vz[b]=(仮z-箱z[b])*30
            箱x[b]=仮x
            箱z[b]=仮z
        番+=1

@warp
def 玉を動かす():
    番=count(玉x)
    for i in range(count(玉x)):
        仮x=玉x[番]
        仮z=玉z[番]
        k=玉種[番]
        if k==1:
            仮=sin((時*玉a[番]+玉b[番])*57.3)*66
            玉x[番]=sin(仮)*9.5
            玉y[番]=玉0y[番]+11.4-cos(仮)*9.6
        elif k==2:
            仮=時*0.2+玉a[番]/4
            q=floor(仮)
            仮-=q
            玉x[番]=letter((q*3+玉a[番]*2)%7+1,'1357246')*2-8
            玉z[番]=玉0z[番]-38*(1-仮)
            玉y[番]=玉0y[番]+8*(1-仮)+1.8
        elif k==3:
            仮=(時*(0.5+時*0.012)+玉a[番])*57.3
            q=箱w[1]*0.75*sin((時*0.4+玉a[番]*3)*57.3)
            玉x[番]=cos(仮)*q
            玉z[番]=sin(仮)*q
        elif k==4:
            玉x[番]+=玉a[番]/30
            玉z[番]+=玉b[番]/30
            if abs(玉x[番])>20 or abs(玉z[番])>20:
                if 玉x[番]*玉a[番]+玉z[番]*玉b[番]>0:
                    玉0y[番]-=1
                    玉y[番]+=玉0y[番]/30
        elif k==5:
            仮=(時*0.7+玉a[番])*57.3
            q=(11+5*sin((時*0.5+玉a[番]*0.64)*57.3))*箱w[1]/19
            玉x[番]=cos(仮)*q
            玉z[番]=sin(仮)*q
            玉y[番]=1.7-傾x*玉x[番]-傾z*玉z[番]
        玉vx[番]=(玉x[番]-仮x)*30
        玉vz[番]=(玉z[番]-仮z)*30
        if abs(玉vz[番])>60:
            玉vz[番]=0
            玉vx[番]=0
        玉転[番]+=玉vx[番]*0.9+玉vz[番]*0.6
        if 玉y[番]<-26:
            玉を消す()
        番-=1

@warp
def 玉を消す():
#BDEL#

@warp
def 爆発(X,Y,Z,おお,力,だれ):
    遠音('boom',6,X,Z)
    散る(X,Y+1,Z,5,16758062,9,おお*0.6,10)
    散る(X,Y+0.5,Z,3,16738876,6,おお*0.8,4)
    q=1
    for i in range(100):
        if 子死[q]==0 and not q==だれ and 子順[q]==0:
            仮x=子x[q]-X
            仮y=子y[q]+0.9-Y
            仮z=子z[q]-Z
            if abs(仮x)<おお+1 and abs(仮z)<おお+1:
                仮d=sqrt(仮x*仮x+仮y*仮y+仮z*仮z)+0.2
                if 仮d<おお+1:
                    仮k=力*(1.2-仮d/(おお+1)*0.6)/仮d
                    とばす(q,仮x*仮k,8+力*0.2,仮z*仮k,0.9)
        q+=1

@warp
def とばす(だれ,VX,VY,VZ,びょう):
    if 子無[だれ]<=0 and not 子効[だれ]==4 and not 子効[だれ]==7 and not 子効[だれ]==1:
        子vx[だれ]+=VX
        子vy[だれ]+=VY
        子vz[だれ]+=VZ
        if 子気[だれ]<びょう:
            子気[だれ]=びょう
        子飛[だれ]=0
        子着[だれ]=0
        if だれ<=人:
            音('hit',6)

@warp
def 遠音(なに,あいだ,X,Z):
    if abs(X-cx)<30 and abs(Z-cz+18)<34:
        音(なに,あいだ)

@warp
def 面の動き():
    """生きのこりの面の しかけ"""
    if 面==11:
        仮=(0.85+経*0.026)*57.3
        if 仮>154:
            仮=154
        棒速[1]=仮
        棒速[2]=0-仮*0.62
    elif 面==12:
        k=count(割れ)
        for i in range(count(割れ)):
            b=割れ[k]
            箱t[b]-=0.0333
            if 箱t[b]<=0:
                箱種[b]=0
                remove(割れ,k)
            k-=1
    elif 面==13:
        色あわせ()
    elif 面==14:
        かべ()
    elif 面==15:
        いん石()
    elif 面==16:
        if 経>6:
            箱w[1]=22-(経-6)*0.27
            if 箱w[1]<6:
                箱w[1]=6
            箱d[1]=箱w[1]
    elif 面==17:
        段t-=0.0333
        if 段t<=0:
            段t=1.15-経*0.017
            if 段t<0.2:
                段t=0.2
            仮=rnd(1,4)*90
            仮2=rnd(-170,170)/10
            仮v=rnd(100,140)/10+経*0.1
            仮r=1.7
            if rnd(1,5)==1:
                仮r=2.9
            玉を足す(0-cos(仮)*34+sin(仮)*仮2,仮r,0-sin(仮)*34+cos(仮)*仮2,仮r,4,cos(仮)*仮v,sin(仮)*仮v)
            玉0y[count(玉x)]=0
    elif 面==18:
        if 経>4:
            仮=0.38+経*0.016
            if 仮>2.1:
                仮=2.1
            溶+=仮/30
            if 溶>頂-2.5:
                溶=頂-2.5
    elif 面==19:
        大王()
    elif 面==20:
        大皿()
    elif 面==21:
        while count(コx)<54:
            仮x=rnd(-220,220)/10
            仮z=rnd(-220,220)/10
            見る(仮x,仮z,20)
            add(コx,仮x)
            add(コz,仮z)
            add(コy,見高+0.6)
            if rnd(1,8)==1:
                add(コ値,3)
            else:
                add(コ値,1)

@warp
def 色あわせ():
    段t-=0.0333
    if 命色==0 and 段t<=0:
        # 色を まぜて、1つ よぶ
        仮=9-段*1.4
        if 仮<1:
            仮=1
        命色=rnd(1,6)
        命文=letter(命色,'あ青黄緑紫橙')
        命文=色名[命色]
        命始=経
        番=1
        for i in range(36):
            箱a[番]=rnd(1,5)
            if 箱a[番]>=命色:
                箱a[番]+=1
            番+=1
        k=0
        while k<仮:
            番=rnd(1,36)
            if not 箱a[番]==命色:
                箱a[番]=命色
                k+=1
        番=1
        for i in range(36):
            箱色[番]=色基+箱a[番]
            番+=1
        段t=5-段*0.45
        if 段t<1.7:
            段t=1.7
        段T=段t
        音('warn',5)
    elif 命色>0 and 段t<=0:
        if 命色<10:
            番=1
            for i in range(36):
                if not 箱a[番]==命色:
                    箱t[番]=1
                番+=1
            命色+=10
            段t=2.3
            音('boom',5)
        else:
            命色=0
            命文=''
            段t=1.3
            段+=1
            番=1
            for i in range(36):
                箱t[番]=0
                番+=1
    番=1
    for i in range(36):
        if 箱t[番]==1:
            箱上[番]+=(-30-箱上[番])*0.16
        else:
            箱上[番]-=箱上[番]*0.23
        番+=1

@warp
def かべ():
    段t-=0.0333
    if 段t<=0:
        段+=1
        段t=4.1-段*0.14
        if 段t<1.75:
            段t=1.75
        add(波z,-46)
        仮=7+段*0.5
        if 仮>17:
            仮=17
        add(波速,仮)
        if rnd(1,4)==1:
            add(波低,1)
            add(波形,'111111')
        else:
            add(波低,0)
            k=3
            if 段>3:
                k=2
            if 段>8:
                k=1
            仮字='111111'
            for i in range(k):
                q=rnd(1,6)
                仮2=''
                j=1
                for m in range(6):
                    if j==q:
                        仮2=join(仮2,'0')
                    else:
                        仮2=join(仮2,letter(j,仮字))
                    j+=1
                仮字=仮2
            add(波形,仮字)
    k=count(波z)
    for i in range(count(波z)):
        波z[k]+=波速[k]/30
        if 波z[k]>30:
            remove(波z,k)
            remove(波速,k)
            remove(波低,k)
            remove(波形,k)
        k-=1

@warp
def いん石():
    段t-=0.0333
    if 段t<=0 and count(印x)<14:
        段t=0.95-経*0.016
        if 段t<0.16:
            段t=0.16
        仮x=rnd(-190,190)/10
        仮z=rnd(-190,190)/10
        if rnd(1,10)<5:
            q=rnd(1,100)
            if 子死[q]==0:
                仮x=子x[q]+子vx[q]*0.7+rnd(-30,30)/10
                仮z=子z[q]+子vz[q]*0.7+rnd(-30,30)/10
        add(印x,仮x)
        add(印z,仮z)
        add(印r,rnd(28,42)/10)
        add(印t,1.5)
    k=count(印x)
    for i in range(count(印x)):
        印t[k]-=0.0333
        if 印t[k]<=0:
            番=1
            for j in range(箱数):
                if 箱種[番]>0 and abs(箱x[番]-印x[k])<印r[k]*0.62:
                    if abs(箱z[番]-印z[k])<印r[k]*0.62:
                        箱種[番]=0
                番+=1
            爆発(印x[k],0,印z[k],印r[k]+1,17,0)
            remove(印x,k)
            remove(印z,k)
            remove(印r,k)
            remove(印t,k)
        k-=1

@warp
def 大王():
    段t-=0.0333
    仮=2-段*0.05
    if 仮<0.9:
        仮=0.9
    if 段t<仮:
        if 王跳==0:
            王跳=1
            仮a=rnd(1,360)
            仮r=rnd(0,100)/100*(段*0.5+2)
            王行x=sin(仮a)*仮r
            王行z=cos(仮a)*仮r
        王y=sin((1-段t/仮)*180)*11
        王x+=(王行x-王x)/15
        王z+=(王行z-王z)/15
    else:
        王y=0
    if 段t<=0:
        王跳=0
        王y=0
        段+=1
        段t=3-段*0.09
        if 段t<1.25:
            段t=1.25
        音('bigboom',5)
        揺れ=6
        k=1
        if 段>4:
            k=2
        if 段>11:
            k=3
        仮=10+段*0.4
        if 仮>19:
            仮=19
        q=0
        for i in range(k):
            add(輪x,王x)
            add(輪z,王z)
            add(輪r,3-q*5.5)
            add(輪v,仮)
            q+=1
        散る(王x,0.5,王z,8,15129855,14,3,10)
    k=count(輪r)
    for i in range(count(輪r)):
        輪r[k]+=輪v[k]/30
        if 輪r[k]>27:
            remove(輪x,k)
            remove(輪z,k)
            remove(輪r,k)
            remove(輪v,k)
        k-=1

@warp
def 大皿():
    仮x=0
    仮z=0
    k=0
    番=1
    for i in range(100):
        if 子死[番]==0 and 子着[番]==1:
            仮x+=子x[番]
            仮z+=子z[番]
            k+=1
        番+=1
    if k<4:
        k=4
    仮=0.03+経*0.0016
    if 仮>0.1:
        仮=0.1
    仮q=0.24+経*0.009
    if 仮q>0.66:
        仮q=0.66
    仮w=経*0.05
    if 仮w>2.6:
        仮w=2.6
    仮x=仮x/k*仮
    仮z=仮z/k*仮
    if 仮x>仮q:
        仮x=仮q
    if 仮x<0-仮q:
        仮x=0-仮q
    if 仮z>仮q:
        仮z=仮q
    if 仮z<0-仮q:
        仮z=0-仮q
    傾vx+=((仮x+sin(経*51.6)*0.12*仮w-傾x)*3-傾vx*2)/30
    傾vz+=((仮z+cos(経*36)*0.12*仮w-傾z)*3-傾vz*2)/30
    傾x+=傾vx*0.0467
    傾z+=傾vz*0.0467
    if abs(傾x)>仮q:
        傾x=傾x*0.95
    if abs(傾z)>仮q:
        傾z=傾z*0.95
    if 経>12:
        箱w[1]=19-(経-12)*0.22
        if 箱w[1]<1.5:
            箱w[1]=1.5
        箱d[1]=箱w[1]

# ---------------- 100人を 動かす ----------------
@warp
def 考える():
    """番 の人の つぎの うごき。人が動かす子は キーで きめる"""
    子跳[番]=0
    if 種別==1 or 種別==3:
        道を考える()
    else:
        面を考える()
    仮d=sqrt(進x*進x+進z*進z)
    if 仮d<0.7 and not 種別==1 and not 種別==3 or 仮d==0:
        進x=0
        進z=0
    else:
        進x=進x/仮d
        進z=進z/仮d
    足=子y[番]
    if 子着[番]==1 and (not 進x==0 or not 進z==0):
        見る(子x[番]+進x*1.5,子z[番]+進z*1.5,足+1.8)
        if 見高<足-3:
            よし=0
            q=3.4
            for m in range(3):
                見る(子x[番]+進x*q,子z[番]+進z*q,足+2.2)
                if 見高>足-4:
                    よし=1
                q+=1.4
            if rnd(1,100)<60+子腕[番]*40:
                if よし==1:
                    子跳[番]=1
                else:
                    進x=0
                    進z=0
        elif 見高>足+0.45:
            子跳[番]=1
    if 子着[番]==1 and count(棒x)>0:
        k=1
        for m in range(count(棒x)):
            仮x=子x[番]-棒x[k]
            仮z=子z[番]-棒z[k]
            if abs(仮z)<棒長[k] and 棒y[k]<足+2.6:
                仮a=仮x*sin(棒角[k])+仮z*cos(棒角[k])
                仮b=仮x*cos(棒角[k])-仮z*sin(棒角[k])
                仮v=棒速[k]*0.01745*仮a
                if abs(仮a)<棒長[k]+1 and 仮b*仮v>0:
                    仮=(abs(仮b)-1.3)/(abs(仮v)+0.1)
                    if 仮<0.24 and 仮>-0.05 and rnd(1,100)<35+子腕[番]*65:
                        子跳[番]=1
            k+=1
    if 子着[番]==1 and count(玉x)>0:
        k=1
        for m in range(count(玉x)):
            仮x=玉x[k]-子x[番]
            仮z=玉z[k]-子z[番]
            if abs(仮z)<5 and abs(仮x)<5 and 玉r[k]<2:
                仮d=sqrt(仮x*仮x+仮z*仮z)+0.1
                仮v=0-((玉vx[k]-子vx[番])*仮x+(玉vz[k]-子vz[番])*仮z)/仮d
                if 仮v>2.5 and (仮d-玉r[k]-0.9)/仮v<0.24 and rnd(1,100)<子腕[番]*70:
                    子跳[番]=1
            k+=1
    子入x[番]=進x
    子入z[番]=進z
    if 子品[番]>0 and rnd(1,33)==1:
        品を使う(番)

@warp
def 道を考える():
    """つぎの めじるしへ。レースと マグマ"""
    q=路元+子路[番]
    while 子路[番]<=路数 and 子z[番]<路z[q]+0.9:
        子路[番]+=1
        q+=1
        if 子路[番]<=路数:
            道をえらぶ()
    進x=0
    進z=-1
    if 子路[番]<=路数:
        if 路q[q]>0:
            仮=-6
            if 子狙x[番]>=0:
                仮=6
            進x=仮+sin((時*路q[q]+路p[q])*57.3)*4.6+子癖o[番]*1.5-子x[番]
        else:
            進x=子狙x[番]-子x[番]
        進z=路z[q]-子z[番]
        if 進z>-1.4:
            進z=-1.4
        if 進x>4:
            進x=4
        if 進x<-4:
            進x=-4
    仮=abs(子x[番]-子前x[番])+abs(子z[番]-子前z[番])
    子止[番]+=1
    if 子止[番]>8:
        if 仮<1.1 and 子気[番]<=0:
            子跳[番]=1
            if rnd(1,10)<7 and 子路[番]<=路数:
                道をえらぶ()
        子前x[番]=子x[番]
        子前z[番]=子z[番]
        子止[番]=0
    if rnd(1,240)==1:
        子突[番]=1

@warp
def 道をえらぶ():
    """めじるしの 通り道から 1つ えらぶ。ニセモノの扉は こわれた所へ"""
    仮n=路道[q+1]-路道[q]
    k=路道[q]+rnd(1,仮n)
    if rnd(1,10)<7:
        仮=999
        j=路道[q]+1
        for m in range(仮n):
            if abs(道x[j]-子x[番])<仮:
                仮=abs(道x[j]-子x[番])
                k=j
            j+=1
    if 路扉[q]>0 and rnd(1,100)<子腕[番]*100:
        j=0
        for m in range(5):
            if 箱種[路扉[q]+j]==0:
                k=路道[q]+1+j
            j+=1
    子狙x[番]=道x[k]+子癖o[番]*路幅[q]

@warp
def 面を考える():
    X=子x[番]
    Z=子z[番]
    仮a=子癖a[番]
    仮r=子癖r[番]
    if 面==11:
        仮a+=sin((経*0.3+仮a)*57.3)*23
        目x=cos(仮a)*仮r*16
        目z=sin(仮a)*仮r*16
    elif 面==12:
        タイルを考える()
    elif 面==13:
        目x=cos(仮a)*仮r*13
        目z=sin(仮a)*仮r*13
        if 命色>0 and 経-命始>0.25+(1-子腕[番])*1.6:
            仮=9999
            k=1
            for m in range(36):
                if 箱a[k]==命色%10:
                    仮d=abs(箱x[k]-X)+abs(箱z[k]-Z)+仮r*4
                    if 仮d<仮:
                        仮=仮d
                        目x=箱x[k]+子癖o[番]*1.9
                        目z=箱z[k]+子癖p[番]*1.9
                k+=1
    elif 面==14:
        目x=子癖o[番]*12
        目z=仮r*5-1
        q=0
        k=1
        for m in range(count(波z)):
            if 波z[k]<Z+0.8:
                if q==0:
                    q=k
                elif 波z[k]>波z[q]:
                    q=k
            k+=1
        if q>0:
            if 波低[q]==1:
                仮=(Z-波z[q]-1.2)/波速[q]
                if 仮<0.2 and 仮>0 and rnd(1,100)<40+子腕[番]*60:
                    子跳[番]=1
            elif 波z[q]>-46+(1-子腕[番])*36:
                仮=999
                k=1
                for m in range(6):
                    if letter(k,波形[q])=='0':
                        仮d=k*5-17.5
                        if abs(仮d-X)<仮:
                            仮=abs(仮d-X)
                            目x=仮d+子癖o[番]*1.2
                    k+=1
    elif 面==15:
        目x=cos(仮a+経*11)*仮r*13
        目z=sin(仮a+経*11)*仮r*13
        k=1
        for m in range(count(印x)):
            仮x=X-印x[k]
            仮z=Z-印z[k]
            if abs(仮x)<7 and abs(仮z)<7:
                仮d=sqrt(仮x*仮x+仮z*仮z)+0.1
                if 仮d<印r[k]+2.6 and rnd(1,100)<40+子腕[番]*60:
                    目x=X+仮x/仮d*7
                    目z=Z+仮z/仮d*7
            k+=1
        見る(目x,目z,子y[番])
        if 見高<-50:
            仮=9999
            k=1
            for m in range(箱数):
                if 箱種[k]>0:
                    仮d=abs(箱x[k]-目x)+abs(箱z[k]-目z)+(abs(箱x[k]-X)+abs(箱z[k]-Z))/2
                    if 仮d<仮:
                        仮=仮d
                        q=k
                k+=1
            if 仮<9999:
                目x=箱x[q]
                目z=箱z[q]
    elif 面==16:
        おしあいを考える()
    elif 面==17:
        目x=cos(仮a+経*9)*仮r*13
        目z=sin(仮a+経*9)*仮r*13
        k=1
        for m in range(count(玉x)):
            仮x=X-玉x[k]
            仮z=Z-玉z[k]
            if abs(仮x)<13 and abs(仮z)<13:
                仮v=abs(玉vx[k])+abs(玉vz[k])+0.1
                仮b=(仮x*玉vz[k]-仮z*玉vx[k])/仮v
                if 仮x*玉vx[k]+仮z*玉vz[k]>0 and abs(仮b)<玉r[k]+1.6 and rnd(1,100)<子腕[番]*100:
                    if 仮b<0:
                        仮v=0-仮v
                    目x=X+玉vz[k]/仮v*6
                    目z=Z-玉vx[k]/仮v*6
            k+=1
        はみ出さない(16)
    elif 面==19:
        仮a+=経*5.7
        目x=cos(仮a)*(9+仮r*7)
        目z=sin(仮a)*(9+仮r*7)
        k=1
        for m in range(count(輪r)):
            仮x=X-輪x[k]
            仮z=Z-輪z[k]
            仮d=sqrt(仮x*仮x+仮z*仮z)-輪r[k]
            if 仮d>0 and 仮d<輪v[k]*0.24 and 子着[番]==1 and rnd(1,100)<30+子腕[番]*70:
                子跳[番]=1
            k+=1
    elif 面==20:
        目x=子癖o[番]*9
        目z=子癖p[番]*9
        if 経>2:
            目x-=傾x*50
            目z-=傾z*50
        はみ出さない(15)
        目x=目x*箱w[1]/19
        目z=目z*箱w[1]/19
    elif 面==21:
        コインを考える()
    else:
        しっぽを考える()
    進x=目x-X
    進z=目z-Z

@warp
def はみ出さない(どこ):
    if 目x>どこ:
        目x=どこ
    if 目x<0-どこ:
        目x=0-どこ
    if 目z>どこ:
        目z=どこ
    if 目z<0-どこ:
        目z=0-どこ

@warp
def タイルを考える():
    子考[番]-=0.1
    見る(子rx[番],子rz[番],子y[番])
    if 子考[番]<=0 or 見高<子y[番]-3:
        子考[番]=rnd(3,8)/10
        仮s=-1
        子rx[番]=0
        子rz[番]=0
        for m in range(6):
            仮a=rnd(1,360)
            仮d=rnd(3,8)
            目x=X+cos(仮a)*仮d
            目z=Z+sin(仮a)*仮d
            はみ出さない(17)
            見る(目x,目z,子y[番])
            if 見高>子y[番]-3:
                仮2=rnd(0,100)/100
                見る(目x+4,目z,子y[番])
                if 見高>子y[番]-3:
                    仮2+=0.5
                見る(目x-4,目z,子y[番])
                if 見高>子y[番]-3:
                    仮2+=0.5
                見る(目x,目z+4,子y[番])
                if 見高>子y[番]-3:
                    仮2+=0.5
                見る(目x,目z-4,子y[番])
                if 見高>子y[番]-3:
                    仮2+=0.5
                if 仮2>仮s:
                    仮s=仮2
                    子rx[番]=目x
                    子rz[番]=目z
    目x=子rx[番]
    目z=子rz[番]

@warp
def おしあいを考える():
    子考[番]-=0.1
    q=子的[番]
    仮=0
    if q==0:
        仮=1
    elif 子死[q]==1:
        仮=1
    if 子考[番]<=0 or 仮==1:
        子考[番]=rnd(6,14)/10
        q=0
        仮=14
        k=1
        for m in range(100):
            if 子死[k]==0 and not k==番:
                仮d=abs(子x[k]-X)+abs(子z[k]-Z)+rnd(0,5)
                if 仮d<仮:
                    仮=仮d
                    q=k
            k+=1
        子的[番]=q
    目x=0
    目z=0
    仮r=sqrt(X*X+Z*Z)
    if q>0 and 仮r<箱w[1]*0.72:
        仮d=sqrt(子x[q]*子x[q]+子z[q]*子z[q])+0.1
        目x=子x[q]-子x[q]/仮d
        目z=子z[q]-子z[q]/仮d
        if abs(子x[q]-X)+abs(子z[q]-Z)<3 and 仮d>仮r-1 and rnd(1,8)==1:
            子突[番]=1

@warp
def コインを考える():
    """子rx, 子rz に ねらっている コインの 場所"""
    子考[番]-=0.1
    if 子考[番]<=0 or abs(子rx[番]-X)+abs(子rz[番]-Z)<0.9:
        子考[番]=rnd(10,24)/10
        仮=9999
        k=1
        for m in range(count(コx)):
            if コy[k]-子y[番]<2.4:
                仮d=(abs(コx[k]-X)+abs(コz[k]-Z))/コ値[k]+rnd(0,8)*(1.2-子腕[番])
                if 仮d<仮:
                    仮=仮d
                    子rx[番]=コx[k]
                    子rz[番]=コz[k]
            k+=1
    目x=子rx[番]
    目z=子rz[番]

@warp
def しっぽを考える():
    子考[番]-=0.1
    q=子的[番]
    仮=0
    if q==0:
        仮=1
    elif 子死[q]==1 or 子尾[q]==子尾[番]:
        仮=1
    if 子考[番]<=0 or 仮==1:
        子考[番]=rnd(5,12)/10
        q=0
        仮=999
        k=1
        for m in range(100):
            if 子死[k]==0 and not 子尾[k]==子尾[番]:
                仮d=abs(子x[k]-X)+abs(子z[k]-Z)
                if 仮d<仮:
                    仮=仮d
                    q=k
            k+=1
        子的[番]=q
    if q==0:
        目x=cos(仮a+経*23)*12
        目z=sin(仮a+経*23)*12
    else:
        仮x=X-子x[q]
        仮z=Z-子z[q]
        仮d=sqrt(仮x*仮x+仮z*仮z)+0.1
        if 子尾[番]==1:
            if 仮d>13:
                目x=X+sin(仮a)*3
                目z=Z+cos(仮a)*3
            else:
                目x=X+仮x/仮d*9-X/4
                目z=Z+仮z/仮d*9-Z/4
                はみ出さない(24)
        else:
            if 仮d<4.5 and rnd(1,100)<8+子腕[番]*7:
                子突[番]=1
            目x=子x[q]+子vx[q]*0.3
            目z=子z[q]+子vz[q]*0.3

@warp
def キーで動く():
    """1人のときは 矢印と WASD。2人のときは 1P=WASD 2P=矢印"""
    進x=0
    進z=0
    仮j=0
    仮k=0
    仮q=0
    if 番==1:
        if key('d') or (人==1 and key('right arrow')):
            進x+=1
        if key('a') or (人==1 and key('left arrow')):
            進x-=1
        if key('s') or (人==1 and key('down arrow')):
            進z+=1
        if key('w') or (人==1 and key('up arrow')):
            進z-=1
        if key('space'):
            仮j=1
        if key('c'):
            仮k=1
        if key('f'):
            仮q=1
    else:
        if key('right arrow'):
            進x+=1
        if key('left arrow'):
            進x-=1
        if key('down arrow'):
            進z+=1
        if key('up arrow'):
            進z-=1
        if key('m'):
            仮j=1
        if key('n'):
            仮k=1
        if key('b'):
            仮q=1
    if not 進x==0 and not 進z==0:
        進x=進x*0.707
        進z=進z*0.707
    子入x[番]=進x
    子入z[番]=進z
    子跳[番]=0
    if 仮j==1:
        跳t[番]+=1
        if 跳t[番]<5:
            子跳[番]=1
    else:
        跳t[番]=0
    if 仮k==1 and 突t[番]==0:
        子突[番]=1
    突t[番]=仮k
    if 仮q==1 and 使t[番]==0:
        品を使う(番)
    使t[番]=仮q

@warp
def 品を使う(だれ):
    if 子品[だれ]>0 and 子効[だれ]==0 and 相==3:
        仮k=子品[だれ]
        子品[だれ]=0
        子効[だれ]=仮k
        子効t[だれ]=品秒[仮k]
        if だれ<=人:
            言う(join(品名[仮k],'！'),'',1.4)
            音('form',5)
        if 仮k==6:
            爆発(子x[だれ],子y[だれ]+0.9,子z[だれ],8,20,だれ)
        if 仮k==8:
            仮n=0
            k=1
            for m in range(100):
                if 子死[k]==0 and 子順[k]==0 and not k==だれ and 仮n<9:
                    if abs(子x[k]-子x[だれ])<15 and abs(子z[k]-子z[だれ])<15:
                        仮n+=1
                        add(雷x,子x[k])
                        add(雷y,子y[k])
                        add(雷z,子z[k])
                        add(雷t,7)
                        とばす(k,0,6,0,1.6)
                k+=1
            音('zap',4)
        if 仮k==2:
            if abs(子入x[だれ])+abs(子入z[だれ])<0.1:
                子入x[だれ]=sin(子向[だれ])
                子入z[だれ]=cos(子向[だれ])
            子rx[だれ]=子入x[だれ]
            子rz[だれ]=子入z[だれ]

@warp
def 一人():
    """番 の人を 1コマ 動かす。足場に のる・かべに ぶつかる"""
    X=子x[番]
    Y=子y[番]
    Z=子z[番]
    VX=子vx[番]
    VY=子vy[番]
    VZ=子vz[番]
    着=子着[番]
    効=子効[番]
    b=子床b[番]
    if 効>0:
        子効t[番]-=0.0333
        if 子効t[番]<=0:
            子効[番]=0
            効=0
    子気[番]-=0.0333
    子飛[番]-=0.0333
    子猶[番]-=0.0333
    子無[番]-=0.0333
    if 効==1:
        子大[番]+=(1.9-子大[番])*0.23
    elif 子大[番]>1:
        子大[番]+=(1-子大[番])*0.23
    動け=0
    if 子気[番]<=0 and 子飛[番]<=0 and 相==3 and 子順[番]==0:
        動け=1
    進x=0
    進z=0
    if 動け==1:
        進x=子入x[番]
        進z=子入z[番]
    早=9.2
    if 効==2 and 動け==1:
        早=19.3
        if not 進x==0 or not 進z==0:
            子rx[番]+=(進x-子rx[番])*0.13
            子rz[番]+=(進z-子rz[番])*0.13
        進x=子rx[番]
        進z=子rz[番]
        if コマ番%2==0:
            粒(X-進x,Y+0.6,Z-進z,0-進x*6,1,0-進z*6,1.5,0.35,16748094,0)
    if 効==1:
        早=10.3
    床x=0
    床z=0
    効き=0.12
    if 着==1 and b>0:
        床x=箱vx[b]
        床z=箱vz[b]
        k=箱種[b]
        効き=0.35
        if k==2 or k==16:
            効き=0.07
        elif k==3:
            床z+=箱a[b]
        elif k==10:
            床x+=箱a[b]*(Z-箱z[b])
            床z-=箱a[b]*(X-箱x[b])
        elif k==11:
            床x-=箱傾[b]*6
        elif k==17:
            床x+=傾x*24
            床z+=傾z*24
        if 子飛[番]>0:
            効き=0.1
    if 子気[番]>0:
        効き=0.04
    if 着==1 or not 進x==0 or not 進z==0:
        VX+=(進x*早+床x-VX)*効き
        VZ+=(進z*早+床z-VZ)*効き
    else:
        VX=VX*0.98
        VZ=VZ*0.98
    if 動け==1 and 子跳[番]==1 and 子猶[番]>0:
        VY=13.6
        if 効==3:
            VY=20
        着=0
        子猶[番]=0
        if 番<=人:
            音('jump2',4)
    if 子突[番]==1:
        子突[番]=0
        if 動け==1:
            子飛[番]=0.62
            仮a=子向[番]
            if not 進x==0 or not 進z==0:
                向き(進x,進z)
                仮a=向
            VX+=sin(仮a)*8.5
            VZ+=cos(仮a)*8.5
            if VY<5.2:
                VY=5.2
            着=0
            子猶[番]=0
            if 番<=人:
                音('slash',4)
    if 風数>0 and not 効==4:
        k=1
        for m in range(風数):
            仮=風z[風元+k]
            if Z<仮 and Z>仮-8 and abs(Y-風y[風元+k])<9:
                仮=sin((時*1.5+風p[風元+k])*57.3)
                if 仮>0:
                    VX+=風d[風元+k]*仮
            k+=1
    VY-=1.13
    if 効==5 and VY<-3.4:
        VY=-3.4
    if VY<-34:
        VY=-34
    X+=VX/30
    Y+=VY/30
    Z+=VZ/30
    # 足場
    床高=-999
    床番=0
    打t=0
    候補(X,Z)
    j=1
    for i in range(候数):
        b=帯箱[候始+j]
        k=箱種[b]
        if k>0 and not k==14:
            仮x=X-箱x[b]
            仮z=Z-箱z[b]
            ex=abs(仮x)-箱w[b]
            ez=abs(仮z)-箱d[b]
            if ex<0.75 and ez<0.75:
                if 箱丸[b]==1:
                    仮d=sqrt(仮x*仮x+仮z*仮z)+0.01
                    ex=仮d-箱w[b]
                    ez=ex
                if k==4 or k==11 or k==17:
                    上の高さ(X,Z)
                else:
                    上=箱上[b]
                if Y>上-0.85:
                    if ex<0.3 and ez<0.3 and 上>床高:
                        床高=上
                        床番=b
                elif ex<0.75 and Y+1.8>上-箱厚[b]:
                    横に押す()
        j+=1
    if 床番>0:
        if VY<=0.1 or 箱種[床番]==9:
            仮=Y-床高
            if 仮<=0.02 or 着==1 and 仮<0.4:
                Y=床高
                if VY<-14 and 番<=人:
                    散る(X,Y+0.1,Z,3,16777215,3,0.6,2)
                VY=0
                着=1
                子猶[番]=0.12
                k=箱種[床番]
                if k==9 and 相==3:
                    VY=箱a[床番]
                    着=0
                    子猶[番]=0
                    子飛[番]=0
                    if 番<=人:
                        音('spring',4)
                elif k==15 and 相==3:
                    if 箱t[床番]==0 and 面==12:
                        箱t[床番]=0.85
                        箱色[床番]=色基
                        add(割れ,床番)
            else:
                着=0
        else:
            着=0
    else:
        着=0
    if 打t>0 and 子無[番]<=0 and not 効==4 and not 効==7 and not 効==1:
        VX+=打x
        VY+=打y
        VZ+=打z
        着=0
        if 子気[番]<打t:
            子気[番]=打t
        子飛[番]=0
        if 番<=人:
            音('hit',6)
    if 動け==1 and (not 進x==0 or not 進z==0):
        向き(進x,進z)
        仮=(向-子向[番]+540)%360-180
        子向[番]+=仮*0.35
    if 子気[番]>0:
        子転[番]+=22
    else:
        子転[番]=0
    子歩[番]+=(abs(VX-床x)+abs(VZ-床z))/30
    子x[番]=X
    子y[番]=Y
    子z[番]=Z
    子vx[番]=VX
    子vy[番]=VY
    子vz[番]=VZ
    子着[番]=着
    子床b[番]=床番
    子影[番]=床高

@warp
def 横に押す():
    """よこから ぶつかった。あぶない箱なら とばされる"""
    if 効==7 and (箱危[b]==1 or k==8 or k==1 and 箱厚[b]>2.5):
        仮=0
    elif k==8 and 箱a[b]==1:
        if 相==3:
            箱種[b]=0
            散る(箱x[b],箱上[b]-1.5,箱z[b],5,色数[箱色[b]],7,0.9,20)
            遠音('brk',4,X,Z)
    elif k==12:
        打x=仮x/仮d*14
        打y=5
        打z=仮z/仮d*14
        打t=0.35
    else:
        if 箱丸[b]==1:
            X+=仮x/仮d*(0.75-ex)
            Z+=仮z/仮d*(0.75-ex)
            仮n=(VX*仮x+VZ*仮z)/仮d
            if 仮n<0:
                VX-=仮n*仮x/仮d
                VZ-=仮n*仮z/仮d
        elif ex>ez:
            仮n=1
            if 仮x<0:
                仮n=-1
            X+=仮n*(0.75-ex)
            if (VX-箱vx[b])*仮n<0:
                VX=箱vx[b]
            if 箱危[b]==1 and 箱vx[b]*仮n>3.2:
                打x=仮n*(abs(箱vx[b])*0.8+4)
                if abs(打x)>17:
                    打x=仮n*17
                打y=8
                打z=0
                打t=0.7
        else:
            仮n=1
            if 仮z<0:
                仮n=-1
            Z+=仮n*(0.75-ez)
            if (VZ-箱vz[b])*仮n<0:
                VZ=箱vz[b]
        if 箱危[b]==1 and 箱vy[b]<-5:
            打x=仮x*2
            打y=7
            打z=仮n*9
            打t=0.9

@warp
def 危ない():
    """棒・玉・しょうげき波・せまるかべ に 当たったか"""
    X=子x[番]
    Y=子y[番]
    Z=子z[番]
    if count(棒x)>0 and not 子効[番]==7:
        k=1
        for m in range(count(棒x)):
            仮x=X-棒x[k]
            仮z=Z-棒z[k]
            if abs(仮z)<棒長[k]+1 and Y<棒y[k]+0.5 and Y+1.7>棒y[k]-0.5:
                仮a=仮x*sin(棒角[k])+仮z*cos(棒角[k])
                仮b=仮x*cos(棒角[k])-仮z*sin(棒角[k])
                if abs(仮a)<棒長[k] and abs(仮b)<1.25:
                    仮v=棒速[k]*0.01745*仮a
                    仮n=1
                    if 仮v<0:
                        仮n=-1
                    子x[番]+=(仮n*1.27-仮b)*cos(棒角[k])
                    子z[番]-=(仮n*1.27-仮b)*sin(棒角[k])
                    仮=abs(仮v)*0.8+4
                    if 仮>17:
                        仮=17
                    if abs(仮v)>3.2:
                        とばす(番,仮n*仮*cos(棒角[k]),5+abs(仮v)*0.22,0-仮n*仮*sin(棒角[k]),0.7)
            k+=1
    if count(玉x)>0 and not 子効[番]==7:
        k=1
        for m in range(count(玉x)):
            仮z=Z-玉z[k]
            仮r=玉r[k]+0.85
            if abs(仮z)<仮r:
                仮x=X-玉x[k]
                if abs(仮x)<仮r:
                    仮y=Y+0.9-玉y[k]
                    仮d=sqrt(仮x*仮x+仮y*仮y+仮z*仮z)+0.01
                    if 仮d<仮r:
                        仮h=sqrt(仮x*仮x+仮z*仮z)+0.01
                        子x[番]+=仮x/仮h*(仮r-仮d)
                        子z[番]+=仮z/仮h*(仮r-仮d)
                        仮v=(玉vx[k]*仮x+玉vz[k]*仮z)/仮h
                        if 仮v>3.2:
                            仮=仮v*0.8+4
                            if 仮>17:
                                仮=17
                            とばす(番,仮x/仮h*仮,5+仮v*0.22,仮z/仮h*仮,0.7)
                        elif 仮y>0.6:
                            子vy[番]=5
            k+=1
    if 面==14:
        k=1
        for m in range(count(波z)):
            仮=Z-波z[k]
            if 仮>-0.7 and 仮<1.4 and (波低[k]==0 or Y<1.5) and Y>-1.5:
                q=floor((X+15)/5)+1
                if letter(q,波形[k])=='1' and 仮<1.4:
                    仮2=(X+15)%5
                    if 仮2<0.6 and letter(q-1,波形[k])=='0':
                        子x[番]-=0.4
                    elif 仮2>4.4 and letter(q+1,波形[k])=='0':
                        子x[番]+=0.4
                    elif not 子効[番]==7:
                        子z[番]=波z[k]+1.4
                        if 子vz[番]<波速[k]:
                            子vz[番]=波速[k]
            k+=1
    elif 面==19:
        k=1
        for m in range(count(輪r)):
            if 輪r[k]>0 and Y<0.95 and Y>-2:
                仮x=X-輪x[k]
                仮z=Z-輪z[k]
                仮d=sqrt(仮x*仮x+仮z*仮z)+0.1
                if abs(仮d-輪r[k])<0.6:
                    とばす(番,仮x/仮d*13,6,仮z/仮d*13,0.6)
            k+=1
        仮x=X-王x
        仮z=Z-王z
        仮d=sqrt(仮x*仮x+仮z*仮z)+0.1
        if 仮d<5 and Y+1.8>王y:
            子x[番]=王x+仮x/仮d*5
            子z[番]=王z+仮z/仮d*5
    k=count(品x)
    for m in range(count(品x)):
        if 品t[k]>0:
            if 番==品番見:
                品t[k]-=0.0333
        elif abs(品z[k]-Z)<1.8 and abs(品x[k]-X)<1.8:
            if abs(品y[k]-Y)<2.4 and 子品[番]==0 and 子効[番]==0 and 子順[番]==0:
                子品[番]=rnd(1,8)
                品t[k]=4
                if 番<=人:
                    言う('',join(品名[子品[番]],' を ゲット！'),1.6)
                    音('get',3)
                    散る(X,Y+1,Z,4,16747216,5,0.5,15)
                if 種別==2 or 種別==4:
                    remove(品x,k)
                    remove(品y,k)
                    remove(品z,k)
                    remove(品t,k)
        k-=1

@warp
def 押しあう():
    """近い人どうしが ぶつかる。とびこみなら つきとばす"""
    番=count(使升)
    for i in range(count(使升)):
        升頭[使升[番]]=0
        番-=1
    empty(使升)
    番=1
    for i in range(100):
        if 子死[番]==0:
            升=(floor(子x[番]/3.4)+20)%40*40+(floor(子z[番]/3.4)+400)%40+1
            升次[番]=升頭[升]
            if 升頭[升]==0:
                add(使升,升)
            升頭[升]=番
        番+=1
    番=1
    for i in range(100):
        if 子死[番]==0:
            升x=floor(子x[番]/3.4+0.5)+19
            升z=floor(子z[番]/3.4+0.5)+399
            押す升()
            升x+=1
            押す升()
            升z+=1
            押す升()
            升x-=1
            押す升()
        番+=1

@warp
def 押す升():
    q=升頭[升x%40*40+升z%40+1]
    while q>0:
        if q>番:
            仮x=子x[q]-子x[番]
            仮z=子z[q]-子z[番]
            仮r=(子大[q]+子大[番])*0.82
            if abs(仮x)<仮r and abs(仮z)<仮r and abs(子y[q]-子y[番])<仮r:
                仮d=sqrt(仮x*仮x+仮z*仮z)+0.01
                if 仮d<仮r and not 子効[q]==7 and not 子効[番]==7:
                    ぶつかる()
        q=升次[q]

@warp
def ぶつかる():
    仮x=仮x/仮d
    仮z=仮z/仮d
    重1=1
    if 子大[番]>1.3:
        重1=8
    if 子効[番]==4:
        重1=6
    重2=1
    if 子大[q]>1.3:
        重2=8
    if 子効[q]==4:
        重2=6
    仮=重1+重2
    重1=重1/仮
    重2=重2/仮
    仮=仮r-仮d
    子x[番]-=仮x*仮*重2
    子z[番]-=仮z*仮*重2
    子x[q]+=仮x*仮*重1
    子z[q]+=仮z*仮*重1
    仮v=(子vx[番]-子vx[q])*仮x+(子vz[番]-子vz[q])*仮z
    if 仮v>0:
        子vx[番]-=仮x*仮v*1.1*重2
        子vz[番]-=仮z*仮v*1.1*重2
        子vx[q]+=仮x*仮v*1.1*重1
        子vz[q]+=仮z*仮v*1.1*重1
    if 相==3:
        仮k=8
        if 面==16:
            仮k=11
        if 仮v>5:
            if (子飛[番]>0.1 or 子大[番]>1.4) and 子気[q]<=0:
                とばす(q,仮x*仮k,4,仮z*仮k,0.5)
            if (子飛[q]>0.1 or 子大[q]>1.4) and 子気[番]<=0:
                とばす(番,0-仮x*仮k,4,0-仮z*仮k,0.5)
        if 面==22 and not 子尾[番]==子尾[q]:
            if 子尾[q]==1:
                if 子無[q]<=0 and (子飛[番]>0 or 仮v>3 and 子気[番]<=0):
                    しっぽをとる(番,q)
            elif 子無[番]<=0 and (子飛[q]>0 or 仮v>3 and 子気[q]<=0):
                しっぽをとる(q,番)

@warp
def しっぽをとる(とる,とられる):
    子尾[とる]=1
    子尾[とられる]=0
    子無[とる]=1
    if とる<=人:
        言う('しっぽ ゲット！','',1)
        音('get',3)
    if とられる<=人:
        言う('しっぽを とられた！','',1)
        音('lose',9)

@warp
def 落ちた():
    """落ちたら レースは とちゅうから。生きのこりは おしまい"""
    if 種別==1:
        if 子順[番]==0:
            while 子cp[番]<点数 and 子z[番]<点z[点元+子cp[番]+1]:
                子cp[番]+=1
            if 子y[番]<点y[点元+子cp[番]]-12:
                仮=子cp[番]
                仮2=子品[番]
                置く子(rnd(-70,70)/10,点y[点元+仮]+0.5,点z[点元+仮])
                子cp[番]=仮
                子品[番]=仮2
                子気[番]=0.25
                子無[番]=1
                q=1
                while q<路数 and 路z[路元+q]>=子z[番]-1:
                    q+=1
                子路[番]=q
            if 子z[番]<ゴール:
                着数+=1
                子順[番]=着数
                if 番<=人:
                    言う(join(着数,'着で ゴール！'),'',2)
                    音('win',9)
                    散る(子x[番],子y[番]+4,子z[番],12,16765503,7,0.6,15)
        else:
            子vx[番]=子vx[番]*0.9
            子vz[番]+=(ゴール-12-子順[番]%12-子z[番])*0.07-子vz[番]*0.1
    elif 種別==3:
        if 子y[番]<溶 or 子y[番]<-26:
            だつらく(番)
    elif 種別==4:
        if 子y[番]<-11:
            仮=子コ[番]
            仮2=子尾[番]
            置く子(rnd(-8,8),6,rnd(-8,8))
            子コ[番]=仮
            子尾[番]=仮2
        if 面==21:
            k=count(コx)
            for m in range(count(コx)):
                if abs(コx[k]-子x[番])<1.5:
                    if abs(コz[k]-子z[番])<1.5 and abs(コy[k]-子y[番])<1.9:
                        子コ[番]+=コ値[k]
                        if 番<=人:
                            音('get',2)
                        remove(コx,k)
                        remove(コy,k)
                        remove(コz,k)
                        remove(コ値,k)
                k-=1
    else:
        仮=-11
        if 面==12:
            仮=-28
        if 子y[番]<仮:
            だつらく(番)

@warp
def だつらく(だれ):
    if 子死[だれ]==0:
        子死[だれ]=1
        最後=だれ
        if だれ<=人:
            順位[だれ]=残
            自残-=1
            言う(join('だつらく… ',join(残,'位')),'',2)
            音('lose',9)
        残-=1

@warp
def 審判():
    """この面が おわったか"""
    仮=0
    if 種別==1:
        仮2=通る
        if 残<仮2:
            仮2=残
        if 着数>=仮2 or 経>150:
            仮=1
    elif 種別==4:
        if 経>=面秒[面]:
            仮=1
    elif 種別==3:
        if 残<=通る or 経>75:
            仮=1
    else:
        if 残<=通る or 経>150 or 通る>1 and 経>80:
            仮=1
    if 仮==1:
        合格を決める()

@warp
def 合格を決める():
    if 残==0:
        子死[最後]=0
        残=1
        番=最後
        置く子(0,3,0)
        if 最後<=人:
            自残+=1
            順位[最後]=1
    番=1
    for i in range(100):
        合[番]=1-子死[番]
        if 種別==1 or 面==21:
            合[番]=0
        if 面==22:
            合[番]=子尾[番]*(1-子死[番])
        番+=1
    if 種別==1 or 面==21:
        k=0
        仮2=通る
        if 残<仮2:
            仮2=残
        while k<仮2:
            q=0
            仮=99999
            番=1
            for i in range(100):
                if 子死[番]==0 and 合[番]==0:
                    if 種別==1:
                        仮a=子z[番]
                        if 子順[番]>0:
                            仮a=子順[番]-9999
                    else:
                        仮a=0-子コ[番]
                    if 仮a<仮:
                        仮=仮a
                        q=番
                番+=1
            合[q]=1
            k+=1
            if q<=人:
                順位[q]=k
    if 回==4 and 練==0 and 残>1:
        仮=99999
        番=1
        for i in range(100):
            if 合[番]==1:
                合[番]=0
                if abs(子x[番])+abs(子z[番])<仮:
                    仮=abs(子x[番])+abs(子z[番])
                    q=番
            番+=1
        合[q]=1
    k=0
    番=1
    for i in range(100):
        if 合[番]==1:
            k+=1
            最後=番
        番+=1
    番=1
    自残=0
    for i in range(100):
        if 子死[番]==0 and 合[番]==0:
            子死[番]=1
            if 番<=人:
                q=k+1
                if 種別==1:
                    j=1
                    for m in range(100):
                        if 子死[j]==0 and 合[j]==0 and 子z[j]<子z[番]:
                            q+=1
                        j+=1
                順位[番]=q
        番+=1
    番=1
    for i in range(人):
        if 合[番]==1:
            自残+=1
            if not 種別==1:
                順位[番]=k
        番+=1
    残=k
    相=4
    相t=0
    if 残==1 and (回==4 or 練>0):
        勝=最後
        if 最後<=人:
            言う('ゆうしょう！ きみが 王様だ！','',9)
        else:
            言う('王様が 決まった！','',9)
        音('win',5)
    elif 自残>0:
        言う(join('ごうかく！ のこり ',join(残,'人')),'',9)
        音('win',5)
    else:
        言う('ざんねん！ ここまで','',9)
        音('lose',5)

@warp
def 音を待つ():
    番=1
    for i in range(count(音時)):
        if 音時[番]>0:
            音時[番]-=1
        番+=1

@warp
def 一歩():
    コマ番+=1
    時+=0.03333
    相t+=0.03333
    文t-=0.03333
    音を待つ()
    if key('z'):
        if 自押==0:
            自動=1-自動
            自押=1
    else:
        自押=0
    if 相==1:
        if 相t>3.2 or 相t>0.7 and key('space'):
            相=2
            相t=0
            前秒=0
    elif 相==2:
        if not floor(相t)==前秒 or 相t<0.05:
            前秒=floor(相t)
            音('ui',2)
        if 相t>=3:
            相=3
            相t=0
            経=0
            言う('スタート！','',1)
            音('form',2)
    elif 相==3:
        経+=0.03333
        面の動き()
        if 揺れ>0:
            揺れ-=1
    elif 相t>4:
        相=5
    if 相>1:
        箱を動かす()
        玉を動かす()
        k=1
        for i in range(count(棒x)):
            棒角[k]+=棒速[k]/30
            k+=1
        品番見=0
        番=1
        for i in range(100):
            if 子死[番]==0:
                if 品番見==0:
                    品番見=番
                if 相==3:
                    if 番<=人 and 自動==0:
                        キーで動く()
                    elif (番+コマ番)%3==0 and 子順[番]==0:
                        考える()
                一人()
                if 相==3:
                    危ない()
                    落ちた()
                elif 子y[番]<-40:
                    子y[番]=-40
                    子vy[番]=0
            番+=1
        押しあう()
        if 相==3:
            審判()
            if 種別==2 or 種別==4:
                if 経>5 and count(品x)<2 and rnd(1,130)==1:
                    仮x=rnd(-13,13)
                    仮z=rnd(-13,13)
                    見る(仮x,仮z,9)
                    if 見高>-9:
                        品を置く(仮x,見高+0.2,仮z)
    粒を動かす()
    k=count(雷t)
    for i in range(count(雷t)):
        雷t[k]-=1
        if 雷t[k]<=0:
            remove(雷x,k)
            remove(雷y,k)
            remove(雷z,k)
            remove(雷t,k)
        k-=1
'''
LOGIC=LOGIC.replace('    扉を決める()\n    #EMPTY#','    扉を決める()\n    風元=図風[面]\n    風数=図風[面+1]-風元\n    格半=面格半[面]\n    格層=面格層[面]\n    王跳=0\n'+'\n'.join(f'    empty({q})' for q in ('玉x 玉y 玉z 玉0x 玉0y 玉0z 玉r 玉種 玉a 玉b 玉vx 玉vz 玉転 棒x 棒y 棒z 棒長 棒速 棒角 品x 品y 品z 品t 割れ 波z 波速 波低 波形 印x 印z 印r 印t 輪x 輪z 輪r 輪v コx コy コz コ値 雷x 雷y 雷z 雷t 粒x 粒y 粒z 粒vx 粒vy 粒vz 粒大 粒t 粒T 粒色 粒g').split()))
LOGIC=LOGIC.replace('#BDEL#','\n'.join(f'    remove({q},番)' for q in '玉x 玉y 玉z 玉0x 玉0y 玉0z 玉r 玉種 玉a 玉b 玉vx 玉vz 玉転'.split()))
LOGIC=LOGIC.replace("        命文=letter(命色,'あ青黄緑紫橙')\n",'')
# ================= 絵 =================
DRAW='''
@flag
def はじめ():
    hide()
    size(100)
    clear_effects()

@receive('描く')
def 描く():
    描く本体()

@warp
def 絵(え,X,Y,おおきさ):
    if X>左端-12 and X<右端+12 and Y>-200 and Y<200:
        costume('big')
        size(100)
        goto(X,Y)
        costume(え)
        size(おおきさ)
        stamp()

@warp
def 点(X,Y,Z):
    """世界の点 → 画面の (px,py)。深=前への きょり、pk=1m の大きさ"""
    奥=cz-Z
    低=Y-cy
    深=奥*cs-低*sn
    if 深<0.8:
        深=0.8
    pk=拡/深
    px=中+(X-cx)*pk
    py=(低*cs+奥*sn)*pk

@warp
def 台形(XA,XB,YA,YB,XC,XD,YC,YD,いろ):
    """線 (XA,YA)-(XB,YB) から (XC,YC)-(XD,YD) まで 横の線で ぬりつぶす"""
    仮h=abs(YC-YA)
    if abs(YD-YB)>仮h:
        仮h=abs(YD-YB)
    始=0
    終=1
    if YA==YB and YC==YD and 仮h>1:
        # 画面の外は ぬらない
        if YA<-186:
            始=(-186-YA)/(YC-YA)
        if YA>186:
            始=(186-YA)/(YC-YA)
        if YC<-186:
            終=(-186-YA)/(YC-YA)
        if YC>186:
            終=(186-YA)/(YC-YA)
    段数=floor(仮h*(終-始)/2.6)+1
    if 段数>150:
        段数=150
    pen_color(いろ)
    pen_size(3.8)
    q0=始+(終-始)*0.5/段数
    for i in range(段数):
        yl=YA+(YC-YA)*q0
        yr=YB+(YD-YB)*q0
        if yl<182 and yl>-182 or yr<182 and yr>-182:
            xl=XA+(XC-XA)*q0+1.8
            xr=XB+(XD-XB)*q0-1.8
            if xl<左端:
                xl=左端
            if xr>右端:
                xr=右端
            if xr>=xl:
                goto(xl,yl)
                pen_down()
                goto(xr,yr)
                pen_up()
        q0+=(終-始)/段数

@warp
def 上面():
    """箱の上。近くは 市松もよう。x0..x1, 近z..遠z, 高さは 近y..遠y"""
    仮a=cz-1.5
    if 近z>仮a:
        近y+=(遠y-近y)*(近z-仮a)/(近z-遠z)
        近z=仮a
    点(x0,近y,近z)
    p1=px
    p2=中+(x1-cx)*pk
    p5=py
    pkn=pk
    点(x0,遠y,遠z)
    p3=px
    p4=中+(x1-cx)*pk
    p6=py
    if p6>p5 and p5<185 and p6>-185 and (p2>左端 or p4>左端) and (p1<右端 or p3<右端):
        台形(p1,p2,p5,p5,p3,p4,p6,p6,色A[色番])
        if pkn>8 and 格あり==1:
            市松()

@warp
def 市松():
    """こい色の ますを かさねて ぬる"""
    升z=近z
    升n=floor((0-近z)/格子)
    勾=0
    if 近z-遠z>0.01:
        勾=(遠y-近y)/(近z-遠z)
    while 升z>遠z+0.05:
        次z=0-(升n+1)*格子
        if 次z<遠z:
            次z=遠z
        点(0,近y+(近z-升z)*勾,升z)
        pa=pk
        ya=py
        点(0,近y+(近z-次z)*勾,次z)
        if pk<7:
            升z=遠z
        elif ya<185 and py>-185:
            升m=floor(x0/格子)
            if (升m+升n)%2==1:
                升m+=1
            while 升m*格子<x1:
                xa=升m*格子
                xb=xa+格子
                if xa<x0:
                    xa=x0
                if xb>x1:
                    xb=x1
                仮p=中+(xa-cx)*pa
                仮q=中+(xb-cx)*pa
                if 仮q>左端-60 and 仮p<右端+60:
                    台形(仮p,仮q,ya,ya,中+(xa-cx)*pk,中+(xb-cx)*pk,py,py,色B[色番])
                升m+=2
        if 升z>遠z:
            升z=次z
        升n+=1

@warp
def 箱の絵(b):
    k=箱種[b]
    色番=箱色[b]
    if 箱丸[b]==1:
        丸の絵(b)
    else:
        x0=箱x[b]-箱w[b]
        x1=箱x[b]+箱w[b]
        近z=箱z[b]+箱d[b]
        遠z=箱z[b]-箱d[b]
        近y=箱上[b]
        遠y=近y
        if k==4:
            遠y=近y+箱d[b]*2*箱a[b]
        if k==15 and 箱t[b]>0:
            x0+=rnd(-5,5)/100
        if k==11 or k==17:
            ななめの絵(b)
        else:
            底=箱上[b]-箱厚[b]
            if 底<溶:
                底=溶
            if 遠y>溶:
                # よこの面
                if (x1<cx-1 or x0>cx+1) and 近y-底>0.6 and 格==0:
                    仮x=x1
                    if x0>cx+1:
                        仮x=x0
                    仮z=近z
                    if 仮z>cz-1.5:
                        仮z=cz-1.5
                    点(仮x,近y,仮z)
                    p1=px
                    p2=py
                    点(仮x,遠y,遠z)
                    p3=px
                    p4=py
                    点(仮x,底,仮z)
                    p5=px
                    p6=py
                    点(仮x,底+遠y-近y,遠z)
                    if p1<p3:
                        台形(p1,p3,p2,p4,p5,px,p6,py,色D[色番])
                    else:
                        台形(p3,p1,p4,p2,px,p5,py,p6,色D[色番])
                if 近y>cy or 近y>=遠y:
                    格あり=1
                if 箱厚[b]>3 or k==8 or k==15:
                    格あり=0
                上面()
                格あり=1
                if 箱z[b]+箱d[b]<cz-1.5:
                    近z=箱z[b]+箱d[b]
                    点(x0,箱上[b],近z)
                    p1=px
                    p2=中+(x1-cx)*pk
                    p5=py
                    点(x0,底,近z)
                    if p5>-185 and py<185 and p2>左端 and p1<右端:
                        台形(p1,p2,p5,p5,px,中+(x1-cx)*pk,py,py,色C[色番])

@warp
def ななめの絵(b):
    """かたむく 橋と 大皿"""
    左傾=箱傾[b]
    奥傾=0
    if 箱種[b]==17:
        左傾=0-傾x
        奥傾=傾z
    ya=箱上[b]+(x0-箱x[b])*左傾
    yb=箱上[b]+(x1-箱x[b])*左傾
    if 近z>cz-1.5:
        近z=cz-1.5
    仮n=floor((近z-遠z)/格子+0.5)
    if 仮n<1:
        仮n=1
    仮c=(近z-遠z)/仮n
    升z=近z
    点(x0,ya-箱厚[b]-(升z-箱z[b])*奥傾,升z)
    p1=px
    p2=py
    点(x1,yb-箱厚[b]-(升z-箱z[b])*奥傾,升z)
    p3=px
    p4=py
    点(x0,ya-(升z-箱z[b])*奥傾,升z)
    p5=px
    p6=py
    点(x1,yb-(升z-箱z[b])*奥傾,升z)
    台形(p5,px,p6,py,p1,p3,p2,p4,色C[色番])
    m=0
    for j in range(仮n):
        p1=p5
        p2=p6
        p3=px
        p4=py
        升z-=仮c
        点(x0,ya-(升z-箱z[b])*奥傾,升z)
        p5=px
        p6=py
        点(x1,yb-(升z-箱z[b])*奥傾,升z)
        if m%2==0:
            台形(p1,p3,p2,p4,p5,px,p6,py,色A[色番])
        else:
            台形(p1,p3,p2,p4,p5,px,p6,py,色B[色番])
        m+=1

@warp
def 丸の絵(b):
    k=箱種[b]
    if k==9:
        点(箱x[b],箱上[b]-0.3,箱z[b])
        絵(join('pd',視点),px,py,箱w[b]*pk*2)
    elif k==12:
        点(箱x[b],箱上[b]-箱厚[b],箱z[b])
        絵('cy',px,py,箱w[b]*pk*2)
    else:
        半=箱w[b]
        # 前の まるい かべ
        仮a=-90
        点(箱x[b]-半,箱上[b],箱z[b])
        p1=px
        p2=py
        点(箱x[b]-半,箱上[b]-箱厚[b],箱z[b])
        p3=px
        p4=py
        for j in range(12):
            仮a+=15
            仮x=箱x[b]+半*sin(仮a)
            仮z=箱z[b]+半*cos(仮a)
            点(仮x,箱上[b],仮z)
            p5=px
            p6=py
            点(仮x,箱上[b]-箱厚[b],仮z)
            台形(p1-1.4,p5+1.4,p2,p6,p3-1.4,px+1.4,p4,py,色C[色番])
            p1=p5
            p2=p6
            p3=px
            p4=py
        # 上。z で うすく 切って ぬる
        仮n=floor(半/2)*2
        if 仮n<8:
            仮n=8
        仮c=半*2/仮n
        升z=箱z[b]+半
        点(箱x[b],箱上[b],升z)
        p1=px
        p2=px
        p5=py
        m=0
        for j in range(仮n):
            升z-=仮c
            仮=升z-箱z[b]
            仮=半*半-仮*仮
            if 仮<0:
                仮=0
            仮w=sqrt(仮)
            if 仮w<1.5 and j==0:
                仮w=1.5
            点(箱x[b]-仮w,箱上[b],升z)
            p3=px
            p4=中+(箱x[b]+仮w-cx)*pk
            if floor((m+m%2)/2)%2==0 or k==10:
                台形(p1,p2,p5,p5,p3,p4,py,py,色A[色番])
            else:
                台形(p1,p2,p5,p5,p3,p4,py,py,色B[色番])
            p1=p3
            p2=p4
            p5=py
            m+=1
        if k==10:
            仮a=時*箱a[b]*57.3
            for j in range(3):
                点(箱x[b]+sin(仮a)*半*0.92,箱上[b],箱z[b]+cos(仮a)*半*0.92)
                pen_color(色B[色番])
                pen_size(pk*0.8)
                goto(px,py)
                pen_down()
                点(箱x[b]-sin(仮a)*半*0.92,箱上[b],箱z[b]-cos(仮a)*半*0.92)
                goto(px,py)
                pen_up()
                仮a+=60
            pen_size(3)

@warp
def 円(X,Y,Z,おお,いろ,ふとさ):
    pen_color(いろ)
    pen_size(ふとさ)
    仮a=0
    for i in range(33):
        点(X+sin(仮a)*おお,Y,Z+cos(仮a)*おお)
        goto(px,py)
        pen_down()
        仮a+=11.25
    pen_up()
    pen_size(3)

@warp
def 入れる(id,どこ):
    """奥から じゅんに かくための 箱に 入れる"""
    仮=floor(どこ*2.4)+1
    if 仮<1:
        仮=1
    if 格層>1:
        仮=floor(仮/2.4)
    if 仮>300:
        仮=300
    次[id]=頭[仮]
    頭[仮]=id

@warp
def 段の分(Y):
    """きえるタイルは 下の段から かく"""
    段ず=0
    if 格層>1:
        段ず=floor(0.2-Y/9)*60
        if 段ず<0:
            段ず=0
        if 段ず>180:
            段ず=180

@warp
def ならべる():
    番=1
    for i in range(300):
        頭[番]=0
        番+=1
    番=1
    for i in range(count(粒x)):
        入れる(900+番,cz-粒z[番])
        番+=1
    番=1
    for i in range(100):
        if 子死[番]==0 or 子y[番]>-30 and 相==3 and 番<=人:
            仮z=cz-子z[番]
            if 仮z>1 and 仮z<95 and 子y[番]>溶-1:
                段の分(子y[番])
                入れる(番,仮z+段ず)
        番+=1
    番=1
    for i in range(count(品x)):
        if 品t[番]<=0 and cz-品z[番]<80 and cz-品z[番]>1:
            段の分(品y[番])
            入れる(700+番,cz-品z[番]+段ず)
        番+=1
    番=1
    for i in range(count(コx)):
        入れる(730+番,cz-コz[番])
        番+=1
    番=1
    for i in range(count(玉x)):
        if cz-玉z[番]>1 and cz-玉z[番]<100 and 玉y[番]>-20:
            if 玉y[番]<0:
                入れる(800+番,cz-玉z[番]+20)
            else:
                入れる(800+番,cz-玉z[番])
        番+=1
    番=1
    for i in range(count(棒x)):
        if cz-棒z[番]<90 and cz-棒z[番]>-12:
            k=0
            for j in range(12):
                入れる(840+番*12-12+k,cz-棒z[番]-cos(棒角[番])*(k-5.5)/6*棒長[番])
                k+=1
        番+=1
    番=1
    for i in range(風数):
        if cz-風z[風元+番]<80 and cz-風z[風元+番]>3:
            入れる(879+番,cz-風z[風元+番]+4)
        番+=1
    if 面==19:
        入れる(890,cz-王z)
    番=1
    for i in range(count(波z)):
        入れる(890+番,cz-波z[番]+0.6)
        番+=1
    番=箱数
    for i in range(箱数):
        if 箱種[番]>0:
            仮z=cz-箱z[番]
            if 仮z+箱d[番]>1.5 and 仮z-箱d[番]<105 and 箱上[番]>-28 and (視点==2 or 箱上[番]<子y[見る人]+2.4 or 箱z[番]<子z[見る人]+1.5 or 相==1):
                段の分(箱上[番]-0.1)
                入れる(300+番,仮z+箱d[番]+段ず+0.45*(箱厚[番]>2.9))
        番-=1

@warp
def 一つ():
    if 番<101:
        子の絵()
    elif 番<700:
        箱の絵(番-300)
    elif 番<730:
        k=番-700
        点(品x[k],品y[k]+1.1+sin(コマ番*8+k*40)*0.2,品z[k])
        絵('bx',px,py,pk*箱比)
    elif 番<800:
        k=番-730
        点(コx[k],コy[k],コz[k])
        仮=pk*コ比
        if コ値[k]>1:
            仮=仮*1.7
        絵('cn',px,py+pk*0.5,仮)
    elif 番<840:
        k=番-800
        if 玉種[k]==1:
            点(0,玉0y[k]+11.4,玉z[k])
            p1=px
            p2=py
            点(玉x[k],玉y[k],玉z[k])
            pen_color('#6a5a8a')
            pen_size(pk*0.3)
            goto(p1,p2)
            if p1>左端 and p1<右端 and px>左端 and px<右端:
                pen_down()
            goto(px,py)
            pen_up()
            pen_size(3)
        if 玉y[k]>玉r[k]*0.5:
            点(玉x[k],玉y[k]-玉r[k],玉z[k])
            if 玉種[k]>1 and 玉y[k]>=1:
                絵(join('sh',視点),px,py,pk*玉r[k]*2.1)
        点(玉x[k],玉y[k],玉z[k])
        rotstyle('all around')
        point(90+玉転[k])
        絵(join('ba',絵柄),px,py,pk*玉r[k]*2)
        point(90)
    elif 番<890 and 番>879:
        k=風元+番-879
        点(風d[k]*-8,風y[k]+3,風z[k]-4)
        仮=sin((時*1.5+風p[k])*57.3)
        絵('fn',px,py,pk*7)
        if 仮>0.15:
            pen_color('#ffffff')
            pen_size(3)
            for j in range(4):
                点(風d[k]*(rnd(-60,30)/10),風y[k]+rnd(3,40)/10,風z[k]-rnd(0,8))
                if px>左端 and px<右端-20 and px<220:
                    goto(px,py)
                    pen_down()
                    goto(px+風d[k]*14,py)
                    pen_up()
    elif 番<890:
        k=floor((番-840)/12)+1
        仮=((番-840)%12-5.5)/6
        仮a=仮*棒長[k]
        点(棒x[k]+sin(棒角[k])*(仮a-棒長[k]/11),棒y[k],棒z[k]+cos(棒角[k])*(仮a-棒長[k]/11))
        p1=px
        p2=py
        点(棒x[k]+sin(棒角[k])*(仮a+棒長[k]/11),棒y[k],棒z[k]+cos(棒角[k])*(仮a+棒長[k]/11))
        if p1>左端 and p1<右端 and px>左端 and px<右端 and abs(py)<200:
            色番=棒色[絵柄]+k%2
            pen_size(pk)
            pen_color(色C[色番])
            goto(p1,p2-pk*0.2)
            pen_down()
            goto(px,py-pk*0.2)
            pen_up()
            pen_size(pk*0.6)
            pen_color(色A[色番])
            goto(p1,p2+pk*0.2)
            pen_down()
            goto(px,py+pk*0.2)
            pen_up()
            pen_size(3)
    elif 番==890:
        点(王x,0.05,王z)
        絵(join('sh',視点),px,py,pk*9)
        点(王x,王y,王z)
        向く(王x-子x[見る人],王z-子z[見る人])
        絵(join('bs',向番),px,py,pk*王比)
        rotstyle('left-right')
        point(90)
    elif 番<900:
        k=番-890
        j=1
        for m in range(6):
            if letter(j,波形[k])=='1':
                x0=j*5-20
                x1=x0+4.95
                近z=波z[k]+0.65
                遠z=波z[k]-0.65
                近y=6
                色番=棒色[絵柄]+2
                if 波低[k]==1:
                    近y=1.6
                    色番=棒色[絵柄]
                遠y=近y
                点(x0,近y,近z)
                if 近z<cz-3:
                    p1=px
                    p2=中+(x1-cx)*pk
                    p5=py
                    点(x0,0,近z)
                    台形(p1,p2,p5,p5,px,中+(x1-cx)*pk,py,py,色C[色番])
                    格あり=0
                    上面()
                    格あり=1
            j+=1
    else:
        k=番-900
        点(粒x[k],粒y[k],粒z[k])
        仮=粒大[k]*pk*(1.5-粒t[k]/粒T[k]*0.6)
        if 仮>150:
            仮=150
        if 仮>0.8 and px>左端 and px<右端 and abs(py)<220:
            pen_size(仮)
            pen_color(粒色[k]+floor(25+粒t[k]/粒T[k]*170)*16777216)
            goto(px,py)
            pen_down()
            pen_up()
            pen_size(3)

@warp
def 向く(X,Z):
    """王の 顔の向き。5まいの写真と うらがえし"""
    if abs(Z)<0.01:
        仮=90
    else:
        仮=atan(X/Z)
    if Z>0:
        仮+=180
    向番=floor((仮-180)/45+0.5)%8
    rotstyle('left-right')
    if 向番>4:
        point(-90)
        向番=8-向番
    else:
        point(90)

@warp
def 子の絵():
    仮y=子y[番]
    仮s=子大[番]
    点(子x[番],仮y,子z[番])
    if px>左端-14 and px<右端+14 and py<230:
        仮a=px
        仮b=py
        仮k=pk
        if 子影[番]>-40 and 仮y-子影[番]<16:
            点(子x[番],子影[番]+0.03,子z[番])
            絵(join('sh',視点),px,py,pk*1.9*仮s)
        姿=0
        if 子飛[番]>0:
            姿=3
        elif 子着[番]==0:
            姿=1
        else:
            仮=abs(子vx[番])+abs(子vz[番])
            if 仮>2:
                姿=floor(子歩[番]*0.8)%2+1
                仮b+=abs(sin(子歩[番]*144))*0.16*仮k
        向番=floor((子向[番]-180)/45+0.5)%8
        if 子気[番]>0:
            rotstyle('all around')
            point(90+子転[番])
            仮b+=仮k*0.6
            if 向番>4:
                向番=8-向番
        else:
            rotstyle('left-right')
            if 向番>4:
                point(-90)
                向番=8-向番
            else:
                point(90)
        if 子効[番]==4:
            effect('BRIGHTNESS',-38)
        if 子効[番]==7:
            effect('GHOST',55)
        if 子尾[番]==1 and 向番>2:
            尾の絵()
        絵(join('m',join(子服[番],join('_',join(姿,向番)))),仮a,仮b,仮k*子比*仮s)
        if 子尾[番]==1 and 向番<3:
            尾の絵()
        clear_effects()
        if 番<=人:
            point(90)
            絵(join('mk',番),仮a,仮b+仮k*(2.9*仮s+sin(コマ番*9)*0.15),仮k*1.1)

@warp
def 尾の絵():
    仮=0-sin(子向[番])*0.95*仮k
    絵('tl0',仮a+仮,仮b+仮k*0.7,仮k*尾比)

@warp
def 空():
    """空と 雲"""
    if 分割==1:
        絵(join('sh_',絵柄),中,0,100)
    else:
        絵(join('sk',絵柄),0,0,100)
    if 溶>-90:
        仮=地平
        点(0,溶,cz-150)
        p5=py
        x0=左端
        台形(左端-2,右端+2,-181,-181,左端-2,右端+2,p5,p5,'#ff5a1f')
    else:
        番=1
        for i in range(16):
            仮z=雲z[番]
            仮z=(仮z-cz)%170
            点(雲x[番]+cx*0.8,cy-42-番%3*4,cz-170+仮z)
            絵('cl',px,py,pk*雲大[番])
            番+=1

@warp
def 景色(だれ):
    """だれ の うしろから見た けしきを かく"""
    見る人=だれ
    if 相==4 and 勝>0:
        見る人=勝
    elif 子死[だれ]==1:
        見る人をさがす()
    if 種別==1 or 種別==3:
        視点=1
        角度=20.4
        拡=350
        目x=子x[見る人]*0.75
        目y=子y[見る人]+9.4
        目z=子z[見る人]+14.5
        格子=3
        if 分割==1:
            拡=300
    else:
        視点=2
        角度=35
        拡=330
        仮=0.62
        仮2=23
        if 種別==4:
            仮=0.95
            仮2=18
        目x=子x[見る人]*仮
        目z=子z[見る人]*仮+仮2
        if 人==2 and 子死[1]==0 and 子死[2]==0:
            目x=(子x[1]+子x[2])/2*仮
            目z=(子z[1]+子z[2])/2*仮+仮2
        仮=子y[見る人]
        if 仮<-20:
            仮=-20
        目y=仮*0.6+18
        格子=4
    if 相==1:
        仮=相t/3
        if 仮>1:
            仮=1
        仮=仮*仮*(3-2*仮)
        if 視点==1:
            目z=ゴール+(目z-ゴール)*仮+12*(1-仮)
            目y=頂*(1-仮)+目y*仮+7*(1-仮)
            目x=目x*仮
        else:
            目y+=14*(1-仮)
            目z+=16*(1-仮)
    if 相==4 and 勝>0:
        目z=子z[勝]+11
        目y=子y[勝]+6
        目x=子x[勝]
        角度=20
    if 相==1 or カメラ初>0 or 相==4 and 相t<0.05 and 勝>0:
        眼x[だれ]=目x
        眼y[だれ]=目y
        眼z[だれ]=目z
        カメラ初-=1
    眼x[だれ]+=(目x-眼x[だれ])*0.21
    眼y[だれ]+=(目y-眼y[だれ])*0.16
    眼z[だれ]+=(目z-眼z[だれ])*0.25
    cx=眼x[だれ]
    cy=眼y[だれ]+sin(揺れ*180)*0.5
    cz=眼z[だれ]
    if 揺れ>0:
        cy+=rnd(-3,3)*揺れ/30
    sn=sin(角度)
    cs=cos(角度)
    pen_size(3)
    空()
    ならべる()
    rotstyle('left-right')
    箱番=300
    for i in range(300):
        番=頭[箱番]
        while 番>0:
            一つ()
            番=次[番]
        箱番-=1
    rotstyle('all around')
    point(90)
    clear_effects()
    番=1
    for i in range(count(輪r)):
        if 輪r[番]>0:
            円(輪x[番],0.4,輪z[番],輪r[番],'#ff5d8f',6)
        番+=1
    番=1
    for i in range(count(印x)):
        円(印x[番],0.1,印z[番],印r[番],'#ff3a3a',4)
        点(印x[番],印t[番]*34,印z[番])
        if py<200:
            pen_color('#ffb52e')
            pen_size(pk*4)
            goto(px,py+8)
            pen_down()
            pen_up()
            pen_color('#7a4a4a')
            pen_size(pk*2.8)
            goto(px,py)
            pen_down()
            pen_up()
            pen_size(3)
        番+=1
    番=1
    for i in range(count(雷t)):
        点(雷x[番],雷y[番],雷z[番])
        if px>左端 and px<右端 and abs(py)<200:
            pen_color('#fff6a0')
            pen_size(3)
            goto(px,py)
            pen_down()
            仮a=px
            for j in range(5):
                py+=pk*2.4
                goto(仮a+rnd(-10,10)*pk/12,py)
            pen_up()
        番+=1

@warp
def 見る人をさがす():
    """落ちた後は のこっている人を おうえん"""
    if 人==2 and 子死[3-見る人]==0:
        見る人=3-見る人
    else:
        if 応援==0 or 応援t<=0:
            応援t=150
            応援=0
        elif 子死[応援]==1:
            応援=0
        応援t-=1
        if 応援==0:
            仮=99999
            番=1
            for i in range(100):
                if 子死[番]==0:
                    if 種別==1 or 種別==3:
                        仮2=子z[番]
                        if 子順[番]>0:
                            仮2=9999
                    else:
                        仮2=rnd(1,9999)
                    if 仮2<仮:
                        仮=仮2
                        応援=番
                番+=1
        if 応援==0:
            応援=1
        見る人=応援

@warp
def 描く本体():
    pen_clear()
    clear_effects()
    rotstyle('all around')
    point(90)
    左端=-240
    右端=240
    中=0
    分割=0
    if 状態=='title':
        絵('title_bg',0,0,100)
        絵('title',0,72,100)
        if floor(こま*2)%3<2:
            絵('start',0,-120,100)
    elif 状態=='base':
        基地を描く()
    elif 状態=='help':
        絵('help',0,0,100)
    else:
        絵柄=面柄[面]
        if 人==2 and (種別==1 or 種別==3) and 相>1 and (子死[1]==0 or 子死[2]==0) and not(相==4 and 勝>0):
            分割=1
            左端=-240
            右端=-2
            中=-120
            景色(1)
            左端=2
            右端=240
            中=120
            景色(2)
            左端=-240
            右端=240
            中=0
            pen_color('#ffffff')
            pen_size(4)
            goto(0,-180)
            pen_down()
            goto(0,180)
            pen_up()
        else:
            景色(1)
        if 相==1:
            紹介()
        else:
            計器()
        if 状態=='pause':
            絵('pause',0,0,100)
        if 状態=='result':
            結果を描く()

@warp
def 紹介():
    絵('intro',0,-96,100)
    effect('BRIGHTNESS',-80)
    if 練>0:
        文(join('れんしゅう　',種名[種別]),0,-62,12,1)
    else:
        文(join(回名[回],join('　',種名[種別])),0,-60,12,1)
    文せまく(面名[面],0,-88,24,1,330)
    文せまく(面文[面],0,-112,12,1,330)
    文(join(通数,join('人 → ',join(通る,'人'))),0,-132,13,1)
    clear_effects()

@warp
def 計器():
    絵('top',0,164,100)
    effect('BRIGHTNESS',-80)
    if 種別==1:
        仮=通る
        if 通数<仮:
            仮=通数
        文(join('ゴール ',join(着数,join('/',仮))),0,165,15,1)
    elif 種別==4:
        仮=floor(面秒[面]-経+0.99)
        if 仮<0:
            仮=0
        文(join('のこり ',join(仮,'秒')),0,165,15,1)
    else:
        文(join('のこり ',join(残,'人')),0,165,15,1)
    clear_effects()
    if 種別==1:
        棒(-90,142,180,3,0,'#ffffff')
        番=100
        for i in range(100):
            if 子死[番]==0:
                仮=子z[番]/ゴール
                if 仮>1:
                    仮=1
                if 仮<0:
                    仮=0
                pen_size(3)
                pen_color('#ffffff')
                if 番==1:
                    pen_size(8)
                    pen_color('#ff5d8f')
                if 番==2 and 人==2:
                    pen_size(8)
                    pen_color('#28c7a5')
                if 番<=人 or 番%2==0:
                    goto(仮*180-90,142)
                    pen_down()
                    pen_up()
            番-=1
    elif 種別==4:
        if 面==22:
            太文(join('しっぽを 持っていれば 勝ちぬけ（',join(通る,'本）')),0,141,10,1,300)
        else:
            太文(join('多い人から ',join(通る,'人が 勝ちぬけ')),0,141,10,1,300)
    else:
        太文(join(通る,'人に なるまで'),0,141,10,1,300)
    if not 命文=='':
        絵('ms',0,108,100)
        台形(-88,88,118,118,-88,88,94,94,色A[色基+命色%10])
        太文(命文,0,107,18,1,170)
        if 命色<10:
            棒(-86,86,172,4,段t/段T,'#ffd23f')
    if 相==2 and 相t<3:
        仮=3-floor(相t)
        太文(仮,0,40,60*(1.4-相t%1*0.4),1,200)
    番=1
    for i in range(人):
        仮x=(番-1)*240-240
        絵('it',仮x+28,-152,100)
        仮=子品[番]
        if 子効[番]>0:
            仮=子効[番]
        if 仮>0:
            絵(join('p',仮),仮x+28,-152,100)
            if 子効[番]>0:
                仮2=子効t[番]/品秒[仮]
                棒(仮x+8,-172,40,3,仮2,'#ffd23f')
            elif 番==1:
                縁文('F',仮x+62,-160,12,0,60)
            else:
                縁文('B',仮x+62,-160,12,0,60)
        else:
            effect('BRIGHTNESS',-40)
            文('？',仮x+28,-152,24,1)
            clear_effects()
        if 人==2:
            縁文(join(番,'P'),仮x+10,-120,12,0,60)
        仮=''
        if 子死[番]==1:
            仮=join(順位[番],'位')
        elif 種別==1:
            if 子順[番]>0:
                仮=join(子順[番],'着')
            else:
                仮2=1
                k=1
                for j in range(100):
                    if 子死[k]==0 and (子順[k]>0 or 子z[k]<子z[番]):
                        仮2+=1
                    k+=1
                仮=join(仮2,'位')
        elif 面==21:
            仮=join(子コ[番],'まい')
        elif 面==22:
            if 子尾[番]==1:
                仮='しっぽ あり'
            else:
                仮='しっぽ なし'
        仮x=番*240+10
        if 人==1:
            仮x=240
        if 番==2 or 人==1:
            仮x=236
        else:
            仮x=-8
        太文(仮,仮x,-156,22,2,120)
        番+=1
    if 自残==0 and 相==3:
        縁文('おうえん中（P で やめる）',0,-158,11,1,220)
    if 自動==1:
        縁文('オート中（Z で もどす）',0,-174,11,1,220)
    if 回==1 and 相<4 and 経<7 and 自動==0:
        if 人==1:
            太文('矢印 走る　スペース ジャンプ　C とびこみ　F アイテム',0,-110,11,1,440)
        else:
            太文('WASD　スペース　C　F',-120,-100,10,1,220)
            太文('矢印　M　N　B',120,-100,10,1,220)
    if 文t>0:
        if not 文1=='':
            太文(文1,0,62,30,1,430)
        if not 文2=='':
            太文(文2,0,30,14,1,400)

@warp
def 結果を描く():
    絵('result',0,0,100)
    effect('BRIGHTNESS',-80)
    if よい順==1:
        文せまく('ゆうしょう！ 100人の 王様！',0,88,26,1,370)
    elif 練>0:
        文('れんしゅう おわり',0,88,26,1)
    else:
        文(join(よい順,'位'),0,88,30,1)
    仮y=44
    番=1
    for i in range(人):
        if 人==2:
            文(join(番,join('P　',join(順位[番],'位'))),0,仮y,16,1)
        else:
            文(join(順位[番],'位（100人の うち）'),0,仮y,15,1)
        仮y-=24
        番+=1
    if 練==0:
        文(join('すすんだ ところ　',回名[回]),0,仮y,14,1)
        仮y-=24
        文(join('ゆうしょう　',join(勝数,'回')),0,仮y,14,1)
        仮y-=24
    文(join('コイン ＋',join(もらい,join('（ぜんぶで ',join(金,'）')))),0,仮y,14,1)
    if 新服==1:
        文('「100人の王」の ふくを もらった！',0,仮y-24,13,1)
    clear_effects()
    縁文('スペースで もどる',0,-104,13,1,300)
    絵(join('m',join(着た[1],'_04')),-172,-70,95)
    if 人==2:
        絵(join('m',join(着た[2],'_04')),172,-70,95)

@warp
def 基地を描く():
    if 札==1:
        絵('title_bg',0,0,100)
        絵('title',-110,110,52)
        絵('menu',122,4,100)
        番=1
        for i in range(6):
            仮=99-(番-1)*38
            if 番==行:
                絵('row1',122,仮,100)
            else:
                絵('row0',122,仮,100)
            effect('BRIGHTNESS',-80)
            文(目次[番],122,仮+1,15,1)
            clear_effects()
            番+=1
        絵('sh1',-150,-118,70)
        絵(join('m',join(着た[1],'_04')),-150,-118,130)
        絵('sh1',-60,-118,70)
        絵(join('m',join(着た[2],'_04')),-60,-118,130)
        縁文('1P',-150,-138,12,1,50)
        縁文('2P',-60,-138,12,1,50)
        縁文(join('コイン ',join(金,join('　ゆうしょう ',join(勝数,'回')))),-105,-162,12,1,250)
    elif 札==2:
        絵('back2',0,0,100)
        縁文('← もどる（Q）',-232,163,12,0,100)
        縁文(join('れんしゅう　',join(人,'人で 遊ぶ（1 で かえる）')),-120,163,12,0,240)
        番=1
        for i in range(22):
            仮x=-172+floor((番-1)/11)*135
            仮=127-(番-1)%11*26
            if 番==選:
                絵('sr1',仮x,仮,100)
            else:
                絵('sr0',仮x,仮,100)
            effect('BRIGHTNESS',-80)
            文せまく(面名[番],仮x,仮,10,1,122)
            clear_effects()
            番+=1
        絵(join('st',選),136,62,40)
        縁文(面名[選],136,-22,14,1,190)
        縁文(面文[選],136,-44,10,1,196)
        縁文(種名[面種[選]],136,-66,11,1,190)
        絵('go',136,-118,100)
    else:
        絵('back2',0,0,100)
        縁文('← もどる（Q）',-232,163,12,0,100)
        縁文(join(服人,'P の ふくを えらび中（1 で かえる）'),-120,163,12,0,240)
        縁文(join('コイン ',金),234,163,12,2,130)
        番=1
        for i in range(60):
            仮x=(番-1)%10*47-211
            仮=121-floor((番-1)/10)*42
            if 番==服選:
                絵('fr1',仮x,仮,100)
            else:
                絵('fr0',仮x,仮,100)
            if 持ち[番]==0:
                effect('BRIGHTNESS',-55)
                effect('GHOST',35)
            絵(join('m',join(番,'_04')),仮x,仮-15,33)
            clear_effects()
            if 着た[1]==番:
                絵('mk1',仮x-14,仮+12,12)
            if 着た[2]==番:
                絵('mk2',仮x+14,仮+12,12)
            番+=1
        縁文(服名[服選],-226,-140,17,0,180)
        仮='着る（スペース）'
        if 着た[服人]==服選:
            仮='着ている'
        elif 持ち[服選]==0:
            if 服値[服選]<0:
                仮=join('5回 ゆうしょうで もらえる（いま ',join(勝数,'回）'))
            else:
                仮=join(服値[服選],' コインで 買う（スペース）')
        縁文(仮,230,-140,14,2,250)
'''
DRAW+='''
@warp
def 太文(ことば,X,Y,おおきさ,よせ,はば):
    """大事な 字は まわり全部に ふちを つける"""
    effect('BRIGHTNESS',-85)
    文せまく(ことば,X-1.6,Y,おおきさ,よせ,はば)
    文せまく(ことば,X+1.6,Y,おおきさ,よせ,はば)
    文せまく(ことば,X,Y+1.6,おおきさ,よせ,はば)
    文せまく(ことば,X,Y-2,おおきさ,よせ,はば)
    effect('BRIGHTNESS',0)
    文せまく(ことば,X,Y,おおきさ,よせ,はば)
'''
DRAW=DRAW.replace('+0.45*(箱厚[番]>2.9)','').replace('and not(相==4 and 勝>0)','and (相<4 or 勝==0)').replace("        仮x=番*240+10\n        if 人==1:\n            仮x=240\n",'').replace("        仮=地平\n        点(0,溶","        点(0,溶")
