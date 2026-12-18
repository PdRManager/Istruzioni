from pathlib import Path
import hashlib,json
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'PacchettoPieDiPagina';changes={}
for f in list(root.glob('*.html'))+list((root/'guida-completa').glob('*.html')):
 s=f.read_text(encoding='utf8'); old='<p>Gruppo ALBORA · Cassa Rurale del Paese dei Ragazzi</p><p>Contenuti basati sulla guida 3.40.00.</p>'
 if old not in s:raise RuntimeError('Piè di pagina inatteso: '+str(f))
 s=s.replace(old,'<p>Gruppo ALBORA</p>',1).replace('preferenze-uffici.js"','preferenze-uffici.js?v=2"')
 changes[str(f.relative_to(root)).replace('\\','/')]=s
for rel in ['stile-v2.css','guida-completa/tema-v2.css']:
 s=(root/rel).read_text(encoding='utf8')
 s+='\n/* Il piè di pagina resta in fondo anche quando il contenuto è breve. */\nbody{min-height:100vh;min-height:100dvh;display:flex;flex-direction:column}.site-footer{margin-top:auto!important;flex-shrink:0}\n'
 changes[rel]=s
for batch in range(0,len(changes),8):
 manifest={'file':{}}; group=pkg/('Parte'+str(batch//8+1))
 for rel,content in list(changes.items())[batch:batch+8]:
  p=root/rel;data=content.encode('utf8');dest=group/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);manifest['file'][rel]={'prima':hashlib.sha256(p.read_bytes()).hexdigest(),'dopo':hashlib.sha256(data).hexdigest()}
 (group/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(changes),'file in',len(list(pkg.glob('Parte*'))),'pacchetti.')
