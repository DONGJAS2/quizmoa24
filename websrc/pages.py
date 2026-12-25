"""Build a noindex, ad-free GitHub Pages preview with relative paths."""
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
import posixpath
import re
import shutil

repo = Path(__file__).resolve().parents[1]
src = repo / 'public'
out = repo / '_site'
# The preview is generated output only; discard stale pages from previous builds.
if out.exists():
    shutil.rmtree(out)
out.mkdir()


def to_relative(match, html_path):
    key, url = match.groups()
    parsed = urlsplit(url)
    if parsed.netloc or not parsed.path.startswith('/'):
        return match.group(0)
    path = parsed.path.lstrip('/')
    if not path or path.endswith('/'):
        path += 'index.html'
    elif '.' not in Path(path).name:
        path += '.html'
    assert (src / path).is_file(), (url, html_path)
    target = posixpath.relpath(path, html_path.parent.as_posix())
    if not target.startswith('../'):
        target = './' + target
    if parsed.query:
        target += '?' + parsed.query
    if parsed.fragment:
        target += '#' + parsed.fragment
    return f'{key}="{target}"'


for f in sorted(src.rglob('*')):
    if not f.is_file():
        continue
    path = f.relative_to(src)
    target = out / path
    if f.suffix == '.html':
        s = f.read_text()
        head, body = s.split('</head>', 1)
        # Leave application scripts and embedded quiz data intact; strip tracking scripts only.
        head = re.sub(r'<script\b[^>]*>.*?</script>', lambda m: '' if any(
            marker in m[0] for marker in ('googletagmanager.com', 'adsbygoogle', 'window.dataLayer')) else m[0], head, flags=re.S)
        head = re.sub(r'<meta name="(?:google-adsense-account|google-site-verification|robots)"[^>]*>', '', head)
        head += '<meta name="robots" content="noindex,nofollow">'
        head = head.replace('https://quizmoa24.com/hero.webp', 'https://dongjas2.github.io/quizmoa24/hero.webp')
        body = body.replace('호스팅 업체 Cloudflare는', '이 미리보기는 GitHub Pages에서 제공하며 방문 통계와 광고를 사용하지 않아요. 정식 사이트 호스팅 업체인 Cloudflare는')
        page = re.sub(r'(href|src)="(/[^\"]*)"', lambda m: to_relative(m, path), head + '</head>' + body)
        assert 'googletagmanager.com' not in page and 'adsbygoogle' not in page and 'name="robots" content="noindex,nofollow"' in page, path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)
    elif path.as_posix() == 'app.js':
        js = f.read_text().replace("location.assign('/'+allowed[rand(allowed.length)])", "location.assign('./'+allowed[rand(allowed.length)]+'.html')").replace("href='/'+daily.dataset.key", "href='./'+daily.dataset.key+'.html'").replace("const base=document.querySelector('link[rel=\"canonical\"]').href;", "const base=location.origin+location.pathname;").replace('href="/#quizzes"', 'href="./index.html#quizzes"')
        assert "location.assign('./'" in js and "const base=location.origin" in js
        target.write_text(js)
    elif f.suffix in {'.css', '.webp', '.svg'}:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, target)

pages = list(out.rglob('*.html'))
assert len(pages) == len(ET.parse(src/'sitemap.xml').getroot()), len(pages)
for f in pages:
    for url in re.findall(r'(?:href|src)="([^"]+)"', f.read_text()):
        parsed = urlsplit(url)
        if parsed.netloc or parsed.scheme or not parsed.path:
            continue
        assert not parsed.path.startswith('/'), (url, f)
        target = f.parent / parsed.path
        assert target.resolve().is_relative_to(out.resolve()) and target.is_file(), (url, f)
assert 'const quizzes=' in (out/'en/index.html').read_text()
print(f'Verified {len(pages)} preview pages, including English and guides')
