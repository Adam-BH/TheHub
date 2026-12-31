"""Page à faire défiler. usage : python3 feed.py <matiere> <chemin de sortie .../extra/reels.html>
Les vidéos et images vont à côté, dans extra/reels/<id>.mp4 et <id>.jpg."""
import sys,json,html,importlib
sys.path[:0]=['scripts','.'];k,out=sys.argv[1:3];M=importlib.import_module(k);m=M.META
L=[[r[0],r[1],r[2]] for r in M.R]+[list(x) for x in m.get('hors_moteur',[])]
L=[r+[m['bg'].get(r[1][2],'#F5ECD7')] for r in sorted(L)]
s=open('feed.html').read()
for a,b in {'__LISTE__':json.dumps(L,ensure_ascii=False),'__MATIERE__':html.escape(m['matiere']),'__TITRE__':html.escape(m['titre']),'__NOTE__':html.escape(m['note']),'__CLE__':k}.items():s=s.replace(a,b)
open(out,'w').write(s);print(out,len(L),'reels')
