'''Images → vidéo. usage : python3 render.py stills|film <matiere> <id ...>
stills = planche de contrôle work/<matiere>/<id>/m.jpg, à regarder AVANT film. film → work/<matiere>/final/<id>.mp4 + .jpg'''
import sys,json,subprocess,os,time
from playwright.sync_api import sync_playwright
mode,mat=sys.argv[1:3];O=f'work/{mat}'
def load(b,id):
    g=b.new_page(viewport=dict(width=1080,height=1920));g.goto('file://'+os.path.abspath('engine.html'));r=json.load(open(f'{O}/{id}/r.json'))
    g.evaluate('document.fonts.load("700 20px Poppins")');rep=g.evaluate('r=>init(r)',r);return g,r,rep
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for id in sys.argv[3:]:
        if mode=='film' and os.path.exists(f'{O}/final/{id}.mp4'):continue
        g,r,rep=load(b,id)
        if mode=='stills':
            print(id,rep)
            s=r['scenes'];
            for i in range(len(s)):
                t=(s[i+1]['at'] if i+1<len(s) else r['dur'])-.4
                if s[i]['items'][-1]['k']=='w': t=s[i]['items'][-1]['at']+1.5
                g.evaluate(f'seek({t})');g.screenshot(path=f'{O}/{id}/s{i:02d}.jpg',type='jpeg',quality=80)
            subprocess.run(f"montage {O}/{id}/s*.jpg -tile 5x -geometry 380x+5+5 {O}/{id}/m.jpg",shell=True)
        else:
            t0=time.time();o=f'{O}/{id}/v.mp4'
            f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','22','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
            last=None;im=None
            for i in range(int(r['dur']*30)):
                s=g.evaluate(f'seek({i/30})')
                if s!=last: im=g.screenshot(type='jpeg',quality=90);last=s
                f.stdin.write(im)
            f.stdin.close();assert f.wait()==0
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i',o,'-i',f'{O}/{id}/v.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-ac','1','-b:a','64k','-movflags','+faststart','-shortest',f'{O}/{id}/f.mp4'],check=True)
            os.makedirs(O+'/final',exist_ok=True);os.rename(f'{O}/{id}/f.mp4',f'{O}/final/{id}.mp4');subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','0.05','-i',f'{O}/final/{id}.mp4','-frames:v','1','-vf','scale=720:-1','-q:v','4',f'{O}/final/{id}.jpg'],check=True);print(id,round(r['dur']),'s in',round(time.time()-t0),flush=True)
        g.close()
    b.close()
