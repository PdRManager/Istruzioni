from pathlib import Path
import hashlib,json
root=Path.cwd()/'SitoIstruzioni_V2'
pkg=root/'PuntiRipristino'/'PacchettoTemaV2'
css='''/* Tema coordinato con la guida rapida V2 */
:root { color-scheme: light; --sfondo:#f4f7fb; --carta:#fff; --riga-alt:#f4f7fb; --bordo:#d9e3ed; --testo:#172b45; --testo-tenue:#536b81; --accento:#195ca5; --selezione:#e8f1fb; --intestazione:#123d70; --intestazione-testo:#fff; --giallo-fondo:#fff7e5; --giallo-testo:#745212; --buono-fondo:#e9f6ef; --buono-testo:#17633b; --verde:#195ca5; --verde-scuro:#124b85; --gradiente:#195ca5; --ombra:0 4px 18px #204a7410; --ombra-alta:0 8px 20px #204a7420; --raggio:16px; --colonna:1080px; }
body { font-family:system-ui,-apple-system,'Segoe UI',sans-serif; line-height:1.55; }
h1,h2,h3 { letter-spacing:-.03em; }
.barra { background:#123d70; border:0; backdrop-filter:none; }
.barra .dentro { padding:12px 18px; }
.marchio { color:white; }
.marchio .segno { background:#fff; color:#123d70; box-shadow:none; }
.barra nav a { color:#e7f0fa; }
.barra nav a:hover, .barra nav a[aria-current] { background:#e8f1fb; color:#123d70; }
.barra nav a.ritorno-rapido { background:#fff; color:#123d70; font-weight:800; }
.cappello { background:#f4f7fb; color:#172b45; padding:36px 20px 30px; text-align:left; }
.cappello::after { display:none; }
.cappello > * { max-width:1080px; margin-left:auto; margin-right:auto; }
.cappello .briciole { color:#315d8c; opacity:1; margin:0 auto 18px; }
.cappello .briciole a { color:#315d8c; }
.cappello .occhiello { color:#2767a7; opacity:1; letter-spacing:.1em; margin:0 auto 8px; }
.cappello h1,.cappello .grande { font-size:clamp(2rem,4vw,3.2rem); margin:0 auto; }
.cappello .guida { color:#4d6176; opacity:1; margin:12px auto 0; max-width:1080px; }
.cappello .icona-grande { display:none; }
.cappello .loghi { justify-content:flex-start; margin:0 auto 20px; }
.cappello .bottoni { justify-content:flex-start; max-width:1080px; margin:20px auto 0; }
.cappello .finestra { margin:24px auto 0; max-width:1080px; }
.bottone,.bottone.vuoto { background:#195ca5; border:1px solid #195ca5; color:#fff; box-shadow:none; }
.bottone:hover,.bottone.vuoto:hover { background:#124b85; }
.blocco { margin:40px 0; }
.blocco > h2 { font-size:clamp(1.35rem,2.4vw,1.8rem); }
.carta,.tessera,.ufficio-carta,.domanda,.finestra { box-shadow:0 4px 18px #204a7410; border-color:#d9e3ed; }
.tessera:hover,.ufficio-carta:hover { box-shadow:0 8px 20px #204a7420; border-color:#397bbd; }
.occhiello { letter-spacing:.1em; }
.chiamata { background:#e8f1fb; color:#172b45; box-shadow:none; }
.chiamata p,.chiamata h2 { color:#172b45; }
footer { background:#123d70; color:#e7f0fa; }
a:focus-visible,button:focus-visible,summary:focus-visible { outline:3px solid #f5a623; outline-offset:3px; }
@media(max-width:640px) { .barra .dentro { flex-wrap:wrap; gap:5px; } .barra nav { width:100%; margin-left:0; padding-bottom:3px; } .cappello { padding:26px 18px 22px; } .blocco { margin:30px 0; } }
'''
changes={'guida-completa/tema-v2.css':css.encode('utf8')}
for f in sorted((root/'guida-completa').glob('*.html')):
    s=f.read_text(encoding='utf8')
    marker='</head>'
    if s.count(marker)!=1: raise RuntimeError(f'Head inatteso: {f}')
    s=s.replace(marker,'<link rel="stylesheet" href="tema-v2.css?v=1">\n'+marker,1)
    marker='<nav><a href="index.html"'
    if marker not in s: raise RuntimeError(f'Navigazione inattesa: {f}')
    s=s.replace(marker,'<nav aria-label="Navigazione principale"><a class="ritorno-rapido" href="../index.html">← Guida rapida</a><a href="index.html"',1)
    s=s.replace('Non si correggono a mano: si rifanno con <code>python crea_sito.py</code>.','Guida completa della versione 2 del sito.')
    changes[str(f.relative_to(root)).replace('\\','/')]=s.encode('utf8')
def sha(b):return hashlib.sha256(b).hexdigest()
manifest={'file':{}}
for rel,data in changes.items():
    original=root/rel
    manifest['file'][rel]={'prima':sha(original.read_bytes()) if original.is_file() else None,'dopo':sha(data)}
    dest=pkg/'File'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
(pkg/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('Preparati',len(changes),'file con impronte verificate.')
