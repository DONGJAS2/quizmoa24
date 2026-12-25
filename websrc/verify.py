from pathlib import Path
import sys,json,re,html
from html.parser import HTMLParser
from urllib.parse import urlparse
from xml.etree import ElementTree as ET
from collections import Counter
base=Path(__file__).resolve().parent
out=base/'preview' if '--preview' in sys.argv else base.parent/'public'
def read(file):return (out/file).read_text()
class P(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.refs=[];self.tags=[];self.metas={};self.canonical=[]
    def handle_starttag(self,tag,attrs):
        attr=dict(attrs)
        if tag not in 'meta input hr link img br'.split():self.tags.append(tag)
        if 'id' in attr:
            assert attr['id'] not in self.ids,(p.name,attr['id']);self.ids.add(attr['id'])
        if tag=='meta':self.metas[attr.get('property',attr.get('name',''))]=attr.get('content')
        if tag=='link' and attr.get('rel')=='canonical':self.canonical.append(attr['href'])
        for key in ['src','href']:
            if key in attr:self.refs.append(attr[key])
    def handle_endtag(self,tag):
        if tag not in 'meta input hr link img br'.split():
            assert self.tags and self.tags.pop()==tag,(p.name,tag,self.tags)
urls=[x[0].text for x in ET.parse(out/'sitemap.xml').getroot()]
root=urls[0]
assert root.startswith('https://') and root.endswith('/')
assert root+'sitemap.xml' in read('robots.txt')
guide_names={row[0] for row in json.loads((base/'guides.json').read_text())['pages']}
names=set();titles=set();descs=set();questions=[];categories=Counter();slugs=[]
for p in out.glob('*.html'):
    doc=P();f=p.read_text();doc.feed(f);doc.close()
    assert not doc.tags,(p.name,doc.tags)
    assert len(doc.canonical)==1 and doc.canonical[0]==doc.metas['og:url']==root+('' if p.stem=='index' else p.stem),p.name
    assert doc.canonical[0] in urls
    assert doc.metas['og:title']==html.unescape(re.search('<title>(.*?)</title>',f)[1])
    assert doc.metas['og:description']==doc.metas['description']
    assert doc.metas['google-adsense-account']=='ca-pub-9264947296424606'
    names.add(doc.canonical[0]);titles.add(doc.metas['og:title']);descs.add(doc.metas['description'])
    assert {'/app.js','/theme.css','/mark.svg'}.issubset(set(doc.refs))
    for ref in doc.refs:
        u=urlparse(ref)
        if u.netloc: continue
        if u.path:
            assert u.path.startswith('/'),(ref,p.name)
            path=u.path[1:] or 'index'
            if path.endswith('/'):path+='index.html'
            elif '.' not in path:path+='.html'
            assert (out/path).is_file(),(ref,p.name,path)
        if u.fragment:assert 'id="'+u.fragment+'"' in (read(path) if u.path else f),(ref,p.name)
    if p.stem in guide_names:
        assert '<h1>' in f
        if p.stem!='guide': assert '<section>' in f
    if p.stem not in {'index','about','privacy',*guide_names}:
        assert {'intro','quiz-data','stage','related','start'}<=doc.ids
        payload=json.loads(re.search('id="quiz-data">(.+?)</script>',f)[1])
        slug=payload['slug'];slugs.append(slug)
        assert slug==p.stem
        assert len(payload['questions'])==10
        assert payload['title'] in doc.metas['og:title']
        assert f.count('<article data-key=')==4
        assert '/'+slug not in doc.refs
        categories[payload['category']]+=1
        questions.extend(q['q'] for q in payload['questions'])
english=read('en/index.html')
assert '<html lang="en">' in english and f'<link rel="canonical" href="{root}en/">' in english
if '--preview' in sys.argv:
    assert 'noindex,nofollow' in english
    for f in out.glob('*.html'):
        html_text=f.read_text()
        assert '<meta name="robots" content="noindex,nofollow">' in html_text and 'pagead/js/adsbygoogle.js' not in html_text and 'googletagmanager.com/gtag/js' not in html_text,f.name
assert 'hreflang="ko"' in english and 'hreflang="en"' in english and (root+'en/') in urls
assert set(urls)==names|{root+'en/'} and len(urls)==len(set(urls))
assert len(names)==len(titles)==len(descs)==len(slugs)+3+len(guide_names)
home=read('index.html')
links=re.findall('<article data-key="([^"]+)"',home)
assert len(links)==len(set(links))==len(slugs) and set(links)==set(slugs)
if '--preview' not in sys.argv:
    assert len(names)==103+len(guide_names)
    assert len(categories)==5 and all(n==20 for n in categories.values())
    dupes=[q for q,n in Counter(questions).items() if n>1]
    assert not dupes,dupes[:10]
print('PASS HTML, links, assets, sitemap, unique metadata and categories',len(urls),'URLs,',len(questions),'questions',dict(categories))
