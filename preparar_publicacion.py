"""Ejecutar sobre una copia del sitio: python preparar_publicacion.py https://dominio-real.tld"""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import sys,re
base=sys.argv[1].rstrip('/') if len(sys.argv)==2 else ''
u=urlsplit(base)
if u.scheme!='https' or not u.hostname or u.path or u.query or u.fragment: raise SystemExit('Indique el dominio HTTPS definitivo, sin ruta.')
root=Path(__file__).resolve().parent
routes={'es':'/','en':'/en/','fr':'/fr/'}
for lang,route in routes.items():
 p=root/route.strip('/')/'index.html'; s=p.read_text(); s=re.sub(r'<!-- SEO_PUBLICACION -->.*?<!-- /SEO_PUBLICACION -->','',s,flags=re.S)
 tags=[f'<link rel="canonical" href="{escape(base+route)}">',f'<meta property="og:url" content="{escape(base+route)}">',f'<meta property="og:image" content="{escape(base+"/assets/social.webp")}">',f'<meta name="twitter:image" content="{escape(base+"/assets/social.webp")}">']
 tags += [f'<link rel="alternate" hreflang="{k}" href="{escape(base+r)}">' for k,r in {**routes,'x-default':'/'}.items()]
 s=s.replace('</head>','<!-- SEO_PUBLICACION -->'+'\n'.join(tags)+'<!-- /SEO_PUBLICACION -->\n</head>'); s=s.replace('noindex,nofollow','index,follow'); p.write_text(s)
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(base+r)+'</loc></url>' for r in routes.values())+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
