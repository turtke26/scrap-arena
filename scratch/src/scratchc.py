"""Python風のソースを Scratch 3 のブロックに変換する小さなコンパイラ"""
import ast,hashlib
N,S,B=4,10,'b'
OPS={ # 名前: (opcode, [(入力名,型)], {フィールド})
 'goto':('motion_gotoxy',[('X',N),('Y',N)],{}),'point':('motion_pointindirection',[('DIRECTION',8)],{}),
 'show':('looks_show',[],{}),'hide':('looks_hide',[],{}),'size':('looks_setsizeto',[('SIZE',N)],{}),'clear_effects':('looks_cleargraphiceffects',[],{}),
 'wait':('control_wait',[('DURATION',5)],{}),'wait_until':('control_wait_until',[('CONDITION',B)],{}),'delete_this_clone':('control_delete_this_clone',[],{}),
 'speak':('text2speech_speakAndWaitBlock',[('WORDS',S)],{}),
 'stop_all_sounds':('sound_stopallsounds',[],{}),'pen_clear':('pen_clear',[],{}),'pen_down':('pen_penDown',[],{}),'pen_up':('pen_penUp',[],{}),'pen_size':('pen_setPenSizeTo',[('SIZE',N)],{}),'pitch':('sound_seteffectto',[('VALUE',N)],{'EFFECT':['PITCH',None]}),'volume':('sound_setvolumeto',[('VOLUME',N)],{}),'say':('looks_say',[('MESSAGE',S)],{}),'stamp':('pen_stamp',[],{}),'ask':('sensing_askandwait',[('QUESTION',S)],{}),
}
REP={'exp':'e ^','floor':'floor','abs':'abs','sqrt':'sqrt','sin':'sin','cos':'cos','atan':'atan','ln':'ln'}
class C:
  def __init__(s,sprite,gv,gl,lv,ll,msgs):
    s.sp=sprite;s.gv=gv;s.gl=gl;s.lv=lv;s.ll=ll;s.msgs=msgs;s.b={};s.n=0;s.procs={};s.args=();s.comments={};s.y=40
  def id(s):s.n+=1;return f'{s.sp}_{s.n}'
  def vid(s,n):
    if n in s.lv:return f'v_{s.sp}_{n}'
    if n in s.gv:return f'g_{n}'
    raise Exception(f'{s.sp}: 変数がない {n}')
  def lid(s,n):
    if n in s.ll:return f'l_{s.sp}_{n}'
    if n in s.gl:return f'gl_{n}'
    raise Exception(f'{s.sp}: リストがない {n}')
  def new(s,op,inputs=None,fields=None,shadow=False,mut=None):
    i=s.id();b={'opcode':op,'next':None,'parent':None,'inputs':inputs or {},'fields':fields or {},'shadow':shadow,'topLevel':False}
    if mut:b['mutation']=mut
    s.b[i]=b
    for v in b['inputs'].values():
      for q in v[1:]:
        if isinstance(q,str) and q in s.b:s.b[q]['parent']=i
    return i
  def slot(s,e,t):
    if t==B:return [2,s.boolean(e)]
    d='' if t==S else ('0' if t!=8 else '90')
    if isinstance(e,ast.Constant):return [1,[t,str(e.value)]]
    if isinstance(e,ast.UnaryOp) and isinstance(e.op,ast.USub) and isinstance(e.operand,ast.Constant):return [1,[t,str(-e.operand.value)]]
    if isinstance(e,ast.Name) and e.id not in s.args:return [3,[12,e.id,s.vid(e.id)],[t,d]]
    return [3,s.expr(e),[t,d]]
  ISB=(ast.Compare,ast.BoolOp)
  def boolean(s,e):
    if isinstance(e,ast.BoolOp):
      op='operator_and' if isinstance(e.op,ast.And) else 'operator_or';a=e.values[0]
      cur=s.boolean(a)
      for v in e.values[1:]:cur=s.new(op,{'OPERAND1':[2,cur],'OPERAND2':[2,s.boolean(v)]})
      return cur
    if isinstance(e,ast.UnaryOp) and isinstance(e.op,ast.Not):return s.new('operator_not',{'OPERAND':[2,s.boolean(e.operand)]})
    if isinstance(e,ast.Compare):
      o=e.ops[0];l,r=e.left,e.comparators[0]
      if isinstance(o,ast.In):
        if isinstance(r,ast.Name) and (r.id in s.gl or r.id in s.ll):return s.new('data_listcontainsitem',{'ITEM':s.slot(l,S)},{'LIST':[r.id,s.lid(r.id)]})
        return s.new('operator_contains',{'STRING1':s.slot(r,S),'STRING2':s.slot(l,S)})
      k={ast.Eq:('operator_equals',0),ast.NotEq:('operator_equals',1),ast.Lt:('operator_lt',0),ast.GtE:('operator_lt',1),ast.Gt:('operator_gt',0),ast.LtE:('operator_gt',1)}[type(o)]
      q=s.new(k[0],{'OPERAND1':s.slot(l,S),'OPERAND2':s.slot(r,S)})
      return s.new('operator_not',{'OPERAND':[2,q]}) if k[1] else q
    if isinstance(e,ast.Call):
      f=e.func.id
      if f=='key':
        m=s.new('sensing_keyoptions',{},{'KEY_OPTION':[e.args[0].value,None]},True);return s.new('sensing_keypressed',{'KEY_OPTION':[1,m]})
      if f=='mousedown':return s.new('sensing_mousedown')
      if f=='touching':
        m=s.new('sensing_touchingobjectmenu',{},{'TOUCHINGOBJECTMENU':[e.args[0].value,None]},True);return s.new('sensing_touchingobject',{'TOUCHINGOBJECTMENU':[1,m]})
    raise Exception('真偽ではない式 '+ast.dump(e)[:200])
  def expr(s,e):
    if isinstance(e,ast.Name):return s.new('argument_reporter_string_number',{},{'VALUE':[e.id,None]})
    if isinstance(e,ast.BinOp):
      op,a,b={ast.Add:('operator_add','NUM1','NUM2'),ast.Sub:('operator_subtract','NUM1','NUM2'),ast.Mult:('operator_multiply','NUM1','NUM2'),ast.Div:('operator_divide','NUM1','NUM2'),ast.Mod:('operator_mod','NUM1','NUM2')}[type(e.op)]
      return s.new(op,{a:s.slot(e.left,N),b:s.slot(e.right,N)})
    if isinstance(e,ast.UnaryOp):return s.new('operator_subtract',{'NUM1':[1,[4,'0']],'NUM2':s.slot(e.operand,N)})
    if isinstance(e,ast.Subscript):return s.new('data_itemoflist',{'INDEX':s.slot(e.slice,7)},{'LIST':[e.value.id,s.lid(e.value.id)]})
    if isinstance(e,ast.Call):
      f=e.func.id;a=e.args
      if f in REP:return s.new('operator_mathop',{'NUM':s.slot(a[0],N)},{'OPERATOR':[REP[f],None]})
      if f=='answer':return s.new('sensing_answer')
      if f in('mousex','mousey'):return s.new('sensing_'+f)
      if f=='rnd':return s.new('operator_random',{'FROM':s.slot(a[0],N),'TO':s.slot(a[1],N)})
      if f=='join':return s.new('operator_join',{'STRING1':s.slot(a[0],S),'STRING2':s.slot(a[1],S)})
      if f=='letter':return s.new('operator_letter_of',{'LETTER':s.slot(a[0],6),'STRING':s.slot(a[1],S)})
      if f=='strlen':return s.new('operator_length',{'STRING':s.slot(a[0],S)})
      if f=='find':return s.new('data_itemnumoflist',{'ITEM':s.slot(a[1],S)},{'LIST':[a[0].id,s.lid(a[0].id)]})
      if f=='count':return s.new('data_lengthoflist',{},{'LIST':[a[0].id,s.lid(a[0].id)]})
    raise Exception('式がわからない '+ast.dump(e)[:200])
  def menu(s,e,op,field):
    if isinstance(e,ast.Constant):return [1,s.new(op,{},{field:[str(e.value),None]},True)]
    m=s.new(op,{},{field:['',None]},True)
    return [3,[12,e.id,s.vid(e.id)],m] if isinstance(e,ast.Name) and e.id not in s.args else [3,s.expr(e),m]
  def body(s,st):
    ids=[s.stmt(x) for x in st];ids=[i for i in ids if i]
    for a,b in zip(ids,ids[1:]):s.b[a]['next']=b;s.b[b]['parent']=a
    return ids[0] if ids else None
  def sub(s,st):
    i=s.body(st);return {} if i is None else {'SUBSTACK':[2,i]}
  def setv(s,name,e):return s.new('data_setvariableto',{'VALUE':s.slot(e,S)},{'VARIABLE':[name,s.vid(name)]})
  def stmt(s,x):
    if isinstance(x,ast.Pass):return None
    if isinstance(x,ast.Expr) and isinstance(x.value,ast.Constant):return None
    if isinstance(x,ast.Assign):
      t=x.targets[0]
      if isinstance(t,ast.Subscript):return s.new('data_replaceitemoflist',{'INDEX':s.slot(t.slice,7),'ITEM':s.slot(x.value,S)},{'LIST':[t.value.id,s.lid(t.value.id)]})
      return s.setv(t.id,x.value)
    if isinstance(x,ast.AugAssign):
      n=x.target;v=x.value
      if isinstance(n,ast.Subscript):return s.new('data_replaceitemoflist',{'INDEX':s.slot(n.slice,7),'ITEM':s.slot(ast.BinOp(left=n,op=x.op,right=v),S)},{'LIST':[n.value.id,s.lid(n.value.id)]})
      if isinstance(x.op,ast.Sub):
        v=ast.UnaryOp(op=ast.USub(),operand=v)
      elif not isinstance(x.op,ast.Add):return s.setv(n.id,ast.BinOp(left=n,op=x.op,right=v))
      return s.new('data_changevariableby',{'VALUE':s.slot(v,N)},{'VARIABLE':[n.id,s.vid(n.id)]})
    if isinstance(x,ast.If):
      inp={'CONDITION':[2,s.boolean(x.test)]};inp.update(s.sub(x.body))
      if x.orelse:
        i=s.body(x.orelse)
        if i:inp['SUBSTACK2']=[2,i]
        return s.new('control_if_else',inp)
      return s.new('control_if',inp)
    if isinstance(x,ast.While):
      if isinstance(x.test,ast.Constant):return s.new('control_forever',s.sub(x.body))
      neg=x.test.operand if isinstance(x.test,ast.UnaryOp) and isinstance(x.test.op,ast.Not) else ast.UnaryOp(op=ast.Not(),operand=x.test)
      inp={'CONDITION':[2,s.boolean(neg)]};inp.update(s.sub(x.body));return s.new('control_repeat_until',inp)
    if isinstance(x,ast.For):
      inp={'TIMES':s.slot(x.iter.args[0],6)};inp.update(s.sub(x.body));return s.new('control_repeat',inp)
    if isinstance(x,ast.Expr) and isinstance(x.value,ast.Call):return s.call(x.value)
    raise Exception('文がわからない '+ast.dump(x)[:200])
  def call(s,c):
    f=c.func.id;a=c.args
    if f=='stop_say':return s.new('looks_say',{'MESSAGE':[1,[10,'']]})
    if f in OPS:
      op,ins,fl=OPS[f];return s.new(op,{n:s.slot(q,t) for (n,t),q in zip(ins,a)},dict(fl))
    if f=='costume':return s.new('looks_switchcostumeto',{'COSTUME':s.menu(a[0],'looks_costume','COSTUME')})
    if f=='backdrop':return s.new('looks_switchbackdropto',{'BACKDROP':s.menu(a[0],'looks_backdrops','BACKDROP')})
    if f=='effect':return s.new('looks_seteffectto',{'VALUE':s.slot(a[1],N)},{'EFFECT':[a[0].value,None]})
    if f=='layer':return s.new('looks_gotofrontback',{},{'FRONT_BACK':[a[0].value,None]})
    if f=='rotstyle':return s.new('motion_setrotationstyle',{},{'STYLE':[a[0].value,None]})
    if f in('sound','sound_wait'):return s.new('sound_play' if f=='sound' else 'sound_playuntildone',{'SOUND_MENU':s.menu(a[0],'sound_sounds_menu','SOUND_MENU')})
    if f in('broadcast','broadcast_wait'):
      m=a[0].value;s.msgs.add(m);return s.new('event_broadcast' if f=='broadcast' else 'event_broadcastandwait',{'BROADCAST_INPUT':[1,[11,m,'m_'+m]]})
    if f=='clone':return s.new('control_create_clone_of',{'CLONE_OPTION':[1,s.new('control_create_clone_of_menu',{},{'CLONE_OPTION':['_myself_',None]},True)]})
    if f=='stop':
      return s.new('control_stop',{},{'STOP_OPTION':[a[0].value,None]},mut={'tagName':'mutation','children':[],'hasnext':'true' if a[0].value.startswith('other') else 'false'})
    if f=='add':return s.new('data_addtolist',{'ITEM':s.slot(a[1],S)},{'LIST':[a[0].id,s.lid(a[0].id)]})
    if f=='empty':return s.new('data_deletealloflist',{},{'LIST':[a[0].id,s.lid(a[0].id)]})
    if f=='insert':return s.new('data_insertatlist',{'INDEX':s.slot(a[1],7),'ITEM':s.slot(a[2],S)},{'LIST':[a[0].id,s.lid(a[0].id)]})
    if f=='remove':return s.new('data_deleteoflist',{'INDEX':s.slot(a[1],7)},{'LIST':[a[0].id,s.lid(a[0].id)]})
    if f=='pen_color':
      e=a[0]
      if isinstance(e,ast.Constant) and not isinstance(e.value,str):e=ast.BinOp(left=e,op=ast.Add(),right=ast.Constant(value=0)) # すきとおった色は数で書く
      i=[1,[9,e.value]] if isinstance(e,ast.Constant) and str(e.value)[0]=='#' else [3,s.slot(e,N)[1],[9,'#000000']]
      return s.new('pen_setPenColorToColor',{'COLOR':i})
    if f in('showlist','hidelist'):return s.new('data_'+f,{},{'LIST':[a[0].id,s.lid(a[0].id)]})
    if f in('showvar','hidevar'):return s.new('data_'+('show' if f=='showvar' else 'hide')+'variable',{},{'VARIABLE':[a[0].id,s.vid(a[0].id)]})
    if f in s.procs:
      code,ids,warp=s.procs[f]
      return s.new('procedures_call',{i:s.slot(q,S) for i,q in zip(ids,a)},mut={'tagName':'mutation','children':[],'proccode':code,'argumentids':__import__('json').dumps(ids),'warp':warp})
    raise Exception(f'{s.sp}: ブロックがない {f}')
  def compile(s,src):
    fs=[f for f in (ast.parse(src) if isinstance(src,str) else src).body if isinstance(f,ast.FunctionDef)]
    for f in fs:
      d=f.decorator_list[0] if f.decorator_list else None
      if d is None or (isinstance(d,ast.Name) and d.id=='warp'):
        n=[a.arg for a in f.args.args];s.procs[f.name]=(f.name+''.join(' %s' for _ in n),[f'{s.sp}_{f.name}_{q}' for q in n],'true' if d is not None else 'false')
    for f in fs:
      d=f.decorator_list[0] if f.decorator_list else None;doc=ast.get_docstring(f);n0=s.n;s.args=()
      if f.name in s.procs:
        code,ids,warp=s.procs[f.name];s.args=tuple(a.arg for a in f.args.args);J=__import__('json').dumps
        reps=[s.new('argument_reporter_string_number',{},{'VALUE':[a,None]},True) for a in s.args]
        pr=s.new('procedures_prototype',{i:[1,r] for i,r in zip(ids,reps)},shadow=True,mut={'tagName':'mutation','children':[],'proccode':code,'argumentids':J(ids),'argumentnames':J(list(s.args),ensure_ascii=False),'argumentdefaults':J(['']*len(ids)),'warp':warp})
        hat=s.new('procedures_definition',{'custom_block':[1,pr]})
      elif isinstance(d,ast.Name) and d.id=='flag':hat=s.new('event_whenflagclicked')
      elif d.func.id=='receive':
        m=d.args[0].value;s.msgs.add(m);hat=s.new('event_whenbroadcastreceived',{},{'BROADCAST_OPTION':[m,'m_'+m]})
      i=s.body(f.body)
      if i:s.b[hat]['next']=i;s.b[i]['parent']=hat
      h=s.b[hat];h['topLevel']=True;h['x']=40;h['y']=s.y;ys=s.y;s.y+=260+sum(isinstance(q,ast.stmt) for q in ast.walk(f))*70
      if doc:
        cid=s.id();h['comment']=cid;s.comments[cid]={'blockId':hat,'x':520,'y':ys,'width':300,'height':120,'minimized':False,'text':doc}
    return s.b
