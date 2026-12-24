import * as K from '../kit.js';
import { graf, tf } from '../facil.js';
import { GENT, mouGent } from '../peces21.js';
export const estil = 2; const S=Math.sin;
const g=(l,n,L,ms)=>graf(l,null,n,{bg:['#2B9BFF','#2280e0'],svg:L.map(o=>GENT(o)).join(''),up:v=>lt=>{mouGent(v,lt,i=>({mood:ms[i]}));v.qa('.gent').forEach((e,i)=>tf(e,190+i*350,1280,.95))}});
export const shots=[g(0,'a',[{pell:'mitja',bata:1,cabell:'curt'},{pell:'clara',bata:1,cabell:'llarg',color:'#6a3a1a'},{pell:'fosca',bata:1,cabell:'calb',color:'#2a1a14',ulleres:1}],['worried','worried','worried']),
g(1,'b',[{pell:'clara',roba:'#ffffff',barret:'xef',bigoti:1,color:'#2a1410'},{pell:'clara',cabell:'monyo',color:'#dfe4f0',roba:'#8a5bff',ulleres:1},{pell:'bruna',cabell:'rinxols',color:'#1a1010',roba:'#19c37d'}],['ok','happy','shock']),
g(2,'c',[{pell:'clara',cabell:'perruca',color:'#2a1a14',barret:'corona',bigoti:1,roba:'#8a1a3a'},{pell:'mitja',barba:1,color:'#3a2418',roba:'#ff8b2b'},{pell:'fosca',cabell:'llarg',color:'#1a1010',roba:'#FFD60A'}],['ok','happy','worried'])];
