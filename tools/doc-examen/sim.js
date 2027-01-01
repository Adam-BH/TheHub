/* moteur NVIC : PUSH 12, TC 6, POP 12. irq = {nom,pre,sub,dur,clr,ev:[...]}  clr = cycle du handler où le bit retombe (0 = au début, -1 = jamais) */
function nvic(irqs,fin){
  const P=irqs.map(()=>0),seg=[],lost=[],stack=[];let cur=null,ph='main',t0=0,end=0,cible=null;
  const better=(a,b)=>{const A=irqs[a],B=irqs[b];return A.pre-B.pre||A.sub-B.sub||a-b};
  const actif=i=>(cur&&cur.i===i)||stack.some(s=>s.i===i);
  const top=()=>{let b=-1;P.forEach((p,i)=>{if(p&&!actif(i)&&(b<0||better(i,b)<0))b=i});return b};
  const passe=(j,i)=>j>=0&&irqs[j].pre<irqs[i].pre;
  const add=(k,a,b,i,cut)=>{if(b>a)seg.push({k,a,b,i,cut})};
  const go=(k,t,n)=>{ph=k;t0=t;end=t+n};
  for(let t=0;t<=fin;t++){
    irqs.forEach((q,i)=>q.ev.forEach(e=>{if(e===t){if(P[i])lost.push([i,t]);else P[i]=1}}));
    for(let again=true;again;){again=false;
      const h=top();
      if(ph==='main'){if(h>=0)go('PUSH',t,12)}
      else if(ph==='isr'){const q=irqs[cur.i];
        if(cur.done>=q.dur){add('ISR',t0,t,cur.i);cur=null;const g=top(),s=stack[stack.length-1];
          if(g>=0&&(!s||passe(g,s.i))){cible=g;go('TC',t,6)}else go('POP',t,12);}
        else if(passe(h,cur.i)){add('ISR',t0,t,cur.i,true);stack.push(cur);cur=null;go('PUSH',t,12)}}
      else if(ph==='PUSH'){if(t>=end){add('PUSH',t0,t);cur={i:top(),done:0};if(irqs[cur.i].clr===0)P[cur.i]=0;ph='isr';t0=t;again=true}}
      else if(ph==='TC'){if(t>=end){add('TC',t0,t);cur={i:top(),done:0};if(irqs[cur.i].clr===0)P[cur.i]=0;ph='isr';t0=t;again=true}
        else if(h!==cible){add('TC',t0,t,null,true);cible=h;go('TC',t,6)}}
      else if(ph==='POP'){const s=stack[stack.length-1];
        if(t>=end){add('POP',t0,t);if(s){cur=stack.pop();ph='isr';t0=t}else ph='main';again=true}
        else if(h>=0&&(!s||passe(h,s.i))){add('POP',t0,t,null,true);cible=h;go('TC',t,6)}}
    }
    if(ph==='isr'&&cur){cur.done++;if(cur.done===irqs[cur.i].clr)P[cur.i]=0}
  }
  if(ph!=='main')add(ph==='isr'?'ISR':ph,t0,fin,cur?cur.i:null);
  return{seg,lost};
}
if(typeof module!=='undefined')module.exports=nvic;
