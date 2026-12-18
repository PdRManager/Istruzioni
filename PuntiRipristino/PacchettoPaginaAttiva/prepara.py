from pathlib import Path
import hashlib,json
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'PacchettoPaginaAttiva';changes={}
p=root/'preferenze-uffici.js';s=p.read_text(encoding='utf8')
marker="var sub=/\\/guida-completa\\//.test(location.pathname), home=(sub?'../':'')+'index.html';"
if marker not in s:raise RuntimeError('Punto di inserimento non trovato')
new=marker+'''
// La pagina di dettaglio eredita la sezione corrispondente nella barra.
var pagina=location.pathname.split('/').pop() || 'index.html';
var sezione='index.html';
if (/^schermata-/.test(pagina) || pagina==='schermate.html') sezione='schermate.html';
else if (['stampe.html','ruoli.html','rete.html','domande.html','guida.html'].indexOf(pagina)>=0) sezione=pagina;
document.querySelectorAll('.site-nav a').forEach(function(link){
 var href=link.getAttribute('href')||'';
 var destinazione=href.split('?')[0].split('/').pop();
 if(destinazione===sezione) link.setAttribute('aria-current','page');
});'''
changes['preferenze-uffici.js']=s.replace(marker,new,1)
for rel in ['stile-v2.css','guida-completa/tema-v2.css']:
 changes[rel]=(root/rel).read_text(encoding='utf8')+'\n/* Sezione corrente nella navigazione principale. */\n.site-nav a[aria-current="page"]{background:#fff;color:#123d70!important;font-weight:800}.site-nav a[aria-current="page"]:hover{background:#edf4fb;color:#123d70!important}\n'
for f in list(root.glob('*.html'))+list((root/'guida-completa').glob('*.html')):
 s=f.read_text(encoding='utf8');s=s.replace('preferenze-uffici.js?v=2','preferenze-uffici.js?v=3').replace('href="stile-v2.css"','href="stile-v2.css?v=3"').replace('tema-v2.css?v=1','tema-v2.css?v=2')
 changes[str(f.relative_to(root)).replace('\\','/')]=s
for i in range(0,len(changes),8):
 manifest={'file':{}};group=pkg/('Parte'+str(i//8+1))
 for rel,content in list(changes.items())[i:i+8]:
  p=root/rel;data=content.encode('utf8');dest=group/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);manifest['file'][rel]={'prima':hashlib.sha256(p.read_bytes()).hexdigest(),'dopo':hashlib.sha256(data).hexdigest()}
 (group/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(changes),'file.')
