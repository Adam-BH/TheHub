import json,subprocess,html,os
INK,RED,BLU,GRN,GLD,GRY='#1F1A14','#8E2B22','#2C5664','#3B6B45','#9A6B1A','#7A7062'
FILL=['#F3D3CC','#CFE0E6','#D5E6D3','#F4E2B8','#E4D8EE','#E5E1D6']
e=lambda s:html.escape(str(s),quote=False)
def T(x,y,t,s=11,a='middle',c=INK,w=400,f='s',extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}" text-anchor="{a}" fill="{c}" font-weight="{w}" class="{f}" {extra}>{e(t)}</text>'
def svg(w,h,b,cls=''):return f'<svg class="fig {cls}" viewBox="0 0 {w} {h:.0f}" role="img">{b}</svg>'
def arrow(x1,y1,x2,y2,c=INK,w=1.4,dash=''):
    import math
    a=math.atan2(y2-y1,x2-x1);L=7
    p=' '.join(f'{x2-L*math.cos(a+d):.1f},{y2-L*math.sin(a+d):.1f}' for d in(.42,-.42))
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2-4*math.cos(a):.1f} {y2-4*math.sin(a):.1f}" stroke="{c}" stroke-width="{w}" fill="none" {"stroke-dasharray=%s"%repr(dash) if dash else ""}/><polygon points="{x2:.1f},{y2:.1f} {p}" fill="{c}"/>'
def box(x,y,w,h,t,sub=None,fill='#fff',c=INK,s=11.5,r=5):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="1.3"/>'
    L=t.split('\n');S=(sub or '').split('\n') if sub else []
    n=len(L)*(s+2)+len(S)*(s);yy=y+h/2-n/2+s*.92
    for l in L:o+=T(x+w/2,yy,l,s,w=600);yy+=s+2
    for l in S:o+=T(x+w/2,yy,l,s-1.8,c='#4a4338');yy+=s
    return o
SHORT={'SysTick':'Sys','USART1':'US1','EXTI0':'E0','EXTI1':'E1','EXTI2':'E2','EXTI4':'E4','Int0':'I0','Int1':'I1','Int2':'I2'}
def sim(irq,fin):
    """irq=[(nom,pre,sub,dur,clr,[ev])]"""
    I=[dict(nom=n,pre=p,sub=s,dur=d,clr=c,ev=v) for n,p,s,d,c,v in irq]
    js=f"const n=require({json.dumps(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sim.js'))});console.log(JSON.stringify(n({json.dumps(I)},{fin})))"
    return json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout)
def chrono(irq,fin,t0=0,w=720,step=10,nums=True,lab=86,skip=(),note=None,end=None):
    """dessine évènements + ligne CPU, calculés par le moteur"""
    r=sim(irq,end or fin);X=lambda t:lab+(t-t0)*(w-lab-8)/(fin-t0);o='';y=6;rows=len(irq);H=26
    lost={(i,t) for i,t in r['lost']}
    yc=y+rows*H+8
    for t in range(t0,fin+1,step):
        o+=f'<path d="M{X(t):.1f} {y}V{yc+34}" stroke="#d9d2c2" stroke-width=".7"/>'
    for i,q in enumerate(irq):
        yy=y+i*H+H-4
        o+=f'<rect x="2" y="{yy-17}" width="11" height="13" fill="{FILL[i%6]}" stroke="{INK}" stroke-width=".8"/>'+T(18,yy-6,q[0],11.5,'start',w=600)
        o+=f'<path d="M{lab} {yy}H{w-6}" stroke="{INK}" stroke-width=".9"/>'
        for t in q[5]:
            if t>fin:continue
            l=(i,t) in lost;c='#9b9282' if l else INK
            o+=arrow(X(t),yy,X(t),yy-18,c,1.8)
            if l:o+=f'<path d="M{X(t)-5:.1f} {yy-13}l10 8m0 -8l-10 8" stroke="{RED}" stroke-width="1.5"/>'
            near=X(t)>w-26;o+=T(X(t)+(-4 if near else 7.5 if l else 3.5)-(4 if near and l else 0),yy-9,t,8.5,'end' if near else 'start',c='#6b6253' if l else c,f='m')
    o+=T(2,yc+17,'CPU',11.5,'start',w=700)
    bounds=[]
    for s in r['seg']:
        a,b=max(s['a'],t0),min(s['b'],fin)
        if b<=a:continue
        k=s['k'];isr=k=='ISR';f=FILL[s['i']%6] if isr else {'PUSH':'#fff','POP':'#fff','TC':'#DDD7C8'}[k]
        o+=f'<rect x="{X(a):.1f}" y="{yc}" width="{X(b)-X(a):.1f}" height="26" fill="{f}" stroke="{INK}" stroke-width="{1.3 if isr else .9}"/>'
        if k in('PUSH','POP'):o+=f'<path d="M{X(a):.1f} {yc+26}L{X(b):.1f} {yc}" stroke="#bdb39e" stroke-width=".8"/>' if k=='PUSH' else f'<path d="M{X(a):.1f} {yc}L{X(b):.1f} {yc+26}" stroke="#bdb39e" stroke-width=".8"/>'
        if s.get('cut') and not isr:o+=f'<path d="M{X(b)-3:.1f} {yc-3}v32" stroke="{RED}" stroke-width="2"/>'
        W=X(b)-X(a);lb=irq[s['i']][0] if isr else k;z=10 if W>len(lb)*6.4 else max(6.2,W/len(lb)/.64)
        if W<11:pass
        elif W<len(lb)*4.1:o+=f'<text transform="translate({(X(a)+X(b))/2+3:.1f} {yc+24}) rotate(-90)" font-size="8" font-weight="600">{e(SHORT.get(lb,lb[:4]))}</text>'
        else:o+=T((X(a)+X(b))/2,yc+17,lb,z,w=700 if isr else 500)
        bounds+= [a,b]
    if nums:
        bs=sorted(set(bounds));lastx=[-99,-99]
        for b in bs:
            for lv in(0,1):
                if X(b)-lastx[lv]>(17 if b>=100 else 12.5):
                    o+=f'<path d="M{X(b):.1f} {yc+26}v{4+lv*9}" stroke="{INK}" stroke-width=".7"/>'+T(X(b),yc+38+lv*9.5,b,8.5,f='m');lastx[lv]=X(b);break
    return svg(w,yc+52,o),r
def table_exec(irq,r,fin):
    """{nom:[exécutions]} à partir des segments : un handler coupé = une exécution en plusieurs morceaux"""
    out={};cur={}
    for s in r['seg']:
        if s['k']!='ISR':continue
        n=irq[s['i']][0];out.setdefault(n,[])
        if cur.get(n):out[n][-1].append((s['a'],s['b']))
        else:out[n].append([(s['a'],s['b'])])
        cur[n]=bool(s.get('cut'))
    return out
def wave(rows,w=720,lab=70,h=26,gap=12,marks=(),unit=None,top=4):
    """rows=[(nom,[(durée,niveau ou 'X:texte')])] ; marks=[(t,texte)]"""
    tot=max(sum(d for d,_ in r[1]) for r in rows);X=lambda t:lab+t*(w-lab-8)/tot;o='';y=top+(14 if marks else 0)
    Hh=y+len(rows)*(h+gap)
    for m in marks:
        o+=f'<path d="M{X(m[0]):.1f} {top+12}V{Hh-4}" stroke="{RED}" stroke-width=".9" stroke-dasharray="3 3"/>'+T(X(m[0]),top+8,m[1],9.5,m[2] if len(m)>2 else 'middle',RED,600)
    for n,seg in rows:
        o+=T(2,y+h*.65,n,11,'start',w=600);t=0;p='';prev=None
        for d,v in seg:
            if isinstance(v,str):
                txt=v[2:];a,b=X(t),X(t+d);o+=f'<path d="M{a:.1f} {y+h/2}l3 {-h/2}H{b-3:.1f}l3 {h/2}l-3 {h/2}H{a+3:.1f}z" fill="#FBF6E8" stroke="{INK}" stroke-width="1.2"/>'+T((a+b)/2,y+h*.66,txt,min(11,(b-a)/max(1,len(txt))/.56),w=600)
                prev=None
            else:
                yy=y+(0 if v else h);p+=(f'M{X(t):.1f} {yy}' if prev is None else (f'V{yy}' if prev!=v else ''))+f'H{X(t+d):.1f}';prev=v
            t+=d
        o+=f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="1.7"/>'
        y+=h+gap
    return svg(w,y,o)
