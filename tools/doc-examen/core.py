import re,html,base64
from svg import *
import os
ICI=os.path.dirname(os.path.abspath(__file__))
NS=ICI+'/node_modules/@fontsource/'
def ff(fam,pkg,w,st='normal'):
    d=base64.b64encode(open(f'{NS}{pkg}/files/{pkg}-latin-{w}-{st}.woff2','rb').read()).decode()
    return f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};font-display:block;src:url(data:font/woff2;base64,{d}) format('woff2')}}"
FONTS='\n'.join([ff('Plex','ibm-plex-sans',400),ff('Plex','ibm-plex-sans',600),ff('Plex','ibm-plex-sans',700),ff('News','newsreader',500),ff('News','newsreader',500,'italic'),ff('JB','jetbrains-mono',400),ff('JB','jetbrains-mono',700)])
PARTS={'0':('Mode d’emploi','#1F1A14'),'A':('Chronogrammes','#8E2B22'),'B':('Code sans blocage','#2C5664'),'C':('DMA','#3B6B45'),'D':('NVIC et Cortex-M','#9A6B1A'),'E':('FSM et conception','#5B4A86'),'F':('Bases : GPIO, mémoire, série','#4E5B66'),'G':('Questions de cours et pièges','#7B2D5A'),'H':('Annexe : tout retrouver','#1E5F6B')}
PAGES=[];IDX={}
def page(key,part,title,body,si=None,idx=()):
    PAGES.append(dict(key=key,part=part,title=title,body=body,si=si))
    for t in idx:IDX.setdefault(t,[]).append(key)
KW=r'\b(void|volatile|static|const|uint8_t|uint16_t|uint32_t|int8_t|int|float|char|if|else|while|for|return|switch|case|break|struct|typedef|enum|define|include)\b'
def code(src,hi=(),cap=None,cls=''):
    if src.endswith(('.c','.h')) and '\n' not in src:src=open(ICI+'/code/'+src).read()
    out=[]
    for l in src.strip('\n').split('\n'):
        m=re.search(r'(?<!:)//',l);c='';
        if m:l,c=l[:m.start()],l[m.start():]
        l=html.escape(l,quote=False)
        for h in sorted(hi,key=len,reverse=True):
            l=re.sub(r'(?<![\w])'+re.escape(html.escape(h,quote=False))+r'(?![\w])',lambda m:'\x01'+m[0]+'\x02',l)
        l=re.sub(KW,r'<b>\1</b>',l).replace('\x01','<mark>').replace('\x02','</mark>')
        out.append(l+(f'<i>{html.escape(c,quote=False)}</i>' if c else ''))
    return (f'<div class="cap">{cap}</div>' if cap else '')+f'<pre class="{cls}">'+'\n'.join(out)+'</pre>'
def tb(rows,w=None,cls='',head=True):
    cg='<colgroup>'+''.join(f'<col style="width:{x}%">' for x in w)+'</colgroup>' if w else ''
    h='<thead><tr>'+''.join(f'<th>{x}</th>' for x in rows[0])+'</tr></thead>' if head else ''
    return f'<div class="tw"><table class="{cls}">{cg}{h}<tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in (rows[1:] if head else rows))+'</tbody></table></div>'
def two(*a,r=''):return f'<div class="two {r}">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
def note(k,t):
    n={'piege':'Piège','sujet':'Énoncé','rep':'À écrire','ecart':'Écart du cours','astuce':'Astuce','verif':'Vérifié','att':'Attention'}[k]
    return f'<div class="note {k}"><b class="lb">{n}</b>{t}</div>'
def h(t):return f'<h3>{t}</h3>'
def p(t):return f'<p>{t}</p>'
def ol(*a):return '<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def ul(*a):return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def c(t):return f'<code>{html.escape(t,quote=False)}</code>'
def fc(s,t):return f'<figure>{s}<figcaption>{t}</figcaption></figure>'
CSS='''
@page{size:A4;margin:0}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#F4EEE0;color:#1F1A14;font:400 10.2pt/1.36 Plex,'Segoe UI',Arial,sans-serif}
code,pre,.m,.big{font-variant-ligatures:none;font-feature-settings:'liga' 0,'calt' 0;font-family:JB,Menlo,Consolas,monospace}
a{color:inherit;text-decoration:none}
.bar{position:sticky;top:0;z-index:9;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;padding:10px 16px;background:#F4EEE0;border-bottom:1px solid #c9bfac}
.bar p{margin:0 auto 0 0;font-size:15px}.bar .doc{display:inline-block;background:#1F1A14;color:#fff;font:700 12px/1 JB,monospace;padding:5px 7px;border-radius:4px;margin-right:8px}
.bar button,.bar a{font:600 15px/1 Plex,sans-serif;padding:12px 18px;border-radius:6px;border:1px solid #7B2D26;cursor:pointer;background:#7B2D26;color:#fff}.bar a{background:transparent;color:#7B2D26}
.bar button:focus-visible,.bar a:focus-visible{outline:3px solid #2C5664;outline-offset:2px}
.page{--c:#1F1A14;position:relative;width:210mm;height:297mm;margin:18px auto;padding:9mm 15mm 11mm 17mm;background:#fff;overflow:hidden;break-after:page;box-shadow:0 1px 5px #1f1a1433}
.tab{position:absolute;top:0;width:8mm;height:27mm;background:var(--c);color:#fff;font:700 15pt/1 Plex;display:flex;align-items:center;justify-content:center;top:calc(14mm + var(--n)*29mm)}
.tab.l{left:0;width:6mm;font-size:11pt}.tab.r{right:0}
.top{display:flex;align-items:baseline;justify-content:space-between;gap:10px;border-bottom:1.6pt solid var(--c);padding-bottom:1.6mm;margin-bottom:2.6mm}
.top h2{margin:0;font:500 20pt/1.1 News,Georgia,serif;letter-spacing:-.01em}.top span{flex:none;font:600 9pt/1.2 Plex;color:var(--c);text-align:right}
.si{margin:0 0 2.6mm;padding:1.3mm 2.6mm;background:#F5F0E3;font-size:9.6pt}.si b{color:var(--c)}
.foot{position:absolute;left:17mm;right:15mm;bottom:4mm;display:flex;justify-content:space-between;font-size:8pt;color:#6b6253}.foot b{font-size:13pt;color:#1F1A14;line-height:1}
h3{margin:3mm 0 1.2mm;font:600 11.6pt/1.2 Plex;color:var(--c)}h3:first-child{margin-top:0}
p{margin:0 0 1.7mm}ol,ul{margin:0 0 1.8mm;padding-left:5.2mm}li{margin:0 0 .7mm}
code{font-size:.9em;background:#F3EEE0;padding:0 .5mm;border-radius:2px;overflow-wrap:anywhere}
pre{margin:0 0 2.2mm;padding:1.8mm 2.4mm;border:.7pt solid #b9ae97;border-left:2.4pt solid var(--c);background:#FCFAF4;font-size:8.35pt;line-height:1.35;white-space:pre;overflow-x:auto}pre b{font-weight:700}pre i{font-style:normal;color:#5d6b4a}
pre.s{font-size:8pt;line-height:1.29}
mark{background:#FCE9A9;color:inherit;border-radius:2px;box-shadow:0 0 0 .5pt #c79a2b}
.cap{font-weight:600;font-size:9.6pt;margin:1.4mm 0 .8mm}
.tw{margin:0 0 2.2mm}table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.3}th{text-align:left;font-weight:600;background:#EFE8D8;border-bottom:1pt solid #1F1A14}th,td{padding:.75mm 1.7mm;vertical-align:top;border:.5pt solid #c9bfac}td{overflow-wrap:anywhere}td:first-child{font-weight:600}
table.n td{font-weight:400}table.k td{text-align:center}table.k th{text-align:center}table.s{font-size:8.7pt}table.s td,table.s th{padding:.5mm 1.3mm}
table.alg td:first-child{font-weight:400}table.alg td{padding:.9mm 1.4mm}
.two{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.two.a{grid-template-columns:1.45fr 1fr}.two.b{grid-template-columns:1fr 1.35fr}.two>div{min-width:0}
.note{margin:0 0 2.2mm;padding:1.3mm 2.4mm;border:.8pt solid #b9ae97;font-size:9.6pt}.note .lb{display:inline-block;margin-right:2mm;font-size:8.4pt;color:#fff;background:#1F1A14;padding:.2mm 1.6mm;border-radius:2px}
.note.piege{border-color:#8E2B22}.note.piege .lb{background:#8E2B22}.note.rep{border-color:#3B6B45;background:#F3F8F0}.note.rep .lb{background:#3B6B45}.note.ecart{border-style:dashed;border-color:#9A6B1A}.note.ecart .lb{background:#9A6B1A}.note.sujet{background:#F7F3E8}.note.astuce .lb{background:#2C5664}.note.verif{border:0;padding:0;font-size:8.8pt;color:#4a4338}.note.verif .lb{background:#3B6B45}
.note p:last-child,.note ol:last-child,.note ul:last-child{margin-bottom:0}
.ck+ul,.ck ul{list-style:none;padding-left:0}
figure{margin:0 0 2.2mm}figcaption{font-size:8.8pt;color:#4a4338;margin-top:.5mm}.fig{display:block;width:100%;height:auto}.fig text{font-family:Plex,Arial,sans-serif}.fig text.m{font-family:JB,monospace}
.cover h1{font:500 30pt/1.02 News,Georgia,serif;letter-spacing:-.02em;margin:1mm 0 1mm}.cover .sub{font-size:11pt;margin-bottom:2.5mm}
.toc{columns:3;column-gap:5mm;font-size:8.6pt;line-height:1.3}.toc div{margin-bottom:1.2mm}.toc strong{display:block;color:var(--k);font-size:10pt;border-bottom:.8pt solid var(--k);margin-bottom:.5mm;break-after:avoid}.toc a{break-inside:avoid;display:flex;justify-content:space-between;gap:6px}
.ix{columns:4;column-gap:5mm;font-size:8pt;line-height:1.34;overflow-wrap:anywhere}.ix span{display:flex;justify-content:space-between;gap:4px;break-inside:avoid;border-bottom:.4pt dotted #b9ae97}.ix a{white-space:nowrap;font-weight:600}
.gl{columns:2;column-gap:6mm;font-size:8.9pt;line-height:1.3}.gl div{break-inside:avoid;padding:.55mm 0;border-bottom:.4pt solid #ddd3bd}.gl i{color:#4a4338}
.big{font:600 13pt/1.3 JB,monospace;margin:1mm 0 2mm}
section{scroll-margin-top:66px}
@media screen and (max-width:860px){.bar{flex-wrap:nowrap;gap:8px;padding:8px 12px}.bar p{font-size:13.5px}.bar a span{display:none}.bar button,.bar a{padding:12px 13px}body{font-size:16px}.page{width:auto;height:auto;margin:10px 0;padding:18px 16px 46px;box-shadow:none}.tab{display:none}.foot{left:16px;right:16px;bottom:12px}.two,.two.a,.two.b{display:block}pre,pre.s{font-size:12.5px}.tw,figure{overflow-x:auto}.tw table{min-width:520px;font-size:14px}.fig{min-width:620px}.top{display:block}.top h2{font-size:26px}.toc{columns:1;font-size:15px}.ix{columns:2;font-size:13px}.gl{columns:1;font-size:15px}.note,.si,figcaption,.cap{font-size:15px}h3{font-size:18px}.cover h1{font-size:40px}.big{font-size:18px;overflow-wrap:anywhere}}
@media print{body{background:#fff}.bar,.hubnav{display:none!important}.page{margin:0;box-shadow:none}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
def render(out,title,prefix):
    num={p_['key']:i+1 for i,p_ in enumerate(PAGES)}
    def ref(m):
        ks=m[1].split(',');return 'p.&nbsp;'+', '.join(f'<a href="#p{num[k]}">{num[k]}</a>' for k in ks)
    keys=list(PARTS);body=''
    toc='<div class="toc">'
    for k,(n,col) in PARTS.items():
        if k=='0':continue
        toc+=f'<div style="--k:{col}"><strong>{k} · {n}</strong>'+''.join(f'<a href="#p{num[q["key"]]}"><span>{q["title"]}</span><b>{num[q["key"]]}</b></a>' for q in PAGES if q['part']==k)+'</div>'
    toc+='</div>'
    import unicodedata
    nk=lambda s:unicodedata.normalize('NFD',s.lower().strip('_/').replace('œ','oe')).encode('ascii','ignore')
    ix='<div class="ix">'+''.join(f'<span>{html.escape(t,quote=False)}<a href="#p{num[v[0]]}">{", ".join(str(num[x]) for x in sorted(set(v),key=lambda x:num[x]))}</a></span>' for t,v in sorted(IDX.items(),key=lambda x:nk(x[0])))+'</div>'
    for i,q in enumerate(PAGES):
        n,col=PARTS[q['part']];t=q['part'] if q['part']!='0' else '?'
        b=q['body'].replace('@@TOC@@',toc).replace('@@INDEX@@',ix).replace('@@N@@',str(len(PAGES)))
        b=re.sub(r'\{\{([\w,]+)\}\}',ref,b)
        si=f'<p class="si"><b>Tu es ici si :</b> {re.sub(r"{{([^}]+)}}",ref,q["si"])}</p>' if q['si'] else ''
        head='' if q['key']=='cover' else f'<div class="top"><h2>{q["title"]}</h2><span>{"" if q["part"]=="0" else q["part"]+" · "}{n}</span></div>'
        b=b.replace('« ','«&nbsp;').replace(' »','&nbsp;»')
        body+=f'<section class="page {"cover" if q["key"]=="cover" else ""}" id="p{i+1}" style="--c:{col};--n:{keys.index(q["part"])}"><i class="tab l" aria-hidden="true" style="font-style:normal">{t}</i><i class="tab r" aria-hidden="true" style="font-style:normal">{t}</i>{head}{si}{b}<div class="foot"><span>Bas niveau · document d’examen · non officiel</span><b>{i+1}</b></div></section>\n'
    bar='<div class="bar"><p><span class="doc">DOC</span>'+f'{len(PAGES)} pages A4, recto verso</p><button type="button" onclick="window.print()">Imprimer</button><a href="document-examen.pdf" download><span>Télécharger le </span>PDF</a></div>'
    H=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="Document imprimable pour l’examen de programmation bas niveau : chronogrammes, code sans blocage, DMA, NVIC, FSM, sujets résolus, annexe complète des registres.">
<style>{FONTS}{CSS}</style>
<script src="{prefix}assets/catalog.js"></script>
<script src="{prefix}assets/page-nav.js"></script>
</head>
<body>
{bar}
<main>
{body}</main>
<script>if(location.hash==='#imprimer')addEventListener('load',function(){{document.fonts.ready.then(function(){{window.print()}})}});</script>
</body>
</html>
'''
    open(out,'w').write(H);return num
