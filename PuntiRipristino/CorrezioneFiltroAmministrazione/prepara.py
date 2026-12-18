from pathlib import Path
import hashlib,json
root=Path.cwd()/'SitoIstruzioni_V2'; pkg=root/'PuntiRipristino'/'CorrezioneFiltroAmministrazione'; rel='preferenze-uffici.js';p=root/rel;original=p.read_bytes();s=original.decode('utf8')
old="if(!selection || edit)openChooser();else openContent();";new="if(!selection || edit){showSelected();openChooser();}else openContent();"
if s.count(old)!=1:raise RuntimeError('Punto di modifica inatteso')
data=s.replace(old,new).encode('utf8');dest=pkg/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);(pkg/'manifest.json').write_text(json.dumps({'file':{rel:{'prima':hashlib.sha256(original).hexdigest(),'dopo':hashlib.sha256(data).hexdigest()}}},indent=2),encoding='utf8')
