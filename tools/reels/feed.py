"""Page à faire défiler. usage : python3 feed.py <matiere> <chemin de sortie .../extra/reels.html>
Les vidéos et images vont à côté, dans extra/reels/<id>.mp4 et <id>.jpg.
Met aussi à jour assets/reels-data.js, lu par la page « Tous les reels » et par l'accueil. Le lecteur est commun : assets/reels.js et assets/reels.css."""
import sys,json,html,importlib,subprocess
from pathlib import Path
sys.path[:0]=['scripts','.'];k,out=sys.argv[1:3];M=importlib.import_module(k);m=M.META
D=Path(__file__).resolve().parent;root=D.parents[1];out=Path(out).resolve();data=root/'assets/reels-data.js'
L=[[r[0],r[1],r[2]] for r in M.R]+[list(x) for x in m.get('hors_moteur',[])]
L=[r+[m['bg'].get(r[1][2],'#F5ECD7')] for r in sorted(L)]
dur=sum(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out.with_suffix('')/f'{r[0]}.mp4'],capture_output=True,text=True,check=True).stdout) for r in L)
E=dict(id=k,nom=m['matiere'],titre=m['titre'],page=out.relative_to(root).as_posix(),min=round(dur/60),note=m['note'],reels=L)
P='window.HUB_REELS = ';T=data.read_text() if data.exists() else P+'[]'
A=json.loads(T[T.index(P)+len(P):].rstrip().rstrip(';'))
i=next((i for i,x in enumerate(A) if x['id']==k),len(A));A[i:i+1]=[E]
data.write_text('/* Écrit par tools/reels/feed.py : ne pas modifier à la main. */\n'+P+'[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in A)+'\n];\n')
def page(o,cle,titre):
    s=(D/'feed.html').read_text()
    for a,b in {'__R__':'../'*(len(o.relative_to(root).parts)-1),'__TITRE__':html.escape(titre),'__CLE__':cle}.items():s=s.replace(a,b)
    o.write_text(s)
page(out,k,f"{m['matiere']} · {m['titre']}");page(root/'reels.html','','Tous les reels · The Hub')
print(out,len(L),'reels,',E['min'],'min')
