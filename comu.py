"""Peces comunes de les portes: què val com a prova, com es llegeixen les notes i les respostes del Manel, i quin codi forma part d'un vídeo."""
import re,hashlib,pathlib,difflib,unicodedata
RT=pathlib.Path(__file__).resolve().parent
def es_no(v): return v is False or re.match(r'\s*no\b',str(v or 'no'),re.I) is not None
def prova(v,n=12):
    """Una prova és una frase que diu QUÈ s'ha mirat: ≥ n caràcters, ≥ 2 paraules diferents, i no comença per «no», «pendent» ni «falta»."""
    s=str(v or '').strip(); return isinstance(v,str) and len(s)>=n and len(set(re.findall(r'\w{2,}',s.lower())))>=2 and not re.match(r'(no|pendent|falta|todo|xx)\b',s,re.I)
def manel(v): return isinstance(v,str) and not es_no(v) and re.search(r'\d{1,2}/\d{1,2}',v) and re.search(r'«[^»]{2,}»',v) is not None   # data i les seves paraules: «…»
def notes(t,punts):
    """'ganxo 8 · claredat: 9' → {ganxo:8,…}. Torna (notes, problemes). Només compten les notes amb nom; la primera de cada nom."""
    b={}
    for k,v in re.findall(r'([a-zà-ÿç]+)\s*:?\s*(\d+(?:[.,]\d+)?)',str(t).lower()): b.setdefault(k,float(v.replace(',','.')))
    b={k:v for k,v in b.items() if k in punts}; E=[f'falta la nota de {k}' for k in punts if k not in b]+[f'nota impossible: {k} {v:g}' for k,v in b.items() if not 1<=v<=10]+[f'{k} {v:g}, per sota de 8' for k,v in b.items() if 1<=v<8]; return b,E
def tanca(f,base):
    """Tots els .js que importa un fitxer, de manera recursiva."""
    vist=set(); P=[pathlib.Path(f).resolve()]
    while P:
        x=P.pop()
        if x in vist or not x.exists(): continue
        vist.add(x)
        for m in re.findall(r"""(?:from|import)\s*\(?\s*['"](\.[^'"]+\.js)['"]""",x.read_text()): P.append((x.parent/m).resolve())
        for m in re.findall(r'import\(`(\./[^`]+\.js)`',x.read_text()): P+=sorted(x.parent.glob(re.sub(r'\$\{[^}]*\}','*',m[2:])))
    return sorted(x for x in vist if str(x).startswith(str(pathlib.Path(base).resolve())) and 'three' not in x.parts)
def empremta(F): return hashlib.sha1(b''.join(x.name.encode()+x.read_bytes() for x in F)).hexdigest()[:12]
def paraules(t): return re.findall(r'[a-zñ]+',unicodedata.normalize('NFD',t.lower().replace('ñ','~')).encode('ascii','ignore').decode().replace('~','ñ'))
def iguals(a,b): return difflib.SequenceMatcher(None,paraules(a),paraules(b),autojunk=False).ratio()
