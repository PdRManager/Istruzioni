(function(){
'use strict';
var KEY='pdr_istruzioni_uffici_v1';
var valid=['banca','lavoro','buste','coordinamento','admin'];
var map={conti:['banca'],lavori:['lavoro','buste'],buste:['buste'],ragazzi:['lavoro'],aziende:['lavoro'],animatori:['lavoro'],happycard:['lavoro'],contatti:['coordinamento'],sincronia:valid,utenti:valid};
var selection=null, memory=false;
try { var raw=localStorage.getItem(KEY); if(raw){var parsed=JSON.parse(raw);if(Array.isArray(parsed)){selection=parsed.filter(function(v,i){return valid.indexOf(v)>=0 && parsed.indexOf(v)===i;});if(!selection.length)selection=null;}} }catch(e){}
var sub=/\/guida-completa\//.test(location.pathname), home=(sub?'../':'')+'index.html';
// La pagina di dettaglio eredita la sezione corrispondente nella barra.
var pagina=location.pathname.split('/').pop() || 'index.html';
var sezione='index.html';
if (/^schermata-/.test(pagina) || pagina==='schermate.html') sezione='schermate.html';
else if (['stampe.html','ruoli.html','rete.html','domande.html','guida.html'].indexOf(pagina)>=0) sezione=pagina;
document.querySelectorAll('.site-nav a').forEach(function(link){
 var href=link.getAttribute('href')||'';
 var destinazione=href.split('?')[0].split('/').pop();
 if(destinazione===sezione) link.setAttribute('aria-current','page');
});
var nav=document.querySelector('.site-nav');
if(nav){var change=document.createElement('a');change.href=home+'?uffici=1';change.textContent='Cambia uffici';change.className='cambia-uffici';nav.appendChild(change);}
function showSelected(){
 document.querySelectorAll('[data-ufficio]').forEach(function(el){el.hidden=!!selection && selection.indexOf(el.dataset.ufficio)<0;});
 var admin=!!selection && selection.indexOf('admin')>=0;
 document.querySelectorAll('a[href]').forEach(function(a){var href=a.getAttribute('href')||''; if(/(?:^|\/)(?:ruoli|rete)\.html(?:[?#]|$)/.test(href))a.hidden=!admin;});
 if(!admin && /\/(?:ruoli|rete)\.html$/.test(location.pathname)){var main=document.querySelector('main'),cappello=document.querySelector('.cappello');if(main){main.hidden=true;var note=document.createElement('section');note.className='blocco';var message=document.createElement('p');message.textContent='Questa sezione è disponibile nella vista Amministrazione.';var link=document.createElement('a');link.href=home+'?uffici=1';link.textContent='Cambia uffici selezionati';note.appendChild(message);note.appendChild(link);main.parentNode.insertBefore(note,main);}if(cappello)cappello.hidden=true;}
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
 if(!selection || edit){showSelected();openChooser();}else openContent();
 form.addEventListener('submit',function(e){e.preventDefault();var values=Array.from(form.querySelectorAll('input[name="uffici"]:checked')).map(function(x){return x.value;});var error=document.getElementById('errore-uffici');if(!values.length){error.hidden=false;return;}error.hidden=true;selection=values;try{localStorage.setItem(KEY,JSON.stringify(values));}catch(e){memory=true;}if(memory){var msg=document.createElement('p');msg.className='note';msg.textContent='Il browser non consente di salvare la scelta: potresti doverla ripetere alla prossima visita.';content.prepend(msg);}try{history.replaceState(null,'',location.pathname);}catch(e){}openContent();content.querySelector('h1').focus({preventScroll:true});});
 document.getElementById('annulla-scelta').addEventListener('click',function(){try{history.replaceState(null,'',location.pathname);}catch(e){}openContent();});
 var heading=content.querySelector('h1');if(heading)heading.setAttribute('tabindex','-1');
}else showSelected();
})();