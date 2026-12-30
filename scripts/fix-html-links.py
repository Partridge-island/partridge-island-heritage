
"""Fix raw HTML links in generated pages while keeping GitHub Markdown usable."""
from pathlib import Path
from urllib.parse import urlsplit, unquote, quote
import html, os, posixpath, re, sys

root=Path(__file__).resolve().parents[1]
site=Path(sys.argv[1]).resolve()

sources={}
for p in [root/'README.md',root/'CREDITS.md',root/'LICENSE.md',*sorted(root.glob('[01][0-9]-*/**/*.md'))]:
 rel=p.relative_to(root).as_posix()
 if p.name=='README.md':
  dest=posixpath.join(posixpath.dirname(rel),'index.html')
 else:
  dest=rel[:-3]+'/index.html'
 sources[dest]=rel

def output_for(target):
 if target=='README.md': return 'index.html'
 if target.endswith('/README.md'): return target[:-len('README.md')]
 if target.endswith('.md'): return target[:-3]+'/'
 if (root/target).is_dir():
  if (root/target/'README.md').exists(): return target.rstrip('/')+'/'
 return target

def resolve(base,path):
 path=unquote(path)
 p=posixpath.normpath(posixpath.join(base,path))
 return '' if p=='.' else p

changed=0
count=0
for out in site.rglob('*.html'):
 dest=out.relative_to(site).as_posix()
 if dest not in sources: continue
 src=sources[dest]
 sb=posixpath.dirname(src)
 ob=posixpath.dirname(dest)
 original=out.read_text()
 start=original.find('<article class="md-content__inner md-typeset">')
 end=original.find('</article>',start)
 if start<0 or end<0: continue
 article=original[start:end]

 def fix(m):
  global count
  attr,raw=m.group(1),m.group(2)
  u=html.unescape(raw)
  sp=urlsplit(u)
  if not u or sp.scheme or sp.netloc or u.startswith(('#','/')) or not sp.path:
   return m.group(0)
  current=resolve(ob,sp.path)
  curpath=site/current
  if curpath.is_dir(): curpath=curpath/'index.html'
  if curpath.exists(): return m.group(0)
  target=resolve(sb,sp.path)
  if target.startswith('../') or not (root/target).exists():
   return m.group(0)
  newtarget=output_for(target)
  relative=posixpath.relpath(newtarget or '.',ob or '.')
  if (not newtarget or newtarget.endswith('/')) and not relative.endswith('/'):
   relative+='/'
  if relative=='./': relative='./'
  result=quote(relative,safe='/@:+,;=-._~')
  if sp.query: result+='?'+sp.query
  if sp.fragment: result+='#'+sp.fragment
  count+=1
  return attr+'="'+html.escape(result,quote=True)+'"'
 
 article=re.sub(r'\b(href|src)="([^"]*)"',fix,article)
 def lightbox(m):
  attrs,inner=m.group(1),m.group(2)
  if 'glightbox' in attrs or '<img' not in inner or 'off-glb' in inner:
   return m.group(0)
  href=re.search(r'href="([^"]+)"',attrs)
  if not href or not re.search(r'\.(?:jpe?g|png|gif|webp)$',href.group(1),re.I):
   return m.group(0)
  alt=re.search(r'<img[^>]*alt="([^"]*)"',inner)
  title=' data-title="'+(alt.group(1) if alt else '')+'"'
  return '<a class="glightbox" data-type="image" data-width="100%" data-height="auto"'+title+attrs+'>'+inner+'</a>'
 article=re.sub(r'<a\b([^>]*)>(.*?)</a>',lightbox,article)

 new=original[:start]+article+original[end:]
 if new!=original:
  out.write_text(new)
  changed+=1
print(f'Fixed {count} HTML links on {changed} pages.')
