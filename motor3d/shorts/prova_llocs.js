import { tit } from '../facil.js';
const w = 'abcdefghijklm'.split(''), L = [['bany'], ['cuina'], ['dormitori', { nit: 1 }], ['dormitori'], ['sala'], ['oficina'], ['carrer'], ['ascensor'], ['consulta'], ['piscina'], ['cotxe'], ['bany', { tint: '#ff5a4a' }]];
export const shots = L.map((l, i) => tit(0, i ? w[i] : null, l[0] + i, { o: 0, lloc: l, q: { mood: ['shock', 'ok', 'worried', 'happy'][i % 4] }, gest: ['galtes', '', 'cap', 'polze'][i % 4] || undefined, txt: [[l[0].toUpperCase(), 0, { st: 'b', o: 0 }]] }));
export const sfx = [];
