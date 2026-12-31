"""Briques des scripts de reels. Un reel = (id, chapitre, titre, [scène, ...]) ; une scène = (titre, [brique, ...]).
Dernier argument de chaque brique = la phrase dite par la voix. Sans phrase : la brique apparaît avec la suivante.
Dans une phrase : [mot] = prononcé en français ; ^A = la lettre A ; {affiché|prononcé} ; "..." = 1,1 s de silence."""
import re,html,subprocess
from functools import lru_cache
@lru_cache(None)
def _font(z,b):
    from PIL import ImageFont
    return ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','Poppins:style='+('Bold' if b else 'Medium')],capture_output=True,text=True).stdout,z)
def _w(t,z,b=0):return _font(z,b).getlength(t)
def H(t,s=None):return('h',t,s)            # accroche en très grand (1re scène)
def F(t,s=None):return('f',t,s)            # formule ou ligne de code sur bandeau sombre
def C(a,b,s=None,c=''):return('c',[a,b,c],s) # carte : terme, sens, couleur red|blu|grn
def D(n,f,w,s=None):return('d',[n,f,w],s)  # ligne de preuve ou de calcul : numéro, contenu, justification
def P(t,s=None):return('p',t,s)            # texte court
def T(rows,s=None):return('t',rows,s)      # tableau, 1re ligne = en-tête
def W(s=''):return('w','',s)               # compte à rebours de 5 s (exercice)
def K(code,s=None):
    """Bloc de code sur plusieurs lignes. §…§ = passage en rouge. 43 caractères par ligne au plus."""
    n=max(map(len,code.replace('§','').split('\n')));z=min(42,int(884/(.603*n)))
    if z<34:print('! code trop large',n,code[:40])
    h=re.sub('§(.+?)§',r'<b class=red>\1</b>',html.escape(code));h=re.sub(r'(//.*)',r'<i>\1</i>',h)
    return('k',f'<pre class=k style="font-size:{z}px">{h}</pre>',s)
def U(boxes,links,s=None):
    """Diagramme de classes UML. boxes = [(id, nom, x 0..1, rangée, genre, [membres])], genre : '' | 'i' interface | 'a' abstraite | 'x' rouge (violation, ajout).
    links = [(de, vers, genre, côté, étiquette)] ; genre : h hérite, r réalise, s association, d dépendance, a agrégation, c composition (losange côté « de »).
    côté : '' automatique, '>' ou '<' = contourner par la droite ou par la gauche. côté et étiquette sont facultatifs."""
    N,M=36,34;B={};rows={};W=960
    for id,nom,x,row,k,mem in boxes:
        w=max([_w(nom,N,1)+44]+[_w(m,M)+36 for m in mem]+([_w('«interface»',M)+36] if 'i' in k else []))
        h=58+(38 if 'i' in k else 0)+(len(mem)*44+14 if mem else 0)
        cx=min(max(x*W,w/2+3),W-w/2-3);B[id]=dict(n=nom,cx=cx,w=w,h=h,row=row,k=k,m=mem);rows[row]=max(rows.get(row,0),h)
    y=6;G=96;T={}
    for r in sorted(rows):T[r]=y;y+=rows[r]+G
    H=y-G+8;o=[]
    for b in B.values():b['y']=T[b['row']]
    for a in B.values():
        for b in B.values():
            if a is not b and a['row']==b['row'] and a['cx']<b['cx'] and a['cx']+a['w']/2+8>b['cx']-b['w']/2:print('! boîtes qui se touchent :',a['n'],b['n'])
    for l in links:
        a,b,k=B[l[0]],B[l[1]],l[2];side=l[3] if len(l)>3 else '';lab=l[4] if len(l)>4 else ''
        am,bm=a['y']+min(a['h'],70)/2+(8 if side else 0),b['y']+b['h']/2
        if side:
            d=1 if side=='>' else -1;X=W-6 if d>0 else 6
            if a is b:X=a['cx']+d*(a['w']/2+70);bm=a['y']+a['h']-30
            p=[(a['cx']+d*a['w']/2,am),(X,am),(X,bm),(b['cx']+d*b['w']/2,bm)]
        elif a['row']==b['row']:
            d=1 if b['cx']>a['cx'] else -1;ym=min(a['y']+a['h'],b['y']+b['h'],a['y']+70)-29;p=[(a['cx']+d*a['w']/2,ym),(b['cx']-d*b['w']/2,ym)]
        else:
            up=b['row']<a['row'];ya=a['y'] if up else a['y']+a['h'];yb=b['y']+b['h'] if up else b['y']
            mid=T[b['row']]+rows[b['row']]+G*.55 if up else T[b['row']]-G*.45
            p=[(a['cx'],ya),(b['cx'],yb)] if abs(a['cx']-b['cx'])<3 else [(a['cx'],ya),(a['cx'],mid),(b['cx'],mid),(b['cx'],yb)]
        q=p[:]
        def head(end,prev,L):
            dx,dy=end[0]-prev[0],end[1]-prev[1];n=(dx*dx+dy*dy)**.5 or 1;return dx/n,dy/n
        if k in 'hr':
            u,v=head(p[-1],p[-2],0);e=p[-1];c=(e[0]-u*28,e[1]-v*28);q[-1]=c
            tip=f'<polygon points="{e[0]},{e[1]} {c[0]-v*17},{c[1]+u*17} {c[0]+v*17},{c[1]-u*17}" fill="#fffdf8" stroke="#211C15" stroke-width="4"/>'
        else:
            u,v=head(p[-1],p[-2],0);e=p[-1];c=(e[0]-u*20,e[1]-v*20)
            tip=f'<path d="M{c[0]-v*13} {c[1]+u*13}L{e[0]} {e[1]}L{c[0]+v*13} {c[1]-u*13}" fill="none" stroke="#211C15" stroke-width="4"/>'
            if k in 'ac':
                u,v=head(p[1],p[0],0);e=p[0];m=(e[0]+u*19,e[1]+v*19);f=(e[0]+u*38,e[1]+v*38);q[0]=f
                tip+=f'<polygon points="{e[0]},{e[1]} {m[0]-v*13},{m[1]+u*13} {f[0]},{f[1]} {m[0]+v*13},{m[1]-u*13}" fill="{"#211C15" if k=="c" else "#fffdf8"}" stroke="#211C15" stroke-width="4"/>'
        o.append(f'<polyline points="{" ".join(f"{x:.0f},{z:.0f}" for x,z in q[::-1])}" fill="none" stroke="#211C15" stroke-width="4"{" stroke-dasharray=\"13 9\"" if k in "rd" else ""}/>'+tip)
        if lab:
            if side and a is b:lx,ly,an=p[1][0]+14,(p[1][1]+p[2][1])/2+12,'start'
            elif side:lx,ly,an=p[1][0]+(-12 if side=='>' else 12),(p[1][1]+p[2][1])/2+12,'end' if side=='>' else 'start'
            elif len(p)==2 and p[0][1]==p[1][1]:lx,ly,an=(p[0][0]+p[1][0])/2,p[0][1]-14,'middle'
            else:lx,ly,an=p[-1][0]+24,p[-1][1]+(42 if p[-1][1]<p[-2][1] else -10),'start'
            o.append(f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="{an}" font-size="34" font-weight="600" fill="#2B4FB3">{html.escape(lab)}</text>')
    for b in B.values():
        x,yy=b['cx']-b['w']/2,b['y'];c='#C9351F' if 'x' in b['k'] else '#211C15'
        o.append(f'<rect x="{x:.0f}" y="{yy}" width="{b["w"]:.0f}" height="{b["h"]}" rx="12" fill="#fffdf8" stroke="{c}" stroke-width="4"/>')
        t=yy+42
        if 'i' in b['k']:o.append(f'<text x="{b["cx"]:.0f}" y="{t-4}" text-anchor="middle" font-size="34" font-weight="500" fill="#2B4FB3">«interface»</text>');t+=38
        o.append(f'<text x="{b["cx"]:.0f}" y="{t}" text-anchor="middle" font-size="{N}" font-weight="700" fill="{c}"{" font-style=\"italic\"" if "a" in b["k"] else ""}>{html.escape(b["n"])}</text>')
        if b['m']:
            t+=16;o.append(f'<path d="M{x:.0f} {t}h{b["w"]:.0f}" stroke="{c}" stroke-width="3"/>')
            for m in b['m']:t+=44;o.append(f'<text x="{x+18:.0f}" y="{t-6}" font-size="{M}" font-weight="500" fill="#211C15">{html.escape(m)}</text>')
    return('u',f'<svg class=u width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}">{"".join(o)}</svg>',s)
def KB(t,s=None):return('kb',t,s)          # code pour C : le texte tel quel (< et & permis), commentaires // en vert, ligne commençant par ! = surlignée ; 42 caractères max
def G(rows,s=None,n=99,span=None):         # chronogramme : lignes (début, fin, texte, couleur) ; début == fin → évènement ; n = lignes visibles au départ
    a,b=span or (min(r[0] for r in rows),max(r[1] for r in rows));return('g',dict(rows=rows,n=n,a=a,b=b),s)
def UG(n,s):return('ug',n,s)               # affiche le chronogramme G de la scène jusqu'à la ligne n, avec la phrase
def Q(*lignes):return('q',list(lignes),None)   # énoncé ou données gardés à l'écran pendant toute la scène (sans voix, visible dès le début)
def epingler(R,pin):
    """pin = {(id, titre de scène): Q(...)} : ajoute l'énoncé en haut de ces scènes. Erreur si une scène n'existe pas."""
    vu=set();out=[]
    for id,ch,t,scs in R:
        n=[]
        for st,items in scs:
            q=pin.get((id,st))
            if q:vu.add((id,st));items=[q]+items
            n.append((st,items))
        out.append((id,ch,t,n))
    assert vu==set(pin),set(pin)-vu
    return out
def A_(s,hot=(),h=104):
    """Formule en allumettes : A_('11+1=111',hot=(0,5)) ; hot = allumettes ajoutées (plus claires)."""
    x,k,g,o=0,0,h*.27,''
    for c in s:
        if c=='1':
            y=k in hot;o+=f'<g transform="translate({x+g/2:.1f} 0) rotate({[2,-3,1,-1,3][k%5]} 0 {h/2})"><rect x="{-h*.045:.1f}" y="{h*.1:.1f}" width="{h*.09:.1f}" height="{h*.9:.1f}" rx="3" fill="{"#FFC24A" if y else "#C99A5B"}" stroke="#211C15" stroke-width="2.5"/><ellipse cy="{h*.1:.1f}" rx="{h*.085:.1f}" ry="{h*.12:.1f}" fill="{"#D6402B" if y else "#7B4A3A"}" stroke="#211C15" stroke-width="2.5"/></g>';x+=g;k+=1
        else:
            w,m,p=h*.42,h*.55,h*.18;x+=p
            d=f'M{x:.0f} {m:.0f}h{w:.0f}M{x+w/2:.0f} {m-w/2:.0f}v{w:.0f}' if c=='+' else f'M{x:.0f} {m-h*.11:.0f}h{w:.0f}M{x:.0f} {m+h*.11:.0f}h{w:.0f}'
            o+=f'<path d="{d}" stroke="#211C15" stroke-width="{h*.085:.1f}" stroke-linecap="round"/>';x+=w+p
    return f'<svg width="{x:.0f}" height="{h*1.05:.0f}" viewBox="0 {-h*.05:.0f} {x:.0f} {h*1.05:.0f}" style="display:inline-block;overflow:visible;vertical-align:middle">{o}</svg>'
