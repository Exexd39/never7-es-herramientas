#!/usr/bin/env python3
"""Revision final: aplica arreglos_*.txt, unifica terminos y normaliza signos.
Uso (desde la raiz del repo):  python3 herramientas/revisar/revisar.py [--escribir]
Los .txt de text/chapters-psp-n7 son la fuente del build; los es_<CAP>.py se sincronizan."""
import sys,re,glob,os,ast
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0,RAIZ+'/py-src')
import r11, r11.names as nombres
nombres.init('n7')
sys.path.insert(0,AQUI)
from signos import norm,CODE
def terminos(es,en):
    s=es
    s=re.sub(r'\bdistrito comercial\b','barrio comercial',s)
    s=re.sub(r'\baguas termales\b','termas',s)
    s=re.sub(r'\bparrillada\b','barbacoa',s)
    s=s.replace('Tsukiya Hotel','Hotel Tsukiya')
    s=re.sub(r'\b[Pp]rueba de [Vv]alor\b','Prueba de Valor',s)
    if 'asket' in en: s=s.replace('canasta','cesta')
    if re.search(r'\bbell|ring',en) and 'chime' not in en and 'Glory' not in en: s=re.sub(r'\bcampanilla','campana',s)
    if 'odge' in en: s=re.sub(r'\brefugio\b','albergue',s)
    s=re.sub(r'\ba Viewpoint Park','al Parque Mirador',s)
    s=re.sub(r'\bde Viewpoint Park','del Parque Mirador',s)
    s=re.sub(r'\b(en|desde|hacia) Viewpoint Park',r'\1 el Parque Mirador',s)
    s=re.sub(r', Viewpoint Park',', el Parque Mirador',s)
    s=re.sub(r'\bclone\b','clon',s)
    for a,b in NOMBRES: s=re.sub(a,b,s)
    if re.search(r'(?<![A-Za-z])(MON|TUE|WED|THU|FRI|SAT|SUN)(?![A-Za-z])',en):
        s=re.sub(r'(?<!\w)(MON|TUE|WED|THU|FRI|SAT|SUN|MIE|SAB)(?!\w)',lambda m:DIAS[m[1]],s).replace('1st LUN','1 LUN')
    return s
DIAS=dict(MON='LUN',TUE='MAR',WED='MIÉ',THU='JUE',FRI='VIE',SAT='SÁB',SUN='DOM',MIE='MIÉ',SAB='SÁB')
# nombres y mayúsculas con tilde (la fuente ES ya trae Á É Í Ó Ú Ü bien dibujadas)
NOMBRES=[(r'\barena estrella\b','arena de estrellas'),(r'Vain Island','Isla Vana'),(r'\bRegulus\b','Régulo'),
 (r'\bCastor\b','Cástor'),(r'\bPollux\b','Pólux'),(r'reloj (cuco|cucú)\b','reloj de cuco'),
 (r'de ‘Shared Psychotic Disorder’','del ‘Trastorno Psicótico Compartido’'),(r'Briar Rose','Rosa de Espino'),
 (r'(?<=[‘“])Sleeping Beauty','La Bella Durmiente'),(r'(?<![‘“])Sleeping Beauty','la Bella Durmiente'),
 (r'la misma la Bella','la mismísima Bella'),(r'^la Bella','La Bella'),(r'Club de Conciencia del Valor','Club de Promoción de la Prueba de Valor'),
 (r'\bUltimamente\b','Últimamente'),(r'\bUnic(a|o|amente)\b',r'Únic\1'),(r'\bENCONTRE\b','ENCONTRÉ'),(r'\bAQUI\b','AQUÍ'),
 (r'\bSONROJANDOSE\b','SONROJÁNDOSE'),(r'\bDECIRTELO\b','DECÍRTELO'),(r'RESPONDEMEEEE','RESPÓNDEMEEEE'),
 (r'\bMAMAA+\b',lambda m:'MAM'+'Á'*(len(m[0])-3)),(r'\bPAPAA+\b',lambda m:'PAP'+'Á'*(len(m[0])-3)),(r'\bSII+\b',lambda m:'S'+'Í'*(len(m[0])-1)),
 (r'(?<=¿)QUE\b(?=[―?])','QUÉ'),(r'\bQUE(E+)(A*)(N|T)?\b',lambda m:'QU'+'É'*(1+len(m[1])+len(m[2])))]
def leer(p):
    raw=open(p,'rb').read(); t=raw.decode('utf-8-sig').replace('\r\n','\n').split('\n')
    bl=[];cur=[]
    for i,l in enumerate(t):
        if not l.strip():
            if cur: bl.append(cur);cur=[]
        elif not l.startswith('//'): cur.append(i)
    if cur: bl.append(cur)
    return raw.startswith(b'\xef\xbb\xbf'),b'\r\n' in raw,t,bl
def comillas(es,jp):
    """“ ” por fuera y ‘ ’ por dentro. En los dialogos el juego ya pone las “ ” de fuera."""
    j=r11.rm_leading_control_sequence(r11.rm_trailing_control_sequence(jp)[0])[0]
    n=base=1 if nombres.detectJpSpeakerAndBrackets(j,'en')[1] in ('「','『') else 0
    out=''
    for k,c in enumerate(es):
        if c in '“‘': n+=1; c='“' if n%2 else '‘'
        elif c in '”’' and not (c=='’' and es[k-1:k].isalpha() and es[k+1:k+2].isalpha()):
            m=max(n,base+1); c='”' if m%2 else '’'; n=max(m-1,base)
        out+=c
    return out
def main(escribir):
    fix={}
    for f in sorted(glob.glob(AQUI+'/arreglos_*.txt')):
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if not l or l.startswith('#'): continue
            m=re.match(r'([A-Z0-9_a-z]+):(\d+)\|(.*)$',l); fix[(m[1],int(m[2]))]=m[3]
    caps={}
    for p in sorted(glob.glob(RAIZ+'/text/chapters-psp-n7/*.txt')): caps[os.path.basename(p)[:-4]]=(p,)+leer(p)
    dup={}
    for (c,b),v in fix.items():
        t,bl=caps[c][3],caps[c][4]; i=bl[b]
        if len(i)<5: print('SIN BLOQUE',c,b); continue
        dup[(t[i[1]],t[i[4]])]=v
    err=0;tot=0
    for c,(p,bom,crlf,t,bl) in caps.items():
        ch={}
        for b,i in enumerate(bl):
            if len(i)<5: continue
            en,es=t[i[1]],t[i[4]]
            n=fix.get((c,b)) or dup.get((en,es)) or es
            n=comillas(norm(terminos(n,en),en),t[i[0]])
            if CODE.findall(n)!=CODE.findall(en) and CODE.findall(n)!=CODE.findall(es):
                print('CODIGOS',c,b,CODE.findall(en),CODE.findall(n)); err+=1; continue
            if re.search(r'[«»—º°"]',n): print('GLIFO',c,b,n); err+=1; continue
            if n!=es: ch[b]=n; t[i[4]]=n
        tot+=len(ch)
        if ch and escribir:
            out=('\r\n' if crlf else '\n').join(t)
            open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+out.encode('utf-8'))
            q=f'{RAIZ}/es-work/applied/es_{c}.py'
            if os.path.exists(q): sincroniza(q,ch)
    print('lineas cambiadas',tot,'errores',err)
def sincroniza(q,ch):
    src=open(q,encoding='utf-8').read(); L=src.split('\n')
    try: tree=ast.parse(src)
    except SyntaxError: print('no se pudo leer',q); return
    ed=[]
    for nd in ast.walk(tree):
        if isinstance(nd,ast.Dict):
            for k,v in zip(nd.keys,nd.values):
                if isinstance(k,ast.Constant) and k.value in ch and isinstance(v,ast.Constant) and isinstance(v.value,str) and v.lineno==v.end_lineno:
                    ed.append((v.lineno-1,v.col_offset,v.end_col_offset,ch[k.value]))
    for ln,a,b,n in sorted(ed,reverse=True):
        x=L[ln].encode(); L[ln]=(x[:a]+('"'+n.replace('\\','\\\\').replace('"','\\"')+'"').encode()+x[b:]).decode()
    out='\n'.join(L); ast.parse(out); open(q,'w',encoding='utf-8').write(out)
if __name__=='__main__': main('--escribir' in sys.argv)
