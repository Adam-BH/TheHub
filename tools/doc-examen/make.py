"""Document d'examen de Bas niveau : page HTML + PDF.
npm install, puis python3 make.py. Les numéros de page, le sommaire et l'index se calculent seuls.
Une page = page(clé, partie, titre, contenu, « Tu es ici si », mots de l'index) ; {{clé}} = renvoi vers la page.
Chaque page doit tenir sur une A4 : le script affiche la place restante en mm et signale ce qui dépasse.
Le reel 34 cite des numéros de page : s'ils changent, il faut le refaire.
Partie H : verif_h.py compare adresses, bits et IRQ avec les fichiers de ST.
Tests du code : code/t*.c (gcc), code/run_spi.sh pour le SPI. Chronogrammes : sim.js."""
import partie_a,partie_b,partie_c,partie_d,partie_e,partie_f,partie_h
from core import *
from playwright.sync_api import sync_playwright
O=os.path.normpath(ICI+'/../../pages/gl3/sem1/bas-niveau/examen/document-examen.html')
render(O,'Bas niveau · Ch. 1–6 · Document d’examen à imprimer · Examen','../../../../../')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1300,height=1000));g.goto('file://'+O);g.evaluate('document.fonts.ready')
    for id,titre,mm,large in g.evaluate('''()=>[...document.querySelectorAll('.page')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect().top,m=Math.max(...[...s.children].filter(c=>!c.matches('.foot,.tab')).map(c=>c.getBoundingClientRect().bottom)),R=s.getBoundingClientRect().right-52;return [s.id,s.querySelector('h1,h2').textContent,Math.round((f-m)/3.78),[...s.querySelectorAll('pre,table')].filter(x=>x.scrollWidth>x.clientWidth+1||x.getBoundingClientRect().right>R).length]})'''):
        print(id,titre,mm,'mm','<<< dépasse' if mm<1 or large else '')
    g.pdf(path=O.replace('.html','.pdf'),prefer_css_page_size=True,print_background=True);b.close()
