// S08 · peces comunes dels Shorts en l'estil de l'estornut. Cada vídeo és v_<clau>.js: window.WL_ (paraules), EXTRA() (plans 2D) i EXTRA3D(H) (plans 3D). ?prova=v_unas
window.flaix=lt=>lt<.05?`<rect width="1080" height="1920" fill="#fff" opacity="${.75*(1-lt/.05)}"/>`:'';
// paraules → subtítols: agafa el tl.json del vídeo
window.posaWL=k=>{const x=new XMLHttpRequest();x.open('GET',`/videos/S08-estil/${k}/tl.json`,false);x.send();const d=JSON.parse(x.responseText);window.WL=d.lines.map(l=>l.words.map(w=>[w.w,w.t,w.t1]))};
window.neteja=()=>{SH.length=0;LLOCS.length=0};
// text d'un pla: etiqueta neta a dalt
window.et=(s,t,a,o={})=>{if(t<a||(o.fins&&t>o.fins))return'';const m=o.sz||Math.min(150,1750/(s.length+1)+18);TOP+=pill(s,o.x||540,o.y||315,o.r??-2.5,m,o.c||'#FFD60A',rg(t,a,a+.16),t,o.tx||INK);return''};
