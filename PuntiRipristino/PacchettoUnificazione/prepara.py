from pathlib import Path
import hashlib,json,re,html
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'PacchettoUnificazione'; files={}
roles={'banca':'Banca','lavoro':'Ufficio del lavoro','buste':'Ufficio buste paga','coordinamento':'Coordinamento'}
def get(r):return (root/r).read_text(encoding='utf8')
links=[('Uffici','index.html'),('Schermate','guida-completa/schermate.html'),('Stampe','guida-completa/stampe.html'),('Ruoli','guida-completa/ruoli.html'),('Rete','guida-completa/rete.html'),('Domande','guida-completa/domande.html'),('Guide PDF','guida-completa/guida.html')]
def nav(prefix=''):
 return '<nav class="site-nav" aria-label="Navigazione principale">'+''.join('<a href="'+prefix+p+'">'+n+'</a>' for n,p in links)+'</nav>'
def header(prefix=''):
 return '<header class="site-header"><div class="site-header-inner"><a class="site-brand" href="'+prefix+'index.html"><span class="site-mark">PdR</span> PdRManager</a>'+nav(prefix)+'</div></header>'
def footer(prefix=''):
 return '<footer class="site-footer"><div class="site-footer-inner"><div><strong>PdRManager</strong><p>Le istruzioni per il Paese dei Ragazzi.</p></div><div><strong>Trova quello che cerchi</strong><a href="'+prefix+'index.html">Scegli il tuo ufficio</a><a href="'+prefix+'guida-completa/schermate.html">Le schermate</a><a href="'+prefix+'guida-completa/stampe.html">Le stampe</a></div><div><strong>Per approfondire</strong><a href="'+prefix+'guida-completa/rete.html">Rete e scambio dati</a><a href="'+prefix+'guida-completa/domande.html">Domande frequenti</a><a href="'+prefix+'guida-completa/guida.html">Guide PDF</a></div><div><strong>Il Paese dei Ragazzi</strong><p>Gruppo ALBORA · Cassa Rurale del Paese dei Ragazzi</p><p>Contenuti basati sulla guida 3.40.00.</p></div></div></footer>'
# Riunisce in ciascuna pagina d'ufficio le operazioni, il primo accesso, le schermate e gli imprevisti.
for key in roles:
 rel=key+'.html'; s=get(rel); src=get('guida-completa/ufficio-'+key+'.html')
 sections=re.findall(r'<section\b[^>]*>.*?</section>',src,re.S)
 selected=[]
 for sec in sections:
  if 'id="operazioni"' in sec or '<h2>Gli altri uffici</h2>' in sec: continue
  sec=sec.replace(' rivela','').replace('href="immagini/','href="guida-completa/immagini/').replace('src="immagini/','src="guida-completa/immagini/')
  sec=sec.replace('href="guide/','href="guida-completa/guide/')
  selected.append(sec)
 if len(selected)<5: raise RuntimeError('Sezioni insufficienti: '+key)
 # I problemi e il primo accesso sono ora sulla stessa pagina, non su un secondo sito.
 before,after=s.split('<div class="links">',1)
 after=after.split('</div><div class="help">',1)[1]
 s=before+'<div class="links"><a class="button primary" href="#imprevisti">Se qualcosa non funziona</a><a class="button" href="#primo-accesso">Primo accesso</a><a class="button" href="#schermate">Schermate dell’ufficio</a></div><div class="help">'+after
 s=s.replace('href="guida-completa/ufficio-'+key+'.html">Consulta la guida dell’ufficio','href="#passaggio-lavoro">Consulta le indicazioni per lo scambio')
 s=s.replace('<p class="note">Le istruzioni sono tratte dalla guida esistente: verifica con il responsabile eventuali differenze nella versione installata.</p>', '<div class="approfondimenti"><h2>Serve qualche dettaglio in più?</h2><p>Qui sotto trovi accesso, schermate e soluzioni ai problemi più comuni.</p></div>'+''.join(selected))
 s=s.replace('<section class="blocco"><h2>Prima di passare il lavoro</h2>', '<section class="blocco" id="passaggio-lavoro"><h2>Prima di passare il lavoro</h2>')
 # Some pages have no handoff heading: use their existing section without creating a dead link.
 if 'id="passaggio-lavoro"' not in s:s=s.replace('href="#passaggio-lavoro"','href="#imprevisti"')
 s=re.sub(r'<header>.*?</header>',lambda _:header(),s,count=1,flags=re.S)
 s=re.sub(r'<footer>.*?</footer>',lambda _:footer(),s,count=1,flags=re.S)
 s=s.replace('Guida rapida per ufficio','Il tuo ufficio')
 files[rel]=s
# Home: one coherent navigation, with direct entries to common reference pages.
s=get('index.html');s=re.sub(r'<header>.*?</header>',lambda _:header(),s,count=1,flags=re.S);s=re.sub(r'<footer>.*?</footer>',lambda _:footer(),s,count=1,flags=re.S)
s=s.replace('Guida rapida','Guida').replace('Istruzioni rapide','Istruzioni')
files['index.html']=s
# Reference pages keep their content and interactions but use the same common header/footer.
for f in (root/'guida-completa').glob('*.html'):
 s=f.read_text(encoding='utf8');s=re.sub(r'<header class="barra">.*?</header>',lambda _:header('../'),s,count=1,flags=re.S);s=re.sub(r'<footer>.*?</footer>',lambda _:footer('../'),s,count=1,flags=re.S)
 # Existing office links now lead to the integrated office pages.
 for key in roles:
  s=s.replace('href="ufficio-'+key+'.html', 'href="../'+key+'.html')
 # Links to the old home and office directory lead to the unified home.
 s=s.replace('href="index.html"','href="../index.html"').replace('href="uffici.html"','href="../index.html"')
 files[str(f.relative_to(root)).replace('\\','/')]=s
common='''
/* Navigazione e piè di pagina condivisi da tutto il sito */
.site-header{position:sticky;top:0;z-index:20;background:#123d70;color:#fff}.site-header-inner{max-width:1080px;margin:auto;padding:12px 18px;display:flex;align-items:center;gap:18px}.site-brand{display:flex;align-items:center;gap:9px;white-space:nowrap;color:#fff!important;text-decoration:none;font-size:18px;font-weight:800}.site-mark{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#fff;color:#123d70;font-size:13px;font-weight:800}.site-nav{display:flex;gap:2px;overflow-x:auto;margin-left:auto;scrollbar-width:thin}.site-nav a{color:#fff!important;text-decoration:none;white-space:nowrap;padding:8px 10px;border-radius:9px;font-size:14px;font-weight:650}.site-nav a:hover,.site-nav a:focus-visible{background:#e8f1fb;color:#123d70!important}.site-footer{background:#123d70!important;color:#fff!important;border:0;margin-top:24px;padding:38px 0!important}.site-footer-inner{max-width:1080px;margin:auto;padding:0 18px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px}.site-footer strong{display:block;color:#fff;font-size:15px;margin-bottom:8px}.site-footer p,.site-footer a,.site-footer small{display:block;color:#edf5ff!important;opacity:1;font-size:14px;line-height:1.55;margin:5px 0;text-decoration:none}.site-footer a:hover{text-decoration:underline;color:#fff!important}.site-footer-inner p{max-width:25ch}
@media(max-width:760px){.site-header-inner{flex-wrap:wrap;gap:5px}.site-nav{width:100%;margin:0}.site-footer-inner{grid-template-columns:repeat(2,1fr)}}@media(max-width:440px){.site-footer-inner{grid-template-columns:1fr 1fr;gap:18px}}
'''
extra='''
.approfondimenti{margin:42px 0 0;padding-top:24px;border-top:1px solid var(--border)}.blocco{margin:32px 0}.blocco h2{margin-bottom:14px}.blocco h3{margin:0 0 4px;font-size:1.05rem}.blocco p{max-width:74ch}.ufficio-accesso{display:grid;grid-template-columns:1fr 1fr;gap:20px}.uffici-passi{padding-left:24px}.uffici-passi li{padding:5px 0}.uffici-passi p{margin:5px 0 14px}.finestra{overflow:hidden;border:1px solid var(--border);border-radius:14px;background:#fff;margin:16px 0}.cornice{padding:8px 14px;background:#e8f1fb;color:#315d8c;font-size:.85rem}.finestra img{display:block;width:100%;height:auto}.uffici-nota{color:#536b81;font-size:.9rem}.richiamo{background:#e8f1fb;border-radius:12px;padding:15px 18px;margin:16px 0}.richiamo.avviso{background:#fff7e5;color:#654900}.scorre{overflow-x:auto}.comandi{border-collapse:collapse;width:100%;background:#fff}.comandi th,.comandi td{padding:12px;text-align:left;border-bottom:1px solid var(--border);vertical-align:top}.comandi th{background:#e8f1fb}.ufficio-schermata{padding:16px;background:#fff;border:1px solid var(--border);border-radius:14px;margin:15px 0}@media(max-width:760px){.ufficio-accesso{grid-template-columns:1fr}.comandi{min-width:450px}}
'''
files['stile-v2.css']=get('stile-v2.css')+common+extra
files['guida-completa/tema-v2.css']=get('guida-completa/tema-v2.css')+common
manifest={'file':{}}
for rel,content in files.items():
 old=(root/rel).read_bytes(); data=content.encode('utf8'); out=pkg/'File'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data)
 manifest['file'][rel]={'prima':hashlib.sha256(old).hexdigest(),'dopo':hashlib.sha256(data).hexdigest()}
(pkg/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(files),'file; guida integrata per',len(roles),'uffici.')
