from pathlib import Path
import hashlib,json,re
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'PacchettoSceltaUffici'; changes={}
roles=[('banca','Banca','Conti, libretti e movimenti'),('lavoro','Ufficio del lavoro','Presenze, aziende e conferma lavori'),('buste','Ufficio buste paga','Buste, stampa e accrediti'),('coordinamento','Coordinamento','Contatti, iscrizioni e mensa')]
s=(root/'index.html').read_text(encoding='utf8')
choices=''.join(f'<label class="scelta-ufficio"><input type="checkbox" name="uffici" value="{key}"><span><strong>{name}</strong><small>{desc}</small></span></label>' for key,name,desc in roles)
selector='<section id="selezione-uffici" class="selezione-uffici" hidden><p class="eyebrow">Personalizza la guida</p><h1>In quali uffici lavori?</h1><p class="lead">Scegli uno o più uffici. Vedrai subito ciò che ti serve e potrai cambiare la scelta quando vuoi.</p><form id="modulo-uffici"><fieldset><legend>Seleziona i tuoi uffici</legend><div class="scelta-griglia">'+choices+'</div></fieldset><p id="errore-uffici" class="errore-uffici" role="alert" hidden>Seleziona almeno un ufficio per continuare.</p><div class="links"><button class="button primary" type="submit">Continua alla guida</button><button class="button" type="button" id="annulla-scelta" hidden>Annulla</button></div><p class="note">La scelta è salvata solo su questo browser. Se il computer è condiviso, cambiala quando cambia l’operatore.</p></form></section>'
if '<main class="wrap">' not in s:raise RuntimeError('Home inattesa')
s=s.replace('<main class="wrap">','<main class="wrap">'+selector+'<div id="contenuto-uffici">',1).replace('</main>','</div></main>',1)
s=s.replace('Scegli il tuo ufficio e apri l’operazione che ti serve. Trovi subito i passaggi essenziali.','Apri il tuo ufficio e scegli l’operazione che ti serve.')
for key,_,_ in roles:s=s.replace(f'<a class="card" href="{key}.html">',f'<a class="card" data-ufficio="{key}" href="{key}.html">')
changes['index.html']=s
js=r'''(function(){
'use strict';
var KEY='pdr_istruzioni_uffici_v1';
var valid=['banca','lavoro','buste','coordinamento'];
var map={conti:['banca'],lavori:['lavoro','buste'],buste:['buste'],ragazzi:['lavoro'],aziende:['lavoro'],animatori:['lavoro'],happycard:['lavoro'],contatti:['coordinamento'],sincronia:valid,utenti:valid};
var selection=null, memory=false;
try { var raw=localStorage.getItem(KEY); if(raw){var parsed=JSON.parse(raw);if(Array.isArray(parsed)){selection=parsed.filter(function(v,i){return valid.indexOf(v)>=0 && parsed.indexOf(v)===i;});if(!selection.length)selection=null;}} }catch(e){}
var sub=/\/guida-completa\//.test(location.pathname), home=(sub?'../':'')+'index.html';
var nav=document.querySelector('.site-nav');
if(nav){var change=document.createElement('a');change.href=home+'?uffici=1';change.textContent='Cambia uffici';change.className='cambia-uffici';nav.appendChild(change);}
function showSelected(){
 document.querySelectorAll('[data-ufficio]').forEach(function(el){el.hidden=!!selection && selection.indexOf(el.dataset.ufficio)<0;});
 if(selection && /\/schermate\.html$/.test(location.pathname)){
  document.querySelectorAll('a.tessera[href^="schermata-"]').forEach(function(el){var m=el.getAttribute('href').match(/^schermata-([a-z]+)\.html/);if(m && map[m[1]])el.hidden=!map[m[1]].some(function(x){return selection.indexOf(x)>=0;});});
  var lead=document.querySelector('.cappello .guida');if(lead)lead.textContent='Vedi le schermate legate agli uffici selezionati e quelle comuni. La disponibilità effettiva dipende anche dal ruolo nel programma.';
 }
}
var chooser=document.getElementById('selezione-uffici'), content=document.getElementById('contenuto-uffici'),form=document.getElementById('modulo-uffici');
if(chooser && content && form){
 var edit=new URLSearchParams(location.search).get('uffici')==='1';
 function openChooser(){chooser.hidden=false;content.hidden=true;form.querySelectorAll('input[name="uffici"]').forEach(function(c){c.checked=!!selection&&selection.indexOf(c.value)>=0;});document.getElementById('annulla-scelta').hidden=!selection;}
 function openContent(){chooser.hidden=true;content.hidden=false;showSelected();}
 if(!selection || edit)openChooser();else openContent();
 form.addEventListener('submit',function(e){e.preventDefault();var values=Array.from(form.querySelectorAll('input[name="uffici"]:checked')).map(function(x){return x.value;});var error=document.getElementById('errore-uffici');if(!values.length){error.hidden=false;return;}error.hidden=true;selection=values;try{localStorage.setItem(KEY,JSON.stringify(values));}catch(e){memory=true;}if(memory){var msg=document.createElement('p');msg.className='note';msg.textContent='Il browser non consente di salvare la scelta: potresti doverla ripetere alla prossima visita.';content.prepend(msg);}try{history.replaceState(null,'',location.pathname);}catch(e){}openContent();content.querySelector('h1').focus({preventScroll:true});});
 document.getElementById('annulla-scelta').addEventListener('click',function(){try{history.replaceState(null,'',location.pathname);}catch(e){}openContent();});
 var heading=content.querySelector('h1');if(heading)heading.setAttribute('tabindex','-1');
}else showSelected();
})();'''
changes['preferenze-uffici.js']=js
css='''
/* Scelta degli uffici e preferenze di consultazione */
[hidden]{display:none!important}.scelta-griglia{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.selezione-uffici fieldset{border:0;padding:0;margin:0}.selezione-uffici legend{font-weight:750;margin:0 0 12px}.scelta-ufficio{display:flex;align-items:center;gap:14px;padding:20px;background:#fff;border:1px solid #d9e3ed;border-radius:14px;cursor:pointer;box-shadow:0 4px 18px #204a7410}.scelta-ufficio:has(input:checked){border-color:#195ca5;background:#e8f1fb}.scelta-ufficio input{width:21px;height:21px;accent-color:#195ca5;flex:none}.scelta-ufficio strong,.scelta-ufficio small{display:block}.scelta-ufficio small{color:#536b81;font-size:.9rem}.errore-uffici{color:#a12727;font-weight:700}.site-nav a.cambia-uffici{border:1px solid #a8c8e8;margin-left:5px}.selezione-uffici button{cursor:pointer;font:inherit}.selezione-uffici button:focus-visible,.scelta-ufficio input:focus-visible{outline:3px solid #f5a623;outline-offset:3px}@media(max-width:650px){.scelta-griglia{grid-template-columns:1fr}.scelta-ufficio{padding:16px}}
'''
changes['stile-v2.css']=(root/'stile-v2.css').read_text(encoding='utf8')+css
changes['guida-completa/tema-v2.css']=(root/'guida-completa/tema-v2.css').read_text(encoding='utf8')+css
# Every page provides an entry point to change preferences. The script runs after markup.
for f in list(root.glob('*.html'))+list((root/'guida-completa').glob('*.html')):
 rel=str(f.relative_to(root)).replace('\\','/'); text=changes.get(rel,f.read_text(encoding='utf8'))
 script='preferenze-uffici.js' if f.parent==root else '../preferenze-uffici.js'
 if '</body>' not in text:raise RuntimeError('Body mancante: '+rel)
 changes[rel]=text.replace('</body>',f'<script src="{script}"></script></body>',1)
manifest={'file':{}}
for rel,content in changes.items():
 p=root/rel;data=content.encode('utf8');dest=pkg/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 manifest['file'][rel]={'prima':hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None,'dopo':hashlib.sha256(data).hexdigest()}
(pkg/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(changes),'file.')
