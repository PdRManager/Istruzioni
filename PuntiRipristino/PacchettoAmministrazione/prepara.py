from pathlib import Path
import hashlib,json
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'PacchettoAmministrazione'
h=(root/'index.html').read_text(encoding='utf8'); js=(root/'preferenze-uffici.js').read_text(encoding='utf8')
marker='</div></fieldset><p id="errore-uffici"'
assert marker in h
h=h.replace(marker,'<label class="scelta-ufficio"><input type="checkbox" name="uffici" value="admin"><span><strong>Amministrazione</strong><small>Ruoli, accessi e configurazione della rete</small></span></label>'+marker,1)
marker='<div class="help"><h2>Hai un problema?'
assert marker in h
h=h.replace(marker,'<section class="area-amministrazione" data-ufficio="admin" hidden><h2>Amministrazione</h2><p>Consulta le informazioni di configurazione e gestione.</p><div class="grid"><a class="card" href="guida-completa/ruoli.html"><span class="icon" aria-hidden="true">A</span><span><strong>Ruoli e accessi</strong><small>Chi entra e cosa può vedere</small></span><span class="arrow" aria-hidden="true">→</span></a><a class="card" href="guida-completa/rete.html"><span class="icon" aria-hidden="true">R</span><span><strong>Rete e computer</strong><small>Collegamenti e scambio dati</small></span><span class="arrow" aria-hidden="true">→</span></a></div></section>'+marker,1)
assert "var valid=['banca','lavoro','buste','coordinamento'];" in js
js=js.replace("var valid=['banca','lavoro','buste','coordinamento'];", "var valid=['banca','lavoro','buste','coordinamento','admin'];")
old="document.querySelectorAll('[data-ufficio]').forEach(function(el){el.hidden=!!selection && selection.indexOf(el.dataset.ufficio)<0;});"
assert old in js
new=old+"\n var admin=!!selection && selection.indexOf('admin')>=0;\n document.querySelectorAll('a[href]').forEach(function(a){var href=a.getAttribute('href')||''; if(/(?:^|\\/)(?:ruoli|rete)\\.html(?:[?#]|$)/.test(href))a.hidden=!admin;});\n if(!admin && /\\/(?:ruoli|rete)\\.html$/.test(location.pathname)){var main=document.querySelector('main'),cappello=document.querySelector('.cappello');if(main){main.hidden=true;var note=document.createElement('section');note.className='blocco';var message=document.createElement('p');message.textContent='Questa sezione è disponibile nella vista Amministrazione.';var link=document.createElement('a');link.href=home+'?uffici=1';link.textContent='Cambia uffici selezionati';note.appendChild(message);note.appendChild(link);main.parentNode.insertBefore(note,main);}if(cappello)cappello.hidden=true;}"
js=js.replace(old,new)
# Select administrator as an additional checkbox; prevent hidden cards disappearing for administrator alone.
changes={'index.html':h,'preferenze-uffici.js':js}
css=(root/'stile-v2.css').read_text(encoding='utf8')+'\n.area-amministrazione{margin-top:32px}.area-amministrazione>p{color:#536b81}\n'
changes['stile-v2.css']=css
manifest={'file':{}}
for rel,content in changes.items():
 p=root/rel;data=content.encode('utf8');dest=pkg/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 manifest['file'][rel]={'prima':hashlib.sha256(p.read_bytes()).hexdigest(),'dopo':hashlib.sha256(data).hexdigest()}
(pkg/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(changes),'file.')
