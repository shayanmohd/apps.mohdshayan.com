"""Check generated pages and local destinations without making network requests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re

SITE=Path(__file__).resolve().parents[1]
PAGES=['index.html','for-pilgrims.html','for-operators.html','about.html','contact.html','faq.html','terms.html']
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.tags=[];self.ids=set();self.links=[];self.resources=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self.tags.append((tag,a))
  if 'id' in a:
   assert a['id'] not in self.ids, f"duplicate ID {a['id']}"
   self.ids.add(a['id'])
  if tag=='a':self.links.append(a.get('href',''))
  if tag in ['img','script','link']:
   attr='href' if tag=='link' else 'src'
   if attr in a and not (tag=='link' and a.get('rel')=='canonical'):self.resources.append(a[attr])
  if tag=='img':assert 'alt' in a and 'width' in a and 'height' in a, a

parsed={name:Page((SITE/name).read_text()) for name in PAGES}
for name,p in parsed.items():
 text=(SITE/name).read_text()
 assert '—' not in text and '–' not in text, name
 assert '8920463911' not in text.replace(' ','') and 'wa.me' not in text, name
 assert sum(tag=='h1' for tag,a in p.tags)==1, name
 assert not any(tag in ['script','iframe','form'] for tag,a in p.tags), name
 assert any(tag=='link' and a.get('rel')=='canonical' for tag,a in p.tags),name
 for resource in p.resources:
  u=urlsplit(resource);assert not u.scheme and not u.netloc,(name,resource)
  assert (SITE/u.path).is_file(),(name,resource)
 for href in p.links:
  u=urlsplit(href)
  if u.scheme or u.netloc:continue
  target=(SITE/unquote(u.path)) if u.path else SITE/name
  if target.is_dir():target=target/'index.html'
  assert target.is_file(),(name,href)
  if u.fragment:
   target_page=parsed.get(target.name) or Page(target.read_text())
   assert unquote(u.fragment) in target_page.ids,(name,href)
assert sum(tag=='section' for tag,a in parsed['index.html'].tags)==7
assert all(url.startswith('assets/') for p in parsed.values() for url in p.resources)
assert sum(tag=='h3' for tag,a in parsed['faq.html'].tags)==13
assert 'faq.html' in (SITE/'sitemap.xml').read_text()
# The draft's source is stored explicitly; its wording is preserved by the renderer.
source=json.loads((SITE/'tools/terms-source.json').read_text())
assert len(source['sections'])==11
assert 'Draft for legal review. Not yet in force.' in (SITE/'terms.html').read_text()
assert '<meta name="robots" content="noindex">' in (SITE/'terms.html').read_text()
assert 'terms.html' not in (SITE/'sitemap.xml').read_text()
# Design guards (AI tells removed 14 December 2026). These stay fixed.
css=(SITE/'assets/site.css').read_text()
POLICY_DIR=SITE.parent/'privacy-policies'
POLICIES=['noor-hidayah-privacy-policy.html','noor-hidayah-support.html','noor-hidayah-delete-account.html']
# No tracked all-caps eyebrow. The home hero keeps its one line, in plain case.
for name,p in parsed.items():
 eyebrows=sum('eyebrow' in (a.get('class') or '').split() for tag,a in p.tags)
 assert eyebrows==(1 if name=='index.html' else 0),(name,'eyebrow count',eyebrows)
for rule in re.findall(r'\.eyebrow\{([^}]*)\}',css):
 assert not re.search(r'letter-spacing|text-transform',rule),('.eyebrow styling',rule)
# No middle dots in metadata lines, on the generated pages or the three policy pages.
for name in PAGES:
 assert '·' not in (SITE/name).read_text(),(name,'middle dot')
for name in POLICIES:
 text=(POLICY_DIR/name).read_text()
 assert '·' not in text,(name,'middle dot')
 meta=re.findall(r'<p class="meta">(.*?)</p>',text)
 assert len(meta)==1,(name,'one meta line',meta)
# Notice callouts carry no coloured bar down the start edge.
for rule in re.findall(r'\.notice\s*\{([^}]*)\}',css):
 assert 'border' not in rule,('site.css .notice border',rule)
for name in POLICIES:
 for rule in re.findall(r'\.notice\s*\{([^}]*)\}',(POLICY_DIR/name).read_text()):
  assert 'border' not in rule,(name,'.notice border',rule)
# No decorative diamond before the feature titles, and no start-edge rule beside the operator list.
assert 'benefit-marker' not in css and 'benefit-marker' not in (SITE/'index.html').read_text(),'benefit-marker diamond is back'
for rule in re.findall(r'\.benefit\{([^}]*)\}',css):
 assert 'grid-template-columns' not in rule,('.benefit',rule)
for rule in re.findall(r'\.plain-list li\{([^}]*)\}',css):
 assert 'border' not in rule,('.plain-list li',rule)
# "Real" as emphasis: the gallery line keeps its synthetic-data disclosure without it.
index=(SITE/'index.html').read_text()
assert 'Screens from the current test build, with example journey data.' in index
assert not re.search(r'\breal (screens|work|results|listeners)\b',index,re.I),'"real" used for emphasis on the home page'
print('7 pages: links/fragments, local assets, one h1, 7 homepage sections, no script/form/analytics, no SOSA phone and no em/en dashes passed.')
print('Design guards passed: one plain-case eyebrow, no middle dots, no start-edge bars on notices, no feature diamonds or list rules, no "real" emphasis.')
