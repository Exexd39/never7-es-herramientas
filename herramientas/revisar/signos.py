"""Normaliza signos de apertura/cierre de una linea ES (¿? ¡! ― “”) segun docs/GUIA_ESTILO.md."""
import re
CODE=re.compile(r'%(?:TS\d{3}|T\d{3}|C[0-9A-Fa-f]{4}|[A-Z])')
def norm(es,en=''):
    if not re.search(r'\w',CODE.sub('',es)):
        return _mezcla(re.sub(r'[¿¡]','',es)).replace('--','―')
    es=re.sub(r'(\(\?\)|“\?”|‘\?’|\*[^*]*\*)',lambda m:''.join(chr(0xF0000+ord(c)) for c in m.group(0)),es)
    for _ in range(6):
        n=_norm(es,en)
        if n==es: break
        es=n
    return re.sub('[\U000F0000-\U000FFFFF]',lambda m:chr(ord(m.group(0))-0xF0000),es)
def _mezcla(s):
    return re.sub(r'[?!]{2,}',lambda m:'?'*m.group(0).count('?')+'!'*m.group(0).count('!') if '?' in m.group(0) and '!' in m.group(0) else m.group(0),s)
def _norm(es,en):
    s=es
    s=s.replace('--','―').replace('\\"','"')
    s=re.sub(r'"([^"]*)"',r'“\1”',s)
    s=re.sub(r'(?<=[A-Za-záéíóúñü,])-(?=$|[”’)?!]|\s|%)','―',s)
    s=re.sub(r'¿+(¡+)¿*',r'\1¿',s)
    s=re.sub(r'¿(verdad|no|sabes|eh)!(?!\?)',r'¿\1?!',s)
    s=re.sub(r'¿([^¿?]*), ¿(verdad|no|eh)\b',r'\1, ¿\2',s)
    s=re.sub(r'¡([^¡!?¿.…]*), ¡',r'¡\1, ',s)
    def mix(m):
        t=m.group(0); q=t.count('?'); e=t.count('!')
        return '?'*q+'!'*e if q and e else t
    s=re.sub(r'[?!]{2,}',mix,s)
    out=''; pos=0
    for m in re.finditer(r'[?!]+',s):
        seg=s[pos:m.start()]; t=m.group(0); pos=m.end()
        q='?' in t; e='!' in t
        if out[-1:] in ('?','!') and re.fullmatch(r'[”’)]+',seg): out+=seg+t; continue  # ¿... “¿...?”? ya esta abierto
        k=re.search(r'[¡¿]+(?=[^¡¿]*$)',seg)
        if k and ('¿' in k.group(0))==q and ('¡' in k.group(0))==e: seg=seg[:k.start()]+'¡'*t.count('!')+'¿'*t.count('?')+seg[k.end():]
        body=re.sub(r'[¿¡]','',CODE.sub('',seg))
        hasq='¿' in seg; hase='¡' in seg
        if q and hasq and (not e or hase): out+=seg+t; continue
        if e and not q and (hase or hasq): out+=seg+t; continue
        ne=t.count('!') if e else 0; nq=t.count('?') if q else 0
        opener='¡'*ne+'¿'*nq
        if hasq and e and q: i=re.search(r'¿+[^¿]*$',seg).start(); out+=seg[:i]+('¡'*max(1,ne))+seg[i:]+t; continue
        if hase and q:
            i=seg.rfind('¡'); out+=seg[:i+1]+'¿'+seg[i+1:]+t; continue
        i=0
        for b in re.finditer(r'(?:[.…♪〜:]+[”’)]*\s+|%[KNP](?:%[KNP])*\s*|[“‘(]\s*|(?:^|(?<=[\s‘“]))―|(?<=[?!])\s+|^[.…]+\s*|^\s+)',seg):
            rest=seg[b.end():]
            if not CODE.sub('',rest).strip(' .'): continue
            g=b.group(0).strip()
            if g=='‘' and '’' in rest: continue
            if g=='“' and '”' in rest: continue
            if '..' in g and re.fullmatch(r'\s*[a-záéíóúñ]\w*[.…]*',rest): continue
            i=b.end()
        if not body.strip(' .…“”‘’()'):
            i=re.match(r'[\s“‘(―]*',seg).end()
        v=re.match(r'(?:(?:Oye|Oigan|Ah|Eh|Oh|Vaya|Bueno|Mmm|Emm|Espera un momento|Espera|En fin|Haruka|Yuka|Saki|Kurumi|Izumi-san|Okuhiko|Makoto),\s+)+',seg[i:],re.I)
        if v and len(seg)-i-v.end()>4: i+=v.end()
        out+=seg[:i]+opener+seg[i:]+t
    s=out+s[pos:]
    # ¡...♪ sin cierre
    s=re.sub(r'¡([^¡!?♪“‘]*)♪(?=[”’)]*(?:\s|$|%))(?![^¡]*!)',lambda m:'¡'+m.group(1)+'!♪',s)
    # apertura sin cierre al final de la linea: ¿Por que... -> ¿Por que...?
    k=max(s.rfind('¿'),s.rfind('¡'))
    if k>=0 and not re.search(r'[?!]',s[k:]):
        j=k
        while j>0 and s[j-1] in '¿¡': j-=1
        op=s[j:k+1]; tail=s[k+1:]
        plain=CODE.sub('',tail).strip('”’) ')
        inner=re.search(r'[.…]+\s+\S|[♪]',plain.rstrip('.…'))
        if plain and not re.search(r'[^.]\.\s',plain) and re.search(r'(\.\.\.|―|〜|…)$',plain):
            m=re.search(r'((?:%(?:TS\d{3}|T\d{3}|[A-Z])|[”’)\s])*)$',tail)
            s=s[:k+1]+tail[:m.start()]+'?'*op.count('¿')+'!'*op.count('¡')+m.group(1)
    return s
