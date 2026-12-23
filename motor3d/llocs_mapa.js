// Decorat de cada pla del Tito (tit) per Short. _ = per defecte · 0 = deixa els raigs (cops i ensurts) · ['lloc', opcions]
const nit = ['dormitori', { nit: 1 }], salaN = ['sala', { tint: '#6a6ad8', op: .7 }], vm = { tint: '#ff6a5a', op: .5 };
export const MAPA = {
  resaca: { _: 'dormitori', desert: 0, festa: salaN, sec: 'bany', 'vuit hores': nit, apaga: nit, cap: ['dormitori', vm], final: 'cuina' },
  gases: { _: 'oficina', ascensor: 'ascensor', gas: 'ascensor', aguanta: 'ascensor', globus: 'sala', 'alè': 'ascensor', puf: 'ascensor', astronauta: 0, 'no guardis': 'bany', final: 'ascensor' },
  hipo: { _: 'cuina', 'deu minuts': 'oficina', 'al·lucina': 'consulta', ensurt: 0, 'agafa aire': 'carrer', final: 'carrer' },
  congelado: { _: 'piscina', llamp: 0, 'mateix cable': 'consulta', 'dolor front': ['piscina', vm] },
  pierna: { _: 'sala', adormit: nit, metge: 'consulta' },
  crujir: { _: 'oficina', esbronca: 'sala', 'aixo es': 'consulta', artritis: 'cuina', para: 'consulta', final: 'sala' },
  unas: { _: 'oficina', anada: 'bany', factura: 'consulta', sorpresa: 0, mossegaven: 'sala', 'no recomanen': 'consulta', ocupades: 'carrer' },
  codo: { _: 'sala', 'no es os': 'consulta', dorm: 'oficina', metge: 'consulta', mal: ['sala', vm] },
  mosquito: { _: nit, 'poca cosa': 'consulta', podi: 'consulta', 'no rasquis': 'dormitori', consells: 'dormitori' },
  hisopo: { _: 'bany', dolor: ['bany', vm], metge: 'consulta', urgencies: 'consulta' },
  respirar: { _: 'sala', trampa: 0, desmai: 0, hiper: 'piscina' },   // el repte, mai a l'aigua: la piscina només surt a l'avís
  bostezo: { _: 'oficina', esgotat: nit, final: 'sala' },
  cebolla: { _: 'cuina', atac: 0 },
  dedos: { _: 'bany', final: 'piscina', vell: 'consulta' },
  mareo: { _: 'cotxe', veri: 0, astronauta: 0 },
  gallina: { _: 'sala', fred: 'carrer', final: 'carrer' },
  cafe: { _: 'oficina', pren: 'cuina', son: ['oficina', { tint: '#5a62c8', op: .8 }], cau: ['oficina', { tint: '#5a62c8', op: .8 }], onze: nit, final: ['cuina', vm] },
  mocos: { _: 'bany', fastic: 'cuina', refredat: 'dormitori', suenate: 'dormitori', final: 'cuina' },
  sol: { _: 'carrer', que: 0, 'es tanca': 'consulta', final: 0 },
  flato: { _: 'carrer', ningu: 'consulta', avis: 0, final: 'carrer' },
  cosquillas: { _: 'sala', res: 'consulta', 'no felicitat': salaN, 'que pari': 0, final: 'carrer' },
};
