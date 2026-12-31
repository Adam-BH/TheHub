from dsl import *
from fractions import Fraction as Fr
META=dict(
 matiere='RO',
 bg={'1':'#DCE5F6','2':'#DCE5F6','3':'#F5ECD7','4':'#D5EAD9',' ':'#DCE5F6','a':'#F8D7DC'},
 titre='Ch. 1–4 · DS et examen · Reels, 32 vidéos à faire défiler',
 note="Non officiel, à comparer avec le cours. Le badge bleu DS ou rouge EXAMEN, en haut de chaque vidéo, dit à quel test elle sert. Tous les tableaux (simplexe, Dijkstra, Ford, Floyd, Kruskal) sont calculés par programme. Reels 23 et 24 : les graphes de Bellman et Ford sont ajoutés, les diapos n’en ont pas. Reel 24 : la correction de la série 3, ex. 2, ne signale pas le circuit absorbant. Reel 26 : dans la correction de l’ex. 3, la case d–e remonte à 8, la bonne valeur est 6. Reel 28 : la diapo 48 annonce 12 pour une tournée qui vaut 13. Reels 30 et 31 : examen de janvier 2026, sans correction officielle.",
)
INF='∞'
# ── graphes du cours
def ED(s):return [(e.split(':')[0][0],e.split(':')[0][1],int(e.split(':')[1])) for e in s.split()]
def PO(d,kx=1.3,ky=1.3,dx=0,dy=0):return {k:(round(x*kx+dx),round(y*ky+dy)) for k,(x,y) in d.items()}
def m_(n):return INF if n is None else str(n).replace('-','−')
def GR(P,E,h,nc={},ec={},un=None,und=False,bend={},coin=False):
    return GV(P,[(a,b,m_(w),bend.get(a+b,0))+(('n',) if und else ()) for a,b,w in E],h,nc=nc,ec=ec,under={k:m_(v) for k,v in (un or {}).items()},coin=coin)
D_P=PO({'a':(40,150),'b':(190,45),'c':(200,245),'d':(335,45),'e':(325,250),'f':(440,150),'g':(560,45),'h':(630,215)})
D_E=ED('ab:8 ac:1 bc:1 db:3 cd:2 ce:1 ef:1 fd:1 dg:3 fg:3 fh:1 hg:1')
def dijk(P,E,s,h,und=False,coin=False):
    d={k:None for k in P};d[s]=0;p={};done=[];FR_=[GR(P,E,h,{},{},d,und,coin=coin)];log=[]
    while len(done)<len(P):
        x=min((k for k in P if k not in done and d[k] is not None),key=lambda k:(d[k],k));done.append(x);ch=[];hot={}
        for i,(a,b,w) in enumerate(E):
            for u,v in ((a,b),(b,a)) if und else ((a,b),):
                if u==x and v not in done and (d[v] is None or d[x]+w<d[v]):d[v]=d[x]+w;p[v]=x;ch.append(v);hot[i]='r'
        tree={i:'g' for i,(a,b,w) in enumerate(E) if p.get(b)==a and b in done or und and p.get(a)==b and a in done};tree.update(hot)
        FR_.append(GR(P,E,h,{**{k:'g' for k in done},**{k:'b' for k in ch},x:'y'},tree,d,und,coin=coin));log.append((x,d[x],{v:d[v] for v in ch}))
    return FR_,d,p,log
dF,dd,dp,dl=dijk(D_P,D_E,'a',420)
assert [x[0] for x in dl]==list('acebfd')[:0]+[x[0] for x in dl] and dd['h']==4
T3P={str(i+1):(170+290*(i%3),70+160*(i//3)) for i in range(9)}
T3E=[('1','2',13),('2','3',9),('1','4',3),('2','5',15),('3','6',4),('4','5',17),('5','6',10),('4','7',12),('5','8',5),('6','9',2),('7','8',11),('8','9',1)]
tF,td,tp_,tl=dijk(T3P,T3E,'1',450,True,True);assert [td[str(i)] for i in range(1,10)]==[0,13,22,3,20,26,15,25,26]
def ford(N,E,s,K):
    L=[{k:(0 if k==s else None) for k in N}];
    for _ in range(K):
        o=L[-1];n={}
        for y in N:
            c=[o[y]]+[o[a]+w for a,b,w in E if b==y and o[a] is not None];c=[x for x in c if x is not None];n[y]=min(c) if c else None
        L.append(n)
    return L
def FT(L,N,upto):return TB([['k']+list(N)]+[[str(i)]+[m_(L[i][k]) for k in N] for i in range(upto+1)],now={(upto+1,j+1) for j,k in enumerate(N) if upto and L[upto][k]!=L[upto-1][k]})
F_P=PO({'A':(60,130),'B':(310,40),'C':(310,220),'D':(560,130)},1.45,1.3);F_E=ED('AB:4 AC:3 BC:-2 CD:2 DB:1');fL=ford('ABCD',F_E,'A',4)
E2_P={'b':(150,60),'a':(420,60),'d':(740,60),'c':(150,300),'e':(560,300)}
E2=ED('ba:1 bc:-12 ad:-2 ae:5 eb:3 ec:-5 de:-3');eL=ford('abcde',E2,'a',5)
assert [eL[3][k] for k in 'abcde']==[0,-2,-10,-2,-5] and [eL[5][k] for k in 'abcde']==[-1,-2,-14,-3,-5]
B_P=PO({'A':(50,130),'B':(190,40),'C':(290,225),'D':(430,40),'E':(610,130)},1.38,1.3);B_E=ED('AB:2 AC:5 BC:-4 BD:6 CD:3 CE:6 DE:1')
bd={'A':0};bp={}
for y in 'BCDE':
    c=[(bd[a]+w,a) for a,b,w in B_E if b==y];bd[y],bp[y]=min(c)
def BF(i):
    N='ABCDE';dn=N[:i];return GR(B_P,B_E,395,{**{k:'g' for k in dn},**({N[i-1]:'y'} if i else {})},{j:('r' if bp.get(b)==a else 'b') for j,(a,b,w) in enumerate(B_E) if i and b==N[i-1]},{k:bd[k] for k in dn})
def floyd(N,E,und=False):
    M={(a,b):(0 if a==b else None) for a in N for b in N}
    for a,b,w in E:
        M[a,b]=w
        if und:M[b,a]=w
    S=[(dict(M),set())]
    for i in N:
        O=dict(M);ch=set()
        for x in N:
            for y in N:
                if O[x,i] is not None and O[i,y] is not None and (O[x,y] is None or O[x,i]+O[i,y]<O[x,y]):M[x,y]=O[x,i]+O[i,y];ch.add((x,y))
        S.append((dict(M),ch))
    return S
def FM(S,N,i,lab=''):
    M,ch=S[i];p=N[i-1] if i else None
    return TB([[lab]+list(N)]+[[a]+[m_(M[a,b]) for b in N] for a in N],now={(N.index(a)+1,N.index(b)+1) for a,b in ch},fix={(N.index(a)+1,N.index(b)+1) for a in N for b in N if p and (a==p or b==p)}-{(N.index(a)+1,N.index(b)+1) for a,b in ch})
Y_P={'1':(130,150),'2':(420,45),'3':(420,255),'4':(730,150)};Y_E=[('1','2',4),('1','3',3),('2','3',-2),('2','4',-4),('3','1',1),('3','4',-3)];yS=floyd('1234',Y_E)
assert yS[4][0]['1','4']==-1
G_P={'a':(150,60),'b':(150,220),'c':(430,60),'e':(430,220),'d':(560,-0+60),'f':(700,220),'g':(850,60)}
G_P={'d':(130,60),'a':(330,60),'b':(560,60),'c':(330,215),'e':(560,215),'f':(250,370),'g':(760,370)}
G_E=ED('ab:2 ac:3 ad:3 bc:4 be:3 cd:5 ce:1 cf:6 df:7 ef:8 fg:9');gS=floyd('abcdefg',G_E,True);assert gS[7][0]['d','e']==6 and gS[7][0]['a','g']==18
K_P=PO({'a':(40,130),'b':(180,35),'c':(365,35),'d':(530,35),'h':(230,130),'i':(440,130),'e':(645,130),'g':(260,235),'f':(520,235)},1.32,1.45)
K_E=ED('ah:1 de:1 di:1 ei:1 hi:1 fg:1 ab:2 bh:2 ci:2 cd:2 bc:3 ch:3 ef:3 gh:3 ag:4 ge:4')
def krus(P,E):
    r={k:k for k in P};f=lambda x:x if r[x]==x else f(r[x]);ok=[];no=[];o=[]
    for i,(a,b,w) in enumerate(E):
        A,B=f(a),f(b)
        if A!=B:r[A]=B;ok.append(i);v=1
        else:no.append(i);v=0
        o.append((i,v,list(ok),list(no)))
        if len(ok)==len(P)-1:break
    return o
kS=krus(K_P,K_E);assert sum(K_E[i][2] for i in kS[-1][2])==12
def KF(n,cur=True):
    i,v,ok,no=kS[n];ec={**{j:'g' for j in ok},**{j:'x' for j in no}}
    if cur:ec[i]='g' if v else 'r'
    return GR(K_P,K_E,390,{k:'g' for j in ok for k in K_E[j][:2]},ec,None,True)+NT(f'{len(ok)} edges, total {sum(K_E[j][2] for j in ok)}')
# ── simplexe
def SX(T,VB,piv=None):
    z=len(T)-1;h=['VB','x₁','x₂','x₃','x₄','x₅','b'];f=lambda q:m_(q if q.denominator!=1 else q.numerator)
    now={(piv[0]+1,j) for j in range(7)}|{(i+1,piv[1]+1) for i in range(z+1)} if piv else set()
    return TB([h]+[[VB[i] if i<z else 'Z']+[f(q) for q in T[i]] for i in range(z+1)],now=now)
def pivot(T,VB,r,c):
    p=T[r][c];n=[[q/p for q in T[r]] if i==r else [T[i][j]-T[i][c]/p*T[r][j] for j in range(6)] for i in range(4)];v=VB[:];v[r]=['x₁','x₂','x₃','x₄','x₅'][c];return n,v
S0=[[Fr(x) for x in r] for r in ([3,2,1,0,0,1800],[1,0,0,1,0,400],[0,1,0,0,1,600],[30,50,0,0,0,0])];V0=['x₃','x₄','x₅']
S1,V1=pivot(S0,V0,2,1);S2,V2=pivot(S1,V1,0,0);assert S2[3][5]==-36000 and S2[0][5]==200
# ── dessin d'un PL à 2 variables
def PLOT(lines,poly,X,Y,pts=(),iso=(),arrow=None,h=520,w=860,note=''):
    fx=lambda x:90+x*(w-130)/X;fy=lambda y:h-60-y*(h-100)/Y;o=''
    if poly:o+='<polygon points="'+' '.join(f'{fx(a):.0f},{fy(b):.0f}' for a,b in poly)+'" fill="#CDE8D5" stroke="none"/>'
    o+=f'<path d="M{fx(0)} {fy(0)}H{w-20}M{fx(0)} {fy(0)}V20" stroke="#211C15" stroke-width="4"/><text x="{w-30}" y="{fy(0)-14}" font-size="34" font-weight="700" text-anchor="end">x₁</text><text x="{fx(0)+14}" y="42" font-size="34" font-weight="700">x₂</text>'
    for (a,b),(c,d),t,(tx,ty) in lines:o+=f'<path d="M{fx(a):.0f} {fy(b):.0f}L{fx(c):.0f} {fy(d):.0f}" stroke="#2B4FB3" stroke-width="5"/><text x="{fx(tx):.0f}" y="{fy(ty):.0f}" font-size="34" font-weight="700" fill="#2B4FB3" stroke="#fffdf8" stroke-width="8" paint-order="stroke">{t}</text>'
    for (a,b),(c,d),t,(tx,ty) in iso:o+=f'<path d="M{fx(a):.0f} {fy(b):.0f}L{fx(c):.0f} {fy(d):.0f}" stroke="#C9351F" stroke-width="5" stroke-dasharray="14 9"/><text x="{fx(tx):.0f}" y="{fy(ty):.0f}" font-size="34" font-weight="700" fill="#C9351F" stroke="#fffdf8" stroke-width="8" paint-order="stroke">{t}</text>'
    for a,b,t,dx,dy in pts:o+=f'<circle cx="{fx(a):.0f}" cy="{fy(b):.0f}" r="11" fill="#211C15"/><text x="{fx(a)+dx:.0f}" y="{fy(b)+dy:.0f}" font-size="34" font-weight="700" stroke="#fffdf8" stroke-width="8" paint-order="stroke">{t}</text>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Poppins,DejaVu Sans">{o}</svg>'+(NT(note) if note else '')
_L=[((20,60+0),(20,60),'',(0,0))]
FIN=((10,80),(50,0),'finition',(12,84));MEN=((0,80),(80,0),'menuiserie',(58,28));DEM=((40,0),(40,90),'x₁ ≤ 40',(42,82))
POLY=[(0,0),(40,0),(40,20),(20,60),(0,80)]
def BB(n,cur=None):   # arbre branch and bound, n nœuds visibles
    N={'1':(450,45,'b','P1 : z = 8.25'),'2':(230,170,'b','P2 : z = 7.5'),'3':(700,170,'b','P3 : INF'),'4':(120,295,'b','P4 : z = 7 ★'),'5':(480,295,'b','P5 : z = 7.25'),'6':(290,420,'b','P6 : z = 6.5 ✂'),'7':(690,420,'b','P7 : INF')}
    E=[('1','2','x₁ ≤ 2'),('1','3','x₁ ≥ 3'),('2','4','x₂ ≤ 1'),('2','5','x₂ ≥ 2'),('5','6','x₁ ≤ 1'),('5','7','x₁ ≥ 2')]
    v=list('1234567')[:n];c={'3':'x','7':'x','4':'g','6':'r'}
    return GV({k:N[k] for k in v},[e for e in E if e[1] in v],465,nc={k:c.get(k,'') for k in v},fs=34)
MUS="""<svg width="900" height="560" viewBox="0 0 900 560" font-family="Poppins"><g fill="#fffdf8" stroke="#211C15" stroke-width="7"><path d="M60 20H840V520H60Z"/><path d="M60 165H320V20M320 165H400M60 335H840M210 165V335M400 335V135H590M590 20V335M590 205H840M260 335V520M640 335V520" fill="none"/></g>%s</svg>"""
_RO={'I':(180,105),'J':(450,90),'E':(715,125),'H':(130,265),'G':(300,265),'F':(495,250),'D':(715,285),'B':(155,440),'A':(450,440),'C':(745,440)}
_DO={'IJ':(320,90,0),'HI':(130,165,1),'GI':(262,165,1),'BH':(130,335,1),'AG':(325,335,1),'AF':(495,335,1),'DF':(590,268,0),'DE':(715,205,1),'CD':(745,335,1),'AB':(260,440,0),'AC':(640,440,0)}
def MU(hot=(),rooms=()):
    o=''.join(f'<rect x="{x-(26 if v else 7)}" y="{y-(7 if v else 26)}" width="{52 if v else 14}" height="{14 if v else 52}" fill="#fffdf8"/>'+(f'<circle cx="{x}" cy="{y}" r="21" fill="#C9351F" stroke="#211C15" stroke-width="4"/>' if k in hot else f'<circle cx="{x}" cy="{y}" r="9" fill="#B8AD98"/>') for k,(x,y,v) in _DO.items())
    o+=''.join(f'<text x="{x}" y="{y+16}" text-anchor="middle" font-size="46" font-weight="800" fill="{"#23704A" if k in rooms else "#211C15"}">{k}</text>' for k,(x,y) in _RO.items())
    return MUS%(o+'<path d="M450 555V505M432 522L450 502L468 522" stroke="#211C15" stroke-width="6" fill="none"/>')
R=[
# ───────────── DS
('01','Ch1 – DS','RO: four parts of a problem',[
 ('',[H('Best value for money first? <span class=red>Wrong bag.</span>',"You have a bag that holds five kilos. You take the best value for money first. And you lose.")]),
 ('What is RO?',[P('Use maths and a computer to <b>help a decision</b>, when resources are limited.',"[Recherche opérationnelle]: use maths and a computer to help someone decide, when the resources are limited."),C('RO is not…','it does not replace the person who decides',"It helps the person who decides. It doesn't replace him. That was a midterm question.",'red')]),
 ('Always 4 parts',[C('variables de décision','what do I choose?',"Every problem has four parts. What do I choose? The decision variables.",'red'),C('paramètres','which numbers do they give me?',"Which numbers do they give me? The parameters.",'blu'),C('fonction objectif','what do I maximise or minimise?',"What do I want? The objective function.",'grn'),C('contraintes','what limits me?',"What limits me? The constraints.",'')]),
 ('The bag',[F('xᵢ = 1 if I take object i, 0 if not',"For the bag: one variable per object. One: I take it. Zero: I leave it."),F('max Σ vᵢ xᵢ',"Maximise the total value."),F('Σ wᵢ xᵢ ≤ 5',"With a total weight of at most five."),P('Greedy choice: 22. Real optimum: 23.',"The intuition gives twenty two. The model gives twenty three. That's why we need a model.")]),
 ('4 kinds of analytics',[P('descriptive (what?) → diagnostique (why?) → prédictive (what next?) → <b>prescriptive (what should I do?)</b>',"One last thing to know. Descriptive: what happened? Diagnostic: why? Predictive: what will happen? Prescriptive: what should I do? RO is the last one.")])]),
('02','Ch2 – DS','From a text to a PL',[
 ('',[H('Soldiers or trains? <span class=red>Let the maths decide.</span>',"A toy factory makes soldiers and trains. How many of each? Let's write it.")]),
 ('The text',[T([['','soldat','train','limit'],['price','27','21',''],['costs','10 + 14','9 + 10',''],['finition','2 h','1 h','100 h'],['menuiserie','1 h','1 h','80 h'],['demand','≤ 40','—','']],"The first job: put the text in a table. One column per product, one row per limit."),P('Try to write the model. Pause here.',"Now try to write the model. Pause here."),W()]),
 ('The model',[D('x₁, x₂','soldiers, trains per day','decide',"First, the variables. With the unit and the period: per day."),D('max','3x₁ + 2x₂','27−10−14, 21−9−10',"Then the objective: the profit. Price minus all the costs. Three, and two."),D('s.c.','2x₁ + x₂ ≤ 100','finition',"Then one line per limit. Finishing."),D('','x₁ + x₂ ≤ 80','menuiserie',"Carpentry."),D('','x₁ ≤ 40','demande',"Demand."),D('','x₁, x₂ ≥ 0','signe',"And the signs. People forget this line.")]),
 ('Traps',[P('27x₁ + 21x₂ is the <b>chiffre d’affaires</b>, not the profit.',"Two traps. If you write twenty seven and twenty one, that's the revenue, not the profit."),P('Same units everywhere, and a comment next to each line.',"And use the same units everywhere. With one word of comment on each line: the teacher asks for it.")])]),
('03','Ch2 – DS','The words of the QCM',[
 ('',[H('35 questions. Mostly <span class=red>vocabulary</span>.',"The midterm of twenty twenty five had thirty five questions. Most of them: vocabulary.")]),
 ('A point is…',[C('réalisable','it respects <b>all</b> the constraints',"[Réalisable]: the point respects all the constraints. One single no, and it's [irréalisable].",'grn'),C('optimale','réalisable, and no other is better',"[Optimale]: feasible, and nobody is better. So an optimal solution is always feasible.",'red')]),
 ('A constraint is…',[Q('at the point (2, 8)'),C('active','x₁ + x₂ ≤ 10 : 10 = 10, nothing left',"[Active], or [saturée]: left equals right. Nothing is left.",'red'),C('inactive','2x₁ + x₂ ≤ 16 : 12 &lt; 16, 4 left',"[Inactive]: there is something left.",'blu')]),
 ('Variable d’écart',[P('écart = what is <b>left</b> of the resource',"The [variable d'écart] is just that: what is left."),F('2x₁ + x₂ ≤ 100 → 2x₁ + x₂ + e₁ = 100',"At most, becomes equal, if you add what is left."),P('e = 0 ⇔ active &nbsp;&nbsp;&nbsp; coefficient in z: <b>0</b>',"Zero left means active. And it earns nothing, so its coefficient in the objective is zero."),C('forme standard','all “=”, all variables ≥ 0',"With that, you get the [forme standard]. Only equalities, and all variables positive.",'grn')]),
 ('max ↔ min',[F('min f = − max (−f)',"To change a min into a max: change the sign of the objective. The constraints don't move.")]),
 ('Your turn',[P('In an optimal solution, e₁ = 12. Is constraint 1 active? What does it mean?',"Your turn. At the optimum, the first slack is twelve. Is the constraint active? Pause here."),W()]),
 ('Solution',[P('Not active: 12 units of this resource are not used.',"No. Twelve units of this resource are not used. So buying more of it is useless.")])]),
('04','Ch2 – DS','Méthode graphique',[
 ('',[H('2 variables? <span class=red>Draw it.</span>',"Only two variables? Then just draw the problem.")]),
 ('5 steps, one drawing',[Q('max 3x₁ + 2x₂','2x₁+x₂ ≤ 100, x₁+x₂ ≤ 80, x₁ ≤ 40'),
  FR([PLOT([FIN,MEN,DEM],None,90,95),PLOT([FIN,MEN,DEM],POLY,90,95),PLOT([FIN,MEN,DEM],POLY,90,95,iso=[((0,60),(40,0),'z = 120',(2,48))]),PLOT([FIN,MEN,DEM],POLY,90,95,pts=[(20,60,'(20, 60)',18,-8)],iso=[((0,90),(60,0),'z = 180',(61,7))])],"Step one. Each constraint is a line. Replace at most by equal, and find two points."),
  FF(1,"Step two. Keep the good side of each line. Test with zero, zero. The green zone is the [domaine réalisable]."),
  FF(2,"Step three. Draw a line where z is constant: the [isoprofit]. All points on it earn the same."),
  FF(3,"Step four. Push it, always parallel, as far as you can. The last point it touches is the optimum. Twenty soldiers, sixty trains: z is one hundred eighty.")]),
 ('Finish properly',[D('5','2x₁+x₂=100, x₁+x₂=80 → (20, 60)','the 2 active lines',"Step five. Don't read the point on the drawing. Calculate it, with the two active constraints."),D('✓','z at corners: 0, 120, 160, 180, 160','check',"To check: calculate z at every corner. The optimum is always at a corner, if there is one.")]),
 ('Trap',[P('Push along (c₁, c₂) for a max, the <b>opposite</b> way for a min.',"The trap: for a min, push the other way.")])]),
('05','Ch2 – DS','Four endings of a PL',[
 ('',[H('No solution. Or <span class=red>infinitely many</span>.',"A linear program can end in four ways. The multiple choice test loves this.")]),
 ('Read the drawing',[C('unique','the last thing touched is a <b>corner</b>',"One solution: the last thing you touch is a corner.",'grn'),C('multiple','the last thing touched is a whole <b>edge</b> (isoprofit parallel to it)',"Infinitely many: the last thing you touch is a whole edge. Because the isoprofit is parallel to it.",'blu'),C('non borné','you can push forever: z → ∞',"[Non borné]: you can push forever.",'red'),C('irréalisable','the domain is <b>empty</b>: constraints contradict',"[Irréalisable]: the domain is empty.",'red')]),
 ('The 3 traps of the DS',[P('1. infinite <b>domain</b> ≠ non borné <b>PL</b>: a min can still exist',"Trap one. An infinite domain doesn't mean an unbounded problem. If you minimise, there may still be an optimum."),P('2. non borné and irréalisable at the same time: impossible',"Trap two. Unbounded and infeasible at the same time: impossible."),P('3. “the optimum is always where 2 constraints meet”: <b>false</b>, it can be the middle of an edge',"Trap three. The optimum is always at the meeting of two constraints: false. It can also be in the middle of an optimal edge.")]),
 ('Your turn',[Q('x − y ≤ 1 and x − y ≥ 2','min 3x₁ + 2x₂, x₁+x₂ ≥ 5, 2x₁+3x₂ ≥ 12'),P('Which ending for each?',"Your turn. Two real questions of the midterm. Which ending for each one? Pause here."),W()]),
 ('Solution',[C('x − y ≤ 1 and ≥ 2','irréalisable',"The first: it can't be under one and above two. Infeasible.",'red'),C('min 3x₁ + 2x₂','infinite domain, but one optimum: (0, 5), z = 10',"The second: an infinite domain, but one optimum. Zero, five, with z equal to ten.",'grn')])]),
('06','Ch2 – DS','Simplexe: the idea',[
 ('',[H('10 variables. You <span class=red>cannot draw</span> that.',"With ten variables, you can't draw. So how do you find the best corner?")]),
 ('A walk on the corners',[P('Start at (0, 0). Look for an edge that goes up. Walk to the next corner. Repeat.',"The optimum is at a corner. So start at a corner. Look for an edge that goes up. Walk to the next corner. When nothing goes up any more, you're at the top."),FR([PLOT([((0,600),(700,600),'x₂ ≤ 600',(560,630)),((400,0),(400,800),'x₁ ≤ 400',(410,720)),((0,900),(600,0),'',(0,0))],[(0,0),(400,0),(400,300),(200,600),(0,600)],720,820,pts=p,h=430) for p in ([(0,0,'start: 0',16,-16)],[(0,0,'',0,0),(0,600,'30 000',14,42)],[(0,0,'',0,0),(0,600,'',0,0),(200,600,'36 000',14,-14)])],"The example of the course. Start at zero."),FF(1,"First step: z is thirty thousand."),FF(2,"Second step: thirty six thousand. Finished.")]),
 ('Two words',[C('en base (VB)','one per row of the table. At the start: the écarts.',"In the table, m variables are in the base. One per row. At the start, they are the slacks.",'blu'),C('hors base (VHB)','all the others. They are worth 0.',"The others are outside, and they're worth zero. That's why we start at the origin.",'')]),
 ('Two questions per step',[C('who enters?','the <b>biggest positive</b> number of row Z',"Who enters? The biggest positive number in the Z row. It makes z grow the fastest.",'grn'),C('who leaves?','the <b>smallest positive ratio</b> b / column',"Who leaves? The smallest positive ratio. It's the first wall you hit. Go further, and a variable becomes negative.",'red'),P('Stop when row Z has only numbers ≤ 0.',"You stop when the Z row has nothing positive.")])]),
('07','Ch2 – DS','Simplexe: do it',[
 ('',[H('2 pivots. <span class=red>No mistake allowed.</span>',"The example of the course, with all the numbers. Copy each table with me.")]),
 ('Table 0',[Q('max 30x₁ + 50x₂','3x₁+2x₂ ≤ 1800, x₁ ≤ 400, x₂ ≤ 600'),FR([SX(S0,V0),SX(S0,V0,(2,1))],"Three slacks, so three rows. And the Z row: the coefficients of the objective."),FF(1,"Who enters? Fifty is the biggest: {x₂|x two}. Ratios: eighteen hundred over two, nine hundred. The second is infinite. Six hundred over one, six hundred. The smallest: {x₅|x five} leaves.")]),
 ('Table 1',[Q('new row = old row − factor × pivot row','factor = its number in the pivot column ÷ pivot'),FR([SX(S1,V1),SX(S1,V1,(0,0))],"Divide the pivot row by the pivot. Then clean the column: in the other rows, make zeros. z is now thirty thousand."),FF(1,"Again. Thirty is positive: {x₁|x one} enters. Ratios: six hundred over three, two hundred. Four hundred over one. So {x₃|x three} leaves. The pivot is three.")]),
 ('Table 2: the end',[FR([SX(S2,V2)],"The Z row has only zeros and negatives. Stop."),F('x₁ = 200, x₂ = 600, z = 36 000',"Read the last column. {x₁|x one} is two hundred, {x₂|x two} is six hundred. The corner of Z shows minus z. So z is thirty six thousand."),P('x₄ = 200: the constraint x₁ ≤ 400 is not active.',"And {x₄|x four} is two hundred: this constraint still has two hundred left.")]),
 ('Traps',[P('A ratio with 0 or a negative number: ignore it (∞).',"Two traps. A zero or a negative number in the column: no ratio."),P('The course writes −z in the corner. So stop when all ≤ 0, not ≥ 0.',"And with the convention of the course, you stop when everything is negative or zero. Some books write the opposite signs.")])]),
('08','Ch2 – DS','Série 1: the farm and the post office',[
 ('',[H('Choosing the <span class=red>right variable</span> is half of the work',"Série one. In these exercises, the right variable is half of the work.")]),
 ('PL 3: the post office',[Q('needs per day: 17 13 15 19 14 16 11','everybody works 5 days in a row, then 2 days off'),P('What is the variable? Pause here.',"The post office needs a number of people each day. Everyone works five days in a row. What is your variable? Pause here."),W()]),
 ('The trick',[Q('17 13 15 19 14 16 11 · 5 days in a row'),C('✗','xᵢ = people who <b>work</b> on day i',"People who work on day i? Then you can't say: five days in a row.",'red'),C('✓','xᵢ = people who <b>start</b> on day i',"People who start on day i. That's the trick.",'grn'),D('Mon','x₁ + x₄ + x₅ + x₆ + x₇ ≥ 17','started ≤ 4 days ago',"Who is there on Monday? Those who started Monday, Thursday, Friday, Saturday, or Sunday."),D('min','x₁ + … + x₇','integers!',"Minimise the total. Seven constraints like this one. And write: integers. The real optimum is twenty three people.")]),
 ('PL 1: the farm',[Q('1000 ha, 5 crops, workers, water, machines'),D('1','profit per ha = revenue − workers − machine − water','first a table',"The farm. First calculate the profit of one hectare for each crop."),D('2','max 2300x₁+1580x₂+1580x₃+2180x₄+1430x₅','xᵢ = hectares',"Then maximise. One variable per crop: the hectares."),D('3','one line per resource, and Σxᵢ ≤ 1000','',"One line for each resource, and the total surface."),P('Fixed costs per crop? Then you need a 0/1 variable: see the reel “charge fixe”.',"The fixed cost of each crop needs a yes or no variable. That's in the exam part.")])]),
('09','Ch2 – DS','Série 1: the shoe factory',[
 ('',[H('4 months. What links <span class=red>one month to the next</span>?',"Four months of production. Stock, workers, hiring. The secret: the equations that link one month to the next.")]),
 ('Two kinds of variables',[Q('demand 3000, 5000, 2000, 1000; stock 500, 100 workers'),C('decisions, each month','pairs NCH, extra hours NHS, hired NOR, fired NOL',"What do you decide each month? Shoes, extra hours, people hired, people fired.",'red'),C('auxiliaires','stock S, workers NO: they follow from the decisions',"And two helpers: the stock, and the number of workers. You don't decide them. They follow.",'blu')]),
 ('The 2 balance equations',[F('Sᵢ = Sᵢ₋₁ + NCHᵢ − Dᵢ',"Learn this shape. The stock today is the stock of yesterday, plus what came in, minus what went out."),F('NOᵢ = NOᵢ₋₁ + NORᵢ − NOLᵢ',"The same for workers: yesterday, plus hired, minus fired."),P('Like a bank account: old + in − out.',"Like a bank account.")]),
 ('The rest',[D('time','4 NCHᵢ ≤ 160 NOᵢ + NHSᵢ','4 h per pair',"The working time: four hours per pair. At most the normal hours plus the extra hours."),D('extra','NHSᵢ ≤ 20 NOᵢ','20 h each',"Extra hours: twenty per worker."),D('demand','Sᵢ ≥ 0','that is enough!',"And the demand? If the stock is never negative, the demand is satisfied. That's all."),D('min','stock + wages + extra h + hire + fire + material','one term each',"The objective: one term for each cost of the text.")]),
 ('Trap',[P('Do not forget the start: S₀ = 500, NO₀ = 100.',"The trap: write the starting values. Stock zero is five hundred, workers zero is one hundred.")])]),
('10','DS 2025','The questions that trap',[
 ('',[H('The DS of 2025. <span class=red>5 questions</span> that cost points.',"The midterm of last year. Five questions that cost points. Answer before me.")]),
 ('1',[Q('7x₁ + 3x₂ − 2x₃ + 5x₄ = 11','how many VB and VHB ?'),P('… think',"One equation, four variables. How many in the base? ... ..."),C('1 VB, 3 VHB','VB = number of equations',"One in the base: one per equation. The three others are outside.",'grn')]),
 ('2',[Q('When does the simplexe stop (max)?'),P('… think',"When does the simplex stop, for a max? ... ..."),C('all coefficients of Z ≤ 0','“≥ 0” was in the list: it is the other convention',"When all numbers of Z are negative or zero. The list proposed positive or zero. That was the trap. The right answer was: none of these.",'red')]),
 ('3',[Q('“If A is used, then B is used too.” Which tool?'),P('… think',"If {A|^A} is used, then B too. Which tool? ... ..."),C('0/1 variables: PLNE mixte','y_A ≤ y_B',"Yes or no variables. So a mixed integer program.",'grn')]),
 ('4',[Q('min 2x − 2y on the corners (0,0) (1,1) (0,1) (1,0)'),P('… think',"Four corners, and a min. ... ..."),D('z','0, 0, −2, 2','one per corner',"Calculate z at each corner: zero, zero, minus two, two."),C('(0, 1)','min = the most negative',"The min is minus two. Unique, at zero, one.",'grn')]),
 ('5',[Q('Région non bornée ⇒ no optimal solution ?'),P('… think',"The region is unbounded, so there's no optimal solution. True, or false? ... ..."),C('Faux','it depends on the direction of the objective',"False. It depends on the direction. All thirty five questions are in the hub, with a training mode.",'red')])]),
# ───────────── EXAMEN
('11','Ch3 – EXAMEN','0/1 variables: write any rule',[
 ('',[H('“If I take 1, then neither 3 nor 4.” <span class=red>Write it.</span>',"If I take object one, then I can't take three, nor four. How do you write that with maths?")]),
 ('Why integers?',[P('You cannot build 2.6 factories.',"You can't build two point six factories. When the variables must be whole numbers, it's a {PLNE|P L N E}."),T([['name','variables'],['PL','real'],['PLNE','all integer (or 0/1)'],['PLM','some integer, some real']],"All real: {PL|P L}. All integer: {PLNE|P L N E}. A mix: {PLM|P L M}.")]),
 ('Adding 0/1 = counting',[Q('xᵢ = 1 if I take object i'),D('','x₁ + x₂ + x₃ ≥ 2','at least 2',"With yes or no variables, adding means counting. At least two."),D('','x₁ + x₂ ≤ 1','not both',"Not both."),D('','x₂ ≤ x₃','if 2, then 3',"If two, then three. Check: if {x₂|x two} is one, {x₃|x three} must be one. If it's zero: free."),D('','x₂ + x₃ = 1','one or the other',"Exactly one of them.")]),
 ('A switch',[F('x₃ + x₄ ≤ 2(1 − x₁)',"Now the hard one. If one, then neither three nor four. Think of a switch."),P('x₁ = 1 → ≤ 0: both forbidden ✓',"{x₁|x one} is on: the right side is zero. Both are forbidden."),P('x₁ = 0 → ≤ 2: nothing is blocked ✓',"{x₁|x one} is off: the right side is two. That blocks nothing, because the sum is never more than two."),P('Method: what do I want at 1? What is harmless at 0?',"That's the whole method. What do I want when it's on? What is harmless when it's off? Then find one expression that gives both.")]),
 ('Your turn',[P('“Take object 2, or both 3 and 4.”',"Your turn. Take object two, or both three and four. Hint: count points. Pause here."),W()]),
 ('Solution',[F('2x₂ + x₃ + x₄ ≥ 2',"You need two points. Object two gives two points alone. Three and four give one each.")])]),
('12','Ch3 – EXAMEN','Grand M and charge fixe',[
 ('',[H('5 dinars, before the taxi <span class=red>even moves</span>',"You pay just to get in the taxi. Then you pay for each kilometer. That is a [charge fixe].")]),
 ('Charge fixe',[C('x','how much I produce',"Two variables. x: how much.",'blu'),C('y','1 = open, 0 = closed',"y: open, or closed.",'red'),F('min Σ Cᵢxᵢ + Σ Sᵢyᵢ',"The cost: a price per unit, plus an opening cost if y is one."),F('xᵢ ≤ Kᵢ yᵢ',"And the link. The production is at most the capacity, times y. Closed means zero. This line is the one that gives points.")]),
 ('Without the link…',[Q('min Σ Cᵢxᵢ + Σ Sᵢyᵢ'),P('… the solver answers y = 0 and x = 60: it produces and never pays the opening.',"Without this line, the solver cheats. It says: closed, but produce sixty. And never pays."),P('No capacity? Use a big number: <b>x ≤ M y</b>.',"No capacity in the text? Use a big number M. For example, the total demand."),C('words to spot','coût fixe, frais d’installation, d’ouverture',"The words that give it away: fixed cost, installation, opening.",'grn')]),
 ('At least 2 constraints out of 3',[F('gᵢ(x) − bᵢ ≤ M (1 − zᵢ)',"The same switch works for a whole constraint. z is one: the constraint is imposed. z is zero: the right side is so big that nothing is blocked."),F('z₁ + z₂ + z₃ ≥ 2',"And at least two switches must be on."),P('<b>Trap:</b> z = 0 means “not imposed”, not “violated”. And M must be big enough.',"The trap: zero doesn't mean violated. It means not imposed.")]),
 ('Your turn',[Q('oven A: 30 D + 0.2 D/loaf, max 100','oven B: 10 D + 0.5 D/loaf, max 90 · 120 loaves'),P('Write the model.',"Your turn. A bakery with two ovens, and one hundred twenty loaves. Write the model. Pause here."),W()]),
 ('Solution',[Q('A: 30 D + 0.2, max 100 · B: 10 D + 0.5, max 90 · 120 loaves'),D('min','0.2xA + 0.5xB + 30yA + 10yB','',"The price per loaf, plus the fixed costs."),D('s.c.','xA + xB ≥ 120','demand',"The demand."),D('','xA ≤ 100 yA, xB ≤ 90 yB','links',"The two links."),D('','x ≥ 0 integers, y ∈ {0,1}','types',"And the types. The best: both ovens, one hundred and twenty. Seventy dinars.")])]),
('13','Ch3 – EXAMEN','Why not just round?',[
 ('',[H('(3.75, 2.25). Round it? <span class=red>Bad idea.</span>',"The computer says three point seven five, and two point two five. Just round it? Bad idea.")]),
 ('Relaxation linéaire',[C('RL','the same problem, but forget “integer”',"The [relaxation linéaire]: the same problem, but you forget the word integer. We know how to solve that.",'blu'),P('For a max: it is a <b>ceiling</b>. No integer solution can do better.',"With fewer rules, you can only do better. So for a max, it's a ceiling. No integer solution can beat it.")]),
 ('The course example',[Q('max 8x₁ + 5x₂, x₁+x₂ ≤ 6, 9x₁+5x₂ ≤ 45','RL: (3.75, 2.25), z = 41.25'),T([['point','OK?','z'],['(4, 3)','✗',''],['(4, 2)','✗',''],['(3, 3)','✓','39'],['(3, 2)','✓','34'],['<b class=grn>(5, 0)</b>','✓','<b class=grn>40</b>']],"The four neighbors. Two are impossible. The best of the others gives thirty nine. But the real optimum is five, zero, with forty. It's not even a neighbor!")]),
 ('Remember',[P('Rounding can be <b>impossible</b>, or possible but <b>not the best</b>.',"So rounding can give an impossible point. Or a possible one that isn't the best."),P('Real optimum between: 39 ≤ z ≤ 41.25',"But it's useful. A feasible point gives a floor, the relaxation gives a ceiling. The truth is in between. Next reel: use that to search.")])]),
('14','Ch3 – EXAMEN','Branch & Bound',[
 ('',[H('Find your keys without searching <span class=red>every room</span>',"You lost your keys. You search room by room. But some rooms you can skip. That's branch and bound.")]),
 ('The idea',[C('branch','x = 2.75? Cut in two: x ≤ 2 or x ≥ 3',"Branch. x is two point seven five? Not allowed. So cut in two: at most two, or at least three. You lose no integer solution.",'red'),C('bound','a node cannot beat its own z',"Bound. A child has one more rule than its parent. So it can never do better.",'blu')]),
 ('Stop a branch when…',[P('1. INF: no point left',"A branch stops in three cases. One: it's impossible."),P('2. everything is integer: a candidate ★',"Two: everything is integer. That's a candidate."),P('3. its z is not better than the candidate: cut ✂',"Three: its z is not better than your candidate. Then nothing good can be below. Cut it.")]),
 ('Do it',[Q('max 3x₁ + x₂ , 4x₁ + 2x₂ ≤ 11, integers'),FR([BB(1),BB(3),BB(5),BB(7)],"The example of the course. The relaxation gives {x₁|x one} equals two point seven five, z is eight point two five."),
  FF(1,"Branch on {x₁|x one}. At least three: impossible, that costs twelve already. At most two: z is seven point five, with {x₂|x two} equal to one point five."),
  FF(2,"Branch on {x₂|x two}. At most one: two, one. All integer! z is seven. First candidate. But the other side is at seven point two five: it could still win. Open it."),
  FF(3,"At least two: impossible. At most one: z is six point five. Less than seven: cut. Nothing is open any more."),F('optimum: (2, 1), z = 7',"The candidate wins.")]),
 ('Traps',[P('The first integer solution is <b>not</b> always the end.',"Two traps. The first integer solution isn't the end. Check all the open branches."),P('For a <b>min</b>, everything is reversed: z goes up, cut if z ≥ candidate.',"And for a min, everything is reversed. z goes up, and you cut when it's higher than the candidate.")])]),
('15','Ch3 – EXAMEN','Name this problem',[
 ('',[H('“Comment nomme-t-on ce problème ?” <span class=red>Easy points.</span>',"The exam asks: what is the name of this problem? Easy points, if you know the list.")]),
 ('Where to build?',[C('set covering','cover <b>everybody</b> with as few places as possible: firemen',"Where do we build? Cover everybody, with as few places as possible: [couverture par ensembles].",'red'),C('maximum covering','<b>limited</b> number of places, cover as many as possible: antennas',"A limited budget, and cover as many as possible: maximum covering.",'blu'),C('charges fixes','balance between building and serving: depots',"A balance between building and serving: location with fixed costs. That one came in twenty twenty six!",'grn')]),
 ('Others',[T([['you read…','it is…'],['mix ingredients','mélange'],['factories → cities','transport'],['tasks on machines','ordonnancement'],['visit all, come back','PVC (TSP)'],['several vehicles','VRP'],['conflicts, few groups','coloration']],"Mix ingredients: blending. From factories to cities: transport. Tasks on machines: scheduling. Visit everybody, and come back: the travelling salesman. With several vehicles: routing. Conflicts, and as few groups as possible: coloring.")]),
 ('Set covering, always the same',[F('min Σ xⱼ',"The covering model is always the same. Minimise the number of places."),F('Σ xⱼ (that cover i) ≥ 1, ∀ i',"And for each thing to cover: the sum of the places that cover it is at least one. One line per customer."),P('One <b>variable</b> per place, one <b>constraint</b> per customer.',"One variable per place. One constraint per customer. Don't swap them.")])]),
('16','Ch3 – EXAMEN','Série 2: antennas and banks',[
 ('',[H('7 sites, 5 zones. <span class=red>How many antennas?</span>',"Série two. Antennas on the borders between zones. Each one covers the two zones that it touches.")]),
 ('Antennas',[Q('zone 1: A B C · zone 2: A E F · zone 3: B D','zone 4: C D E G (at least 2!) · zone 5: F G'),P('Which problem is it? Write the model. Pause here.',"For each zone, I read on the map which sites touch it. Zone four needs two antennas. Write the model. Pause here."),W()]),
 ('Solution',[Q('1: A B C · 2: A E F · 3: B D · 4: C D E G (≥ 2) · 5: F G'),D('min','xA + xB + xC + xD + xE + xF + xG','set covering',"It's a set covering. One variable per site."),D('z1','xA + xB + xC ≥ 1','',"One line per zone."),D('z2','xA + xE + xF ≥ 1',''),D('z3','xB + xD ≥ 1',''),D('z4','xC + xD + xE + xG ≥ 2','at least 2',"Careful with zone four: at least two."),D('z5','xF + xG ≥ 1','x ∈ {0,1}',"The best: {A|^A}, D and G. Three antennas.")]),
 ('Banks: the statement',[Q('agency: a% of region i + b% of the neighbours','ATM: c% of region i','no 2 agencies side by side','clients everywhere, budget B'),P('Neighbours: aᵢⱼ = 1',"Second exercise. A bank opens agencies and {ATMs|A T Ms}. An agency also attracts the neighbors.")]),
 ('Banks: the model',[Q('X = agency, Y = ATM, aᵢⱼ = 1 if neighbours'),D('max','Σ Xᵢ(a Pᵢ + b Σⱼ aᵢⱼPⱼ) + Σ c PᵢYᵢ','clients',"Two yes or no variables per region. Maximise the clients."),D('a)','Xᵢ + Xⱼ ≤ 1','each neighbour pair',"Not two agencies in neighbor regions: one line per pair."),D('b)','Σⱼ aᵢⱼXⱼ + Xᵢ + Yᵢ ≥ 1','clients in each region',"Clients everywhere: an agency here, or next door, or a machine here."),D('€','K ΣXᵢ + D ΣYᵢ ≤ B','budget',"And the budget."),P('The official sheet writes a) as Σⱼ aᵢⱼXⱼ ≤ 1: stricter than the text.',"The official correction writes rule {a|^A} in a stricter way. The pairs are what the text says.")])]),
('17','Ch3–4 – EXAMEN','Shortest path as a PLNE',[
 ('',[H('A shortest path <span class=red>without Dijkstra</span>',"The same question, two chapters. Série two asks for the fastest road, written as a linear program.")]),
 ('One variable per link',[FR([GR({'A':(80,190),'B':(270,70),'C':(270,310),'D':(520,70),'E':(520,310),'F':(700,420),'G':(820,160)},ED('AB:4 AC:3 BD:6 BE:5 CB:3 CE:4 CF:6 DE:2 DG:1 EG:3 FE:6'),480),GR({'A':(80,190),'B':(270,70),'C':(270,310),'D':(520,70),'E':(520,310),'F':(700,420),'G':(820,160)},ED('AB:4 AC:3 BD:6 BE:5 CB:3 CE:4 CF:6 DE:2 DG:1 EG:3 FE:6'),480,{'A':'g','C':'g','E':'g','G':'g'},{1:'r',5:'r',9:'r'})],"A packet goes from {A|^A} to G. Each arrow has a time. The variable: one, if I use this link."),FF(1,"The answer: {A|^A}, C, E, G. Three plus four plus three: ten.")]),
 ('The rule: what enters, leaves',[D('min','4xAB + 3xAC + 6xBD + …','total time',"Minimise the total time of the links you use."),D('A','xAB + xAC = 1','leave once',"You leave {A|^A} exactly once."),D('G','xDG + xEG = 1','arrive once',"You arrive in G exactly once."),D('B','xAB + xCB = xBD + xBE','in = out',"And for each router in the middle: what enters, leaves. Like water in pipes."),D('','x ∈ {0,1}','',"The same line for C, D, E and F. And yes or no variables.")]),
 ('Trap',[P('Without “in = out”, the solver takes one link near A, one link near G, and nothing between.',"Without the rule in equals out, the solver takes one arrow near {A|^A}, one near G, and nothing in the middle. That's why every router needs its line.")])]),
('18','Ch4 – EXAMEN','Graphs: words and Euler',[
 ('',[H('Draw this house <span class=red>without lifting your pen</span>',"Can you draw this house without lifting your pen, and without drawing a line twice?")]),
 ('Words',[T([['with arrows','without'],['arc','arête'],['chemin','chaîne'],['circuit (comes back)','cycle']],"The vocabulary has two columns. With arrows: [arc], [chemin], [circuit]. Without arrows: [arête], [chaîne], [cycle]."),P('d⁺ = arrows that leave, d⁻ = arrows that arrive, <b>degré</b> = both',"The [degré] of a point is the number of lines that touch it. d plus leaves, d minus arrives."),C('Trap','simple = no arc twice · élémentaire = no <b>sommet</b> twice',"Don't mix: [simple], no line twice. [Élémentaire], no point twice.",'red')]),
 ('Euler: count the odd points',[FR([GV({'1':(300,400,'o','3'),'2':(600,400,'o','3'),'3':(600,210,'o','4'),'4':(300,210,'o','4'),'5':(450,60,'o','2')},[('1','2','',0,'n'),('2','3','',0,'n'),('3','4','',0,'n'),('4','1','',0,'n'),('1','3','',0,'n'),('2','4','',0,'n'),('4','5','',0,'n'),('3','5','',0,'n')],450,nc={'1':'r','2':'r'})],"Write the degree of each point. Then count the odd ones. Here, two."),F('possible ⇔ connected, and 0 or 2 odd points',"The theorem of Euler: it's possible if the graph is in one piece, and has zero or two odd points."),P('Why? To cross a point you use 2 lines: in and out. Only the start and the end can be odd.',"Why? Each time you cross a point, you use two lines. One in, one out. So only the start and the end can be odd.")]),
 ('Your turn',[P('Königsberg: degrees 5, 3, 3, 3. Possible? And how do you draw the house?',"Your turn. The seven bridges: five, three, three, three. Possible? And where do you start the house? Pause here."),W()]),
 ('Solution',[C('Königsberg','4 odd points: impossible',"Four odd points: impossible.",'red'),C('The house','start at one bottom corner, finish at the other',"The house: start at one of the bottom corners. You finish at the other one.",'grn')])]),
('19','Ch4 – EXAMEN','Trees: why n − 1?',[
 ('',[H('9 houses. <span class=red>8 cables.</span> Always.',"To connect nine houses, you need eight cables. Always. Why?")]),
 ('The idea',[P('Start with one house. Each new house costs one cable.',"Start with one house. Each new house needs one new cable. So n minus one."),C('fewer than n − 1','not connected',"With fewer cables, someone is alone.",'red'),C('n or more','there is a cycle: one cable is useless',"With more, there is a cycle: one cable is useless.",'blu')]),
 ('Arbre: 2 of these 3 are enough',[P('connexe · sans cycle · n − 1 arêtes',"A tree has three properties. In one piece, no cycle, n minus one edges. Prove two of them, and the third is free."),P('Other ways: remove any edge → broken. Add any edge → 1 cycle. Exactly 1 road between 2 points.',"The other definitions in the slides say the same. Remove one edge: it breaks. Add one: a cycle appears. And between two points there's exactly one road."),C('Trap','n − 1 edges alone is not enough: a triangle + one point alone',"Trap: n minus one edges alone isn't enough. A triangle, and one lonely point: four points, three edges, no tree.",'red')]),
 ('The family',[T([['name','means'],['forêt','no cycle, maybe in pieces'],['arbre','1 piece, no cycle'],['arborescence','arrows, and a root that reaches all'],['arbre couvrant','a tree that touches every point']],"A forest: no cycle, maybe several pieces. A tree: one piece. An [arborescence]: with arrows, and a root that reaches everybody. A [arbre couvrant]: a tree that touches every point.")]),
 ('Connexe',[P('Composantes connexes = the separate islands (ignore the arrows).',"And the [composantes connexes] are just the islands. Ignore the arrows, and count the pieces.")])]),
('20','Ch4 – EXAMEN','Which algorithm? The negative loop',[
 ('',[H('5 algorithms. <span class=red>3 questions</span> to choose.',"Five algorithms. Three questions are enough to choose the right one.")]),
 ('Ask in this order',[D('1','connect everybody, no arrows?','Kruskal',"One: connect everybody at the lowest cost, without arrows? Kruskal."),D('2','all pairs?','Floyd',"Two: the distance between all pairs? Floyd."),D('3','one start, all weights ≥ 0?','Dijkstra',"Three: from one start. All weights positive? Dijkstra."),D('','negatives, but no circuit?','Bellman',"Negative weights, but no circuit? Bellman."),D('','negatives and circuits?','Ford',"Negative weights and circuits? Ford.")]),
 ('Circuit absorbant',[FR([GR({'A':(120,170),'B':(400,60),'C':(680,170),'D':(400,280)},[('A','B',2),('B','C',-2),('C','D',2),('D','B',w)],340,{},{1:c,2:c,3:c}) for w,c in ((1,'g'),(-1,'r'))],"Now look at the loop. B, C, D, and back. Minus two, plus two, plus one: plus one. A turn costs one. Nobody does it."),FF(1,"Change one arrow: minus two, plus two, minus one. Minus one! Each turn makes the road shorter. You turn forever. So there's no shortest path."),C('circuit absorbant','a circuit whose <b>total</b> is negative',"That's a [circuit absorbant]. The total of the loop is negative.",'red')]),
 ('Trap',[P('One negative arrow is fine. A negative <b>total</b> around a loop is not.',"One negative arrow alone isn't a problem. Only the total of a loop counts."),P('Bellman-Ford in books = <b>Ford</b> in this course.',"And careful with the names. What books call Bellman Ford is called Ford in this course.")])]),
('21','Ch4 – EXAMEN','Dijkstra: the idea',[
 ('',[H('Water spreads. <span class=blu>The closest gets wet first.</span>',"Pour water at the start of a network of pipes. The closest point gets wet first. That's Dijkstra.")]),
 ('The idea',[P('Take the closest point that is not fixed. <b>Fix it forever.</b> Use it to improve its neighbours.',"Always take the closest point that isn't fixed yet. Fix it, forever. Then see if passing through it helps its neighbors."),C('Why forever?','every other road to it starts from a point that is already farther, and weights ≥ 0 can only add',"Why can we fix it forever? Any other road passes through a point that is already farther. And positive weights only add. So it can't be shorter.",'grn')]),
 ('Watch it',[FR([dF[0]]+dF[1:9],"The graph of the course. In blue, the best distance known. {a|^A} is zero, the others are infinite."),
  FF(1,"Fix {a|^A}. Its neighbors: b, eight. c, one."),
  FF(2,f"The closest is now {dl[1][0]}, with one. Fix it. Through c: d is three, and e is two."),
  FF(3,f"Next, e, with two. Through e: f is three."),
  FF(4,"Now d and f both have three. Take d. Through d, b becomes six: better than eight! And g is six."),
  FF(5,"Fix f. Through f: h is four. g stays at six, three plus three is not better."),
  FF(6,"Fix h. Through h, g becomes five."),FF(8,"Then g, then b. Finished. The green arrows are the shortest paths.")]),
 ('Read the path',[P('Always note <b>who</b> improved the value (pred).',"In the table, always note who improved the value: the predecessor."),F('g ← h ← f ← e ← c ← a : 5',"To read the path, go backwards. g comes from h, h from f, f from e, e from c, c from {a|^A}.")]),
 ('Trap',[P('With <b>one negative arrow</b>, “fixed forever” is false. Use Bellman or Ford.',"The trap. With a negative arrow, a longer road could become shorter later. So fixed forever is wrong, and Dijkstra is forbidden.")])]),
('22','Ch4 – EXAMEN','Série 3 ex 1: Dijkstra on a grid',[
 ('',[H('Fill the table <span class=red>alone</span>. Then check.',"Série three, exercise one. A grid of nine points. Fill the table alone, then check with me.")]),
 ('The graph',[FR([tF[0]],"No arrows, so every line works in both directions. Start at the top left: one. Pause, and do it on paper."),W()]),
 ('Step by step',[FR(tF,"Everything is infinite, except one."),FF(1,"Fix one. Two gets thirteen, four gets three."),FF(2,"The smallest is four, with three. Five gets twenty, seven gets fifteen."),FF(3,"Two, with thirteen. Three gets twenty two. Five: thirteen plus fifteen, twenty eight. Not better than twenty."),FF(4,"Seven, with fifteen. Eight gets twenty six."),FF(5,"Five, with twenty. Eight becomes twenty five. Six gets thirty."),FF(6,"Three, with twenty two. Six becomes twenty six."),FF(7,"Eight, with twenty five. Nine gets twenty six."),FF(9,"Six and nine are equal: the order doesn't matter. Finished.")]),
 ('How to write it',[T([['fixed','2','3','4','5','…'],['1','13, 1','∞','3, 1','∞',''],['4','13, 1','∞','✓','20, 4',''],['2','✓','22, 2','✓','20, 4','']],"On your copy: one row per iteration. In each cell, the distance, and who gave it. And a mark when it's fixed.")]),
 ('Trap',[P('This tree is <b>not</b> the arbre couvrant minimal.',"The trap. The green tree gives the shortest distance to the start. It's not the cheapest network. For that, you need Kruskal, and the tree is different.")])]),
('23','Ch4 – EXAMEN','Bellman: no circuit, one pass',[
 ('',[H('Negative weights? <span class=grn>One pass</span> is enough… sometimes.',"With negative weights, Dijkstra is forbidden. But if there's no circuit, one single pass is enough.")]),
 ('The idea',[P('No circuit → you can put the points in a line, with all arrows going forward.',"No circuit means: you can put all the points in a line, with every arrow going forward. Like courses at university: first the prerequisites."),C('tri topologique','take a point with no predecessor, number it, remove it, repeat',"That's the [tri topologique]. Take a point that nobody points to. Number it. Remove it. Repeat.",'blu')]),
 ('One formula',[F('π(y) = min [ π(x) + p(x, y) ]',"Then go from left to right. For each point: look at all the arrows that arrive, and keep the best."),P('When you reach y, all its predecessors are already final. So one calculation each.',"Why once is enough: when you arrive at y, everybody before it is already finished.")]),
 ('Watch it',[Q('order: A, B, C, D, E'),FR([BF(i) for i in range(6)],"The order here: {A|^A}, B, C, D, E."),FF(2,"B: only one arrow arrives. Two."),FF(3,"C: directly, five. Through B, two minus four: minus two. Keep minus two."),FF(4,"D: through B, eight. Through C, minus two plus three: one. Keep one."),FF(5,"E: through C, four. Through D, two. Keep two.")]),
 ('Trap',[P('Look at the arrows that <b>arrive</b> in y, not those that leave.',"The trap: here you look at the arrows that arrive. Dijkstra looks at the arrows that leave."),P('You find a circuit? No tri topologique → use Ford.',"And if at some moment every point has a predecessor, there is a circuit. Then use Ford.")])]),
('24','Ch4 – EXAMEN','Ford, and Série 3 ex 2',[
 ('',[H('No good order? <span class=red>Repeat until nothing changes.</span>',"There are circuits. So there's no good order. The idea of Ford: recalculate everything, until nothing changes.")]),
 ('What a row means',[P('Row k = the best road with <b>at most k arrows</b>.',"Row k of the table means: the best road with at most k arrows. That's the key."),P('A shortest road never visits a point twice → at most n − 1 arrows.',"A good road never passes twice at the same point. So it has at most n minus one arrows."),C('so','if row <b>n</b> still changes, a loop is making it shorter: circuit absorbant',"So if row n still changes, it's because a loop makes the road shorter. Circuit absorbant!",'red')]),
 ('Watch it',[FR([GR(F_P,F_E,350)+FT(fL,'ABCD',i) for i in (0,1,2,3,4)],"Row zero: only the start."),FF(1,"One arrow: B is four, C is three."),FF(2,"Two arrows. C, through B: four minus two is two. D, through C: use the row above! Three plus two, five."),FF(3,"Three arrows. D becomes four, because C became two."),FF(4,"Row four is the same as row three. Finished.")]),
 ('Série 3, exercise 2',[Q('from a, n = 5 points: go up to k = 5'),FR([GR(E2_P,E2,350),GR(E2_P,E2,350)+FT(eL,'abcde',3),GR(E2_P,E2,350)+FT(eL,'abcde',5),GR(E2_P,E2,350,{'a':'r','d':'r','e':'r','b':'r'},{2:'r',6:'r',4:'r',0:'r'})+FT(eL,'abcde',5)],"Now the exercise. Five points, so go to row five if necessary. Do rows one to three. Pause here. ... ..."),FF(1,"Here are rows zero to three. Check c in row three. Through e: minus five, minus five, minus ten."),FF(2,"Row four: {a|^A} itself becomes minus one. And row five still changes."),FF(3,"So there is a circuit absorbant: {a|^A}, d, e, b, {a|^A}. Minus two, minus three, plus three, plus one: minus one.")]),
 ('Trap',[P('Use the row <b>above</b>, never the row you are writing.',"The trap: always use the row above. Never the values that you just wrote."),P('The posted correction does not say it: write “pas de plus court chemin”.',"The posted correction doesn't mention this loop. In the exam, say it: there is no shortest path.")])]),
('25','Ch4 – EXAMEN','Floyd: all pairs',[
 ('',[H('Is it shorter if I <span class=red>stop in Sfax</span>?',"From Tunis to Gabès: is it shorter if I stop in Sfax? Floyd asks this question for every pair, and every possible stop.")]),
 ('The idea',[P('Allow one more stop i at each step. Ask, for each pair (x, y):',"At each step, allow one more city as a stop."),F('M[x, i] + M[i, y] &lt; M[x, y] ?',"For each pair, ask: is the road through i shorter than what I have? If yes, replace."),P('3 loops: i, then x, then y → O(n³)',"Three loops. The stop is the outside one.")]),
 ('Watch it',[FR([GR(Y_P,Y_E,300,bend={'13':22,'31':22})+FM(yS,'1234',i,f'i={i}' if i else '') for i in range(5)],"The graph of the course. The first table: only the direct arrows. Zero on the diagonal."),
  FF(1,"Stop at one. In green: the row and the column of one. They don't change. To go from three to two: three to one, plus one to two. One plus four: five."),
  FF(2,"Stop at two. One to three: four minus two is two. Better than three. One to four: four minus four is zero."),
  FF(3,"Stop at three. One to four: two minus three is minus one. And two can now reach one."),
  FF(4,"Stop at four: nothing leaves four. No change. Finished.")]),
 ('The fast way by hand',[P('1. mark row i and column i',"By hand: mark the row and the column of i."),P('2. skip every cell with ∞ in one of them',"Skip the infinite ones."),P('3. add the 2 marked cells, compare',"Add the two marked cells, and compare."),P('Negative on the diagonal → circuit absorbant.',"And if a negative number appears on the diagonal, it's a circuit absorbant.")])]),
('26','Ch4 – EXAMEN','Série 3 ex 3: Floyd on 7 points',[
 ('',[H('49 cells × 7 steps? <span class=grn>Only 13 changes.</span>',"Seven points, forty nine cells, seven steps. It looks terrible. But only thirteen changes in total.")]),
 ('The graph',[FR([GR(G_P,G_E,430,und=True)],"No arrows, so the table is symmetric. You only need one half. Write the first table. Pause here."),W()]),
 ('The steps that change something',[FR([FM(gS,'abcdefg',0),FM(gS,'abcdefg',1,'a'),FM(gS,'abcdefg',2,'b'),FM(gS,'abcdefg',3,'c'),FM(gS,'abcdefg',6,'f')],"The start: only the edges."),FF(1,"Stop at {a|^A}. One change: b to d, two plus three, five."),FF(2,"Stop at b. {a|^A} to e: five. d to e: eight."),FF(3,"Stop at c: the big one. Five changes. {a|^A} to e is now four. d to e is six."),FF(4,"d and e change nothing. Stop at f: now everybody can reach g. Five changes. And g is the end of the line, so it changes nothing.")]),
 ('Careful',[C('d – e = 6','the posted correction goes back to 8 later: a copy mistake',"In the posted correction, the cell d e goes back to eight. That's a copy mistake. In Floyd, a distance never goes up.",'red')])]),
('27','Ch4 – EXAMEN','Kruskal: the cheapest network',[
 ('',[H('Connect everybody. <span class=red>Pay the minimum.</span>',"Connect all the houses to electricity, and pay as little as possible. Kruskal.")]),
 ('The idea',[P('Take the <b>cheapest</b> edge. Then the next one. Refuse it if it closes a <b>cycle</b>.',"Sort the edges. Take the cheapest. Then the next one. Refuse it only if its two ends are already connected: it would close a cycle, so you'd pay for nothing."),P('Stop at n − 1 edges.',"Stop at n minus one edges.")]),
 ('Watch it',[FR([GR(K_P,K_E,390,und=True)+NT('9 points → 8 edges'),KF(2),KF(3),KF(5),KF(7),KF(len(kS)-1)],"The graph of the course. Nine points, so eight edges."),
  FF(1,"Weight one first. {ah|^A H}, de, di: accepted."),
  FF(2,"Next, ei. But e and i are already connected, through d. Refuse it."),
  FF(3,"hi, and fg: accepted. Two groups join."),
  FF(4,"Weight two. ab: accepted. bh: refused, it would close a cycle."),
  FF(5,"ci: accepted. cd: refused. bc and ch: refused. ef, with three: accepted. Eight edges. The total is twelve.")]),
 ('Why does it work?',[C('glouton','the best choice now, never look back',"It is a [glouton], a greedy algorithm. It never looks back.",'red'),P('Usually greedy is not optimal. Kruskal is the lucky exception.',"Usually, greedy isn't optimal. Kruskal is an exception: it's always optimal."),P('Same weights? Another tree is possible, but the <b>total is the same</b>.',"With equal weights, your friend can have another tree. But the total is always the same.")]),
 ('Trap',[P('A new edge between two <b>different</b> groups is always fine, even if both groups are big.',"The trap: check the groups, not only the triangles. Same group: refuse. Different groups: accept.")])]),
('28','Ch4 – EXAMEN','PVC: two greedy tours',[
 ('',[H('5 cities, and back home. <span class=red>The shortest tour?</span>',"Visit every city once, and come back home. The [voyageur de commerce]. Easy to say, very hard to solve.")]),
 ('Euler or PVC?',[C('Euler','every <b>edge</b> once: easy',"Don't mix them. Euler: every line once. Easy.",'grn'),C('PVC','every <b>city</b> once: NP-difficile, no known fast method',"The salesman: every city once. No fast exact method is known. So we use a greedy one, and accept a good tour.",'red')]),
 ('Glouton 1',[Q('AE 1, BD 1, AB 2, AC 3, AD 3, BE 3, DE 3, BC 4, CE 4, CD 5'),P('Kruskal, with another rule: refuse if a city gets <b>3 roads</b>, or if the loop closes <b>too early</b>.',"Greedy one: like Kruskal, with two other rules. Refuse if a city gets three roads. Refuse if the loop closes too early."),D('✓','AE, BD, AB, CE, CD','n edges = 5',"We take {AE|^A E}, BD, {AB|^A B}. Then most are refused. Then CE, and CD."),F('A-B-D-C-E-A = 13',"The tour costs thirteen.")]),
 ('Glouton 2',[Q('AE 1, BD 1, AB 2, AC 3, AD 3, BE 3, DE 3, BC 4, CE 4, CD 5'),D('1','Kruskal: AE, BD, AB, AC = 7','cheapest tree',"Greedy two: start from the cheapest tree."),D('2','double every edge','all degrees even → Euler',"Double every edge. Now all degrees are even. So Euler says: a tour exists."),D('3','E-A-C-A-B-D-B-A-E','walk around the tree',"Walk around the tree."),D('4','E-A-C-B-D-E = 1+3+4+1+3 = 12','skip the visited cities',"Skip the cities that you've already seen. Twelve: here it's even the best tour."),P('Guarantee: never more than 2 × the optimum (if a direct road is never longer than a detour).',"The guarantee: never more than two times the best, if a direct road is never longer than a detour.")]),
 ('Trap',[P('A tour has <b>n</b> edges, a tree has n − 1.',"Two remarks. A tour has n edges, a tree n minus one."),P('Slide 48 announces 12 for E-A-B-D-C-E. That tour is 13.',"And slide forty eight gives twelve for another tour, which really costs thirteen.")])]),
('29','Examen – EXAMEN','Which method is this question?',[
 ('',[H('A long text. <span class=red>What does it want?</span>',"The exam gives you long texts. Here's how to know what they want.")]),
 ('“Formuler”, “développer un modèle”',[D('1','what do I choose? → variables + unit','',"To write a model, always the same order. What do I choose?"),D('2','yes/no? → {0,1}. a quantity? → ≥ 0','type',"Yes or no, or a quantity?"),D('3','objective: same unit everywhere','max / min',"The objective."),D('4','one constraint per sentence','+ comment',"One constraint per sentence."),D('5','a fixed cost? → link x ≤ K y','never forget',"A fixed cost? Add the link.")]),
 ('Words → method',[T([['you read','you use'],['mix, transport','PL'],['open, install, choose','0/1, charge fixe'],['cover, guard, watch','set covering'],['conflict, time slots','coloration'],['shortest, negative?','Dijkstra / Ford'],['connect all, cheapest','Kruskal']],"Mix, or transport: a linear program. Open, or install: yes or no variables, with fixed costs. Cover, or guard: set covering. Conflicts: coloring. Shortest: look for negative weights. Connect everybody: Kruskal.")]),
 ('What came',[T([['exam','questions'],['GL 2025','mélange, coloration'],['RT 2025','Dijkstra, Ford, transport'],['2026','localisation, covering']],"In twenty twenty five: blending and coloring. For {RT|R T}: Dijkstra, Ford and transport. In twenty twenty six: location with fixed costs, and covering."),P('Models every time. So train the formulation first, then the tables.',"There is a model to write every time. No promise for this year, but train that first. Then the tables of the graphs.")])]),
('30','Examen 2026','Problem 1: factories, depots',[
 ('',[H('5 factories, 3 depots, <span class=red>10 points</span>',"January twenty twenty six. Tomo makes canned tomatoes. Which factories and which depots should it open? Ten points.")]),
 ('The statement',[Q('5 usines (Oᵢ) → 3 dépôts → 4 clients (Dₖ)','cost cᵢⱼ usine→dépôt, tⱼₖ dépôt→client (per tonne)','fixed costs Fᵢ (usine) and Gⱼ (dépôt)'),FR([GV({**{f'u{i}':(120,60+85*(i-1),'b',f'U{i}') for i in range(1,6)},**{f'd{i}':(450,110+120*(i-1),'b',f'D{i}') for i in range(1,4)},**{f'c{i}':(780,75+100*(i-1),'b',f'C{i}') for i in range(1,5)}},[(f'u{i}',f'd{j}') for i in range(1,6) for j in range(1,4)]+[(f'd{j}',f'c{k}') for j in range(1,4) for k in range(1,5)],460,ec={i:'x' for i in range(27)})],"From the factories, to the depots, to the clients. The text asks for a generic model. So: letters, not numbers. Write it. Pause here."),W()]),
 ('1. Variables',[Q('usine i → dépôt j → client k','costs cᵢⱼ, tⱼₖ, fixed Fᵢ, Gⱼ, capacity Oᵢ, demand Dₖ'),D('xᵢⱼ','tonnes from usine i to dépôt j','≥ 0',"Two quantities: from factory to depot,"),D('yⱼₖ','tonnes from dépôt j to client k','≥ 0',"from depot to client."),D('uᵢ','1 if usine i is open','{0,1}',"And two yes or no decisions: factory open,"),D('vⱼ','1 if dépôt j is open','{0,1}',"depot open.")]),
 ('2. Objective',[Q('xᵢⱼ, yⱼₖ tonnes · uᵢ, vⱼ open'),D('min','Σᵢⱼ cᵢⱼ xᵢⱼ','make + move to depot',"Minimise. Production and first transport."),D('+','Σⱼₖ tⱼₖ yⱼₖ','move to client',"Second transport."),D('+','Σᵢ Fᵢuᵢ + Σⱼ Gⱼvⱼ','fixed costs',"And the fixed costs, for what is open.")]),
 ('3. Constraints',[Q('xᵢⱼ, yⱼₖ tonnes · uᵢ, vⱼ open · capacity Oᵢ · demand Dₖ'),D('usine','Σⱼ xᵢⱼ ≤ Oᵢ uᵢ ∀i','capacity + open',"Each factory: at most its capacity, and zero if closed. Capacity and link, in one line."),D('client','Σⱼ yⱼₖ ≥ Dₖ ∀k','demand',"Each client gets his demand."),D('dépôt','Σᵢ xᵢⱼ = Σₖ yⱼₖ ∀j','in = out',"Each depot: what enters, leaves."),D('dépôt','Σₖ yⱼₖ ≤ M vⱼ ∀j','link, M = ΣDₖ = 900',"And nothing passes in a closed depot. There's no capacity in the text, so M is the total demand: nine hundred."),D('','x, y ≥ 0 ; u, v ∈ {0,1}','types',"And the types.")]),
 ('What they check',[P('in = out for the depots, and the link <b>≤ M v</b>: the 2 lines people forget.',"The two lines that people forget: in equals out, and the link of the depots."),P('Name: localisation à charges fixes. Type: PLNE mixte.',"The name of the problem: location with fixed costs. The type: mixed."),P('To check with a solver: open U2, U3, U5, D2, D3. Cost 700 500.',"With the numbers, a solver opens factories two, three and five, and depots two and three. Total: seven hundred thousand five hundred.")])]),
('31','Examen 2026','Problem 2: the museum',[
 ('',[H('1 guard at a door watches <span class=red>2 rooms</span>',"Problem two. A museum. A guard stands at a door, and watches the two rooms of this door. How many guards?")]),
 ('Recognise it',[FR([MU()],"Ten rooms, and small grey points: the doors. Which kind of problem is it? What are the variables? Pause here."),W()]),
 ('The model',[Q('cover every room, with as few guards as possible'),C('set covering','places = <b>doors</b>, customers = <b>rooms</b>',"Cover all the rooms, with as few guards as possible: set covering. The places are the doors. The customers are the rooms.",'red'),D('xⱼ','1 if a guard stands at door j','{0,1}',"One variable per door."),D('min','Σⱼ xⱼ','',"Minimise the guards."),D('∀i','Σⱼ aᵢⱼ xⱼ ≥ 1','aᵢⱼ = 1 if door j touches room i',"And each room has a guard on at least one of its doors. {aij|^A i j} is one, if door j touches room i. That's the generic form that the text asks for.")]),
 ('With the letters',[T([['room','constraint'],['A','AB + AC + AF + AG ≥ 1'],['B','AB + BH ≥ 1'],['C','AC + CD ≥ 1'],['D','CD + DE + DF ≥ 1'],['E','DE ≥ 1'],['F','AF + DF ≥ 1'],['G','AG + GI ≥ 1'],['H','BH + HI ≥ 1'],['I','GI + HI + IJ ≥ 1'],['J','IJ ≥ 1']],"One line per room, read on the map. E and J have only one door. So these two guards are obligatory.")]),
 ('How many?',[FR([MU(('DE','IJ'),('D','E','I','J')),MU(('DE','IJ','AC','AF','GI','BH'),tuple('ABCDEFGHIJ'))],"Start with these two. They cover D, E, I and J."),FF(1,"Now C, F and G: no door touches two of them. So one guard each. And H, with B, needs one more. Two, plus three, plus one: six."),F('minimum: 6 guards',"Six guards. All the possibilities were checked by computer. And the entrance door only watches one room, so it never helps.")]),
 ('Trap',[P('One variable per <b>door</b>, one constraint per <b>room</b>. Not the opposite.',"The trap: one variable per door, one constraint per room. If you swap them, you lose the exercise.")])]),
('32','Examen 2025','The key lines, GL and RT',[
 ('',[H('GL 2025 and RT 2025. <span class=red>The key lines.</span>',"The two exams of twenty twenty five. Only the key lines. The full corrections are in the hub.")]),
 ('GL 1: the medicine',[Q('1000 kg with 6 ingredients, min cost','active 80–85 %, impurities ≤ 0.6 %…'),D('name','mélange, PL','kilos can be fractions',"One: a medicine. It's a blending problem, with real variables."),D('lot','Σ xᵢ = 1000','kg',"The variables: kilos of each ingredient. The total is one thousand."),D('%','800 ≤ 0.95x₁ + 0.80x₂ + … ≤ 850','80–85 % of 1000',"Eighty to eighty five percent of one thousand: two constraints."),P('<b>Trap:</b> turn % into kg of the lot.',"The trap: turn the percentages into kilos.")]),
 ('GL 2: the exam planning',[Q('5 courses, conflicts C1–C2, C2–C4, C4–C5, C5–C3, C3–C1'),D('name','coloration de graphe','slot = colour',"Two: plan exams, in as few slots as possible. Coloring. A slot is a color."),D('','Σₖ xᵢₖ = 1','one slot each',"Each course has one slot."),D('','xᵢₖ + xⱼₖ ≤ 1','each conflict, each slot',"Two courses in conflict: not in the same slot."),D('','xᵢₖ ≤ yₖ','link',"And the link with the slot that is used."),P('A cycle of 5 (odd) → 3 slots.',"The conflicts form a cycle of five. Odd: so two colors aren't enough. Three slots.")]),
 ('RT 2: negative circuit?',[Q('n = 6: run Ford up to k = 6'),D('k=5','0, 0, 4, −1, 1, 5','',"{RT|R T}, twenty twenty five: is there a negative circuit? Six points. Run Ford until row six."),D('k=6','0, 0, 4, −1, <b class=red>−1</b>, 5','still changes',"Row six still changes. So yes."),F('2 → 4 → 5 → 2 = −1 + 0 − 1 = −2',"And show the circuit: minus two. That's a complete answer.")]),
 ('RT 3: transport',[Q('3 plants → 4 cities'),D('','Σⱼ xᵢⱼ ≤ offer i','each plant',"Transport: each plant gives at most its offer."),D('','Σᵢ xᵢⱼ ≥ demand j','each city',"Each city gets its demand."),P('Not enough offer? Add uⱼ = missing quantity, with a penalty in the objective.',"And if there isn't enough: add a variable for what is missing, with a penalty. That was the last question. Good luck!")])]),
]
SAY={'PLNE':'P L N E','PL':'P L','RO':'R O','PVC':'P V C','OK':'okay','VB':'V B'}
_rx=re.compile(r'\{[^}]*\}|\[[^\]]*\]|(?<![\w/])('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+r')(?!\w)')
def _fix(s):return _rx.sub(lambda m:'{%s|%s}'%(m[1],SAY[m[1]]) if m[1] else m[0],s) if s else None
R=[(i,c.replace('Examen – EXAMEN','Examen'),t,[(st,[(k,d,_fix(s)) for k,d,s in its]) for st,its in sc]) for i,c,t,sc in R]
META['titre']=META['titre'].replace('32 vidéos','%d vidéos'%len(R))
