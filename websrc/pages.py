"""Build an ad-free, untracked GitHub Pages preview with relative URLs."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re,shutil
repo=Path(__file__).resolve().parents[1]
src=repo/'public'
out=repo/'_site'
out.mkdir(exist_ok=True)
def relative(m):
    key,path,frag=m.groups()
    if not path: path='index.html'
    elif '.' not in path:path+='.html'
    return f'{key}="./{path}{frag or ""}"'
for f in src.iterdir():
    if f.suffix=='.html':
        s=f.read_text()
        head,body=s.split('</head>',1)
        head=re.sub(r'<script\b[^>]*>.*?</script>',lambda m: m[0] if 'src="/app.js"' in m[0] else '',head,flags=re.S)
        head=re.sub(r'<meta name="google-adsense-account"[^>]*>','<meta name="robots" content="noindex,nofollow">',head)
        head=head.replace('https://quizmoa24.com/hero.webp','https://dongjas2.github.io/quizmoa24/hero.webp')
        body=body.replace('호스팅 업체 Cloudflare는','이 미리보기는 GitHub Pages에서 제공하며 방문 통계와 광고를 사용하지 않아요. 정식 사이트 호스팅 업체인 Cloudflare는')
        page=re.sub(r'(href|src)="/([a-zA-Z0-9.-]*)(#[^"]*)?"',relative,head+'</head>'+body)
        assert 'googletagmanager.com' not in page and 'adsbygoogle' not in page and 'name="robots"' in page
        for u in re.findall(r'(?:href|src)="([^"]+)"',page):
            parsed=urlsplit(u)
            if not parsed.netloc and parsed.path:
                assert (src/parsed.path).is_file(),(u,f)
        (out/f.name).write_text(page)
    elif f.name=='app.js':
        js=f.read_text().replace("location.assign('/'+allowed[rand(allowed.length)])","location.assign('./'+allowed[rand(allowed.length)]+'.html')").replace("href='/'+daily.dataset.key","href='./'+daily.dataset.key+'.html'").replace("const base=document.querySelector('link[rel=\"canonical\"]').href;","const base=location.origin+location.pathname;").replace('href="/#quizzes"','href="./index.html#quizzes"')
        assert "location.assign('./'" in js and "const base=location.origin" in js
        (out/f.name).write_text(js)
    elif f.suffix in {'.css','.webp','.svg'}:shutil.copyfile(f,out/f.name)
assert len(list(out.glob('*.html')))==103
print('Verified 103 preview pages')
