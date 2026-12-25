"""Build flat static assets and source-independent canonical URLs."""
import os,re,json,shutil,datetime,itertools
from pathlib import Path
from html import escape as h
from icons import art,ico,palette,gestures
root=Path(__file__).resolve().parent
out=root/'preview' if os.environ.get('QUIZ_PREVIEW')=='1' else root.parent/'public'
data=root.parent/'data'
out.mkdir(exist_ok=True)
(out/'en').mkdir(exist_ok=True)
english=(root/'en-index.html').read_text(encoding='utf8')
if os.environ.get('QUIZ_PREVIEW')=='1':english=english.replace('<head>','<head><meta name="robots" content="noindex,nofollow">')
(out/'en'/'index.html').write_text(english,encoding='utf8')
domain=os.environ.get('QUIZ_DOMAIN','quizmoa24.com')
assert re.fullmatch('[a-z0-9.-]+',domain)
base='https://'+domain+'/'
publisher='ca-pub-9264947296424606'
preview=os.environ.get('QUIZ_PREVIEW')=='1'
fragment=root/'head-fragment.html'
verification=(fragment.read_text().strip() if fragment.is_file() and not preview else '') or '<!--SITE_VERIFICATION-->'
brand='퀴즈모아24'
categories=list(palette)
sets={}
items={}
def save(fn,source): (out/fn).write_text(source,encoding='utf8')
def js(obj):return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
def icon(i):
    q=items[i]
    return art(q['category'],q['icon'])
for n,k in enumerate(['general','initials','fun','korean','logic']):
    p=data/(k+'.json')
    rows=json.loads(p.read_text()) if p.exists() else []
    if preview and not rows:
        rows=[dict(title=categories[n]+' 샘플 '+str(j),slug=k+str(j),description=f'{categories[n]} {j} 연습 퀴즈입니다.',category=categories[n],questions=[dict(q=f'기본 문제 {t}',options=['맞음','틀림'],explanation='이것은 기본 설명입니다.') for t in range(10)]) for j in range(20)]
    cat=categories[n]
    sets[cat]=[]
    for j,q in enumerate(rows):
        slug=q['slug']
        assert re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',slug) and slug not in ('about','privacy','index') and slug not in items,slug
        assert q['category']==cat and len(q['questions'])==10,(slug,q['category'],cat)
        assert q['title'].strip() and q['description'].strip()
        q['icon']=j
        for qa in q['questions']:
            opts=qa['options']
            assert len(set(opts))==len(opts) and 2<=len(opts)<=5 and all(s.strip() for s in [qa['q'],qa['explanation'],*opts]),(slug,qa)
        sets[cat].append(slug)
        items[slug]=q
    if not preview: assert len(rows)==20,(k,len(rows))
slugs=[s for row in itertools.zip_longest(*sets.values()) for s in row if s]
count=len(slugs)
guides=json.loads((root/'guides.json').read_text())
guide_slugs=[row[0] for row in guides['pages']]
assert not set(guide_slugs)&set(slugs)
assert len({q['title'] for q in items.values()})==count
assert len({q['description'] for q in items.values()})==count
# Keep generated previews out of subsequent builds.
for f in out.glob('*.html'):
    if f.stem not in {'index','about','privacy',*slugs,*guide_slugs}:f.unlink()
for f in ['theme.css','mark.svg','hero.webp']:shutil.copyfile(root/f,out/f)
save('ads.txt',f'google.com, {publisher[3:]}, DIRECT, f08c47fec0942fa0\n')
save('robots.txt','User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
save('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+base+k+'</loc></url>\n' for k in ['',*slugs,'about','privacy',*guide_slugs,'en/'])+'</urlset>\n')
save('app.js',"'use strict';\n(()=>{\nconst slugs="+js(slugs)+', icons='+js({k:ico(k) for k in gestures})+';\n'+(root/'app.js').read_text()+'\n})();\n')
def logo():return '<a class="brand" href="/"><img src="/mark.svg" alt="" width="39" height="39">퀴즈모아<b>24</b></a>'
def shell(s,title,desc,body,kind='quiz',payload=None):
    canonical=base+s
    data='' if payload is None else f'<script type="application/json" id="quiz-data">{js(payload)}</script>'
    title=h(title);desc=h(desc)
    nav='<a href="/#quizzes" class="all" aria-label="전체 퀴즈">'+ico('book')+'전체 퀴즈</a>' if s else '<button id="saved" class="all" aria-label="저장한 퀴즈" aria-pressed="false">'+ico('bookmark')+'저장한 퀴즈</button>'
    ads=f'<script async crossorigin="anonymous" src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={publisher}"></script>' if kind!='info' and not preview else ''
    html=f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{'<meta name="robots" content="noindex,nofollow">' if preview else ''}<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#fffcf6">
<meta name="google-adsense-account" content="{publisher}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/mark.svg" type="image/svg+xml">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}hero.webp">
<meta property="og:image:alt" content="책을 든 노란 병아리">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{brand}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/theme.css">
{verification}
{ads}
<script defer src="/app.js"></script>
</head>
<body class="{kind}">
<a href="#main" class="skip">본문 바로가기</a>
<header><div class="wrap top">{logo()}<nav aria-label="주 메뉴">{nav}<button id="random" class="random">{ico('dice')}랜덤 퀴즈</button></nav></div></header>
<main id="main" class="wrap">{body}</main>
<div role="status" aria-live="polite" id="toast"></div>
<footer><div class="wrap"><div class="footbar"><strong>© {brand}</strong><a href="/about">사이트 소개</a><a href="/privacy">개인정보 안내</a></div><p>퀴즈를 풀고 해설로 복습해 보세요. 점수는 가볍게 즐기는 기록으로 활용해 주세요.</p></div></footer>
{data}</body></html>
'''
    if not s:
        html=html.replace('</head>', "<link rel=\"alternate\" hreflang=\"ko\" href=\"https://quizmoa24.com/\"><link rel=\"alternate\" hreflang=\"en\" href=\"https://quizmoa24.com/en/\"><link rel=\"alternate\" hreflang=\"x-default\" href=\"https://quizmoa24.com/\">"+'</head>').replace('</header>', '</header>'+"<div aria-label=\"언어 선택 / Language\" role=\"navigation\" style=\"display:flex;justify-content:flex-end;align-items:center;gap:6px;padding:8px 4%;background:#fff;border-bottom:1px solid #dce3e9;font:14px/1.4 system-ui,sans-serif;color:#26384a\"><span lang=\"ko\" aria-current=\"page\" style=\"padding:6px 11px;border-radius:7px;background:#e9eef4;font-weight:700\">한국어</span><a lang=\"en\" hreflang=\"en\" href=\"/en/\" style=\"padding:5px 11px;border:1px solid #bac8d4;border-radius:7px;text-decoration:none;font-weight:700;color:#164d85;background:white\">English</a></div>")
    save((s or 'index')+'.html',html)
def bookmark(s):
    return f'<button type="button" class="keep" data-save="{s}" aria-label="{h(items[s]["title"])} 저장" aria-pressed="false">{ico("bookmark")}</button>'
def card(s,searchable=False):
    q=items[s]
    title=h(q['title'])
    terms=' data-keywords="'+h(q["description"])+'"' if searchable else ""
    color=palette[q['category']][1]
    return f'<article data-key="{s}" data-cat="{q["category"]}"{terms} class="card"><a href="/{s}">{icon(s)}<span class="subline"><b style="color:{color}">{q["category"]}</b><span>10문제</span></span><h3>{title}</h3></a>{bookmark(s)}</article>'
def cards(keys,searchable=False):return '\n'.join(card(s,searchable) for s in keys)
def genre(s):return f'<button type="button" data-catfilter="{s}" aria-pressed="{str(s=="전체").lower()}">{s}</button>'
today=slugs[(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()-datetime.date(1970,1,1)).days%count]
daily=items[today]
home=f'''
<section class="hero">
<div class="lead">
<span class="eyebrow">{ico('spark')}오늘의 퀴즈</span>
<h1 id="daytitle">{h(daily['title'])}</h1>
<p>하루 10문제, 오늘은 몇 개나 맞힐 수 있을까요?</p>
<a class="primary" href="/{today}" id="today">지금 도전하기 {ico('arrow')}</a>
</div>
<img src="/hero.webp" width="900" height="900" alt="" fetchpriority="high">
</section>
<section id="learnProgress" class="progress-summary" aria-labelledby="learnTitle"><div><h2 id="learnTitle">내 학습 기록</h2><p id="learnSummary" role="status">이 브라우저에서 완료한 퀴즈와 만점 달성을 확인하세요.</p></div><button type="button" class="outline" id="resetProgress" disabled>점수 기록 삭제</button></section>
<section id="quizzes" aria-labelledby="heading">
<div class="listbar"><h2 id="heading">전체 퀴즈</h2><b id="total" aria-live="polite">{count}</b>
<label class="search">{ico('search')}<input type="search" id="search" maxlength="80" placeholder="퀴즈 검색" aria-label="퀴즈 검색"></label></div>
<nav id="filters" aria-label="퀴즈 분류">{''.join(genre(t) for t in ['전체',*categories])}</nav>
<div class="grid" id="grid">{cards(slugs,True)}</div>
<section class="empty" hidden id="empty"><p id="hint"></p><button id="reset" class="outline">전체 퀴즈 보기</button></section>
<button class="outline" id="more" hidden>퀴즈 더 보기</button>
</section>
'''
shell('',f'{brand} | 무료 상식·초성·넌센스·맞춤법·추리 퀴즈 {count}개',f'하루 10문제로 두뇌를 깨워 보세요. 무료 퀴즈 {count}개에서 마음에 드는 주제를 고르고 정답 해설, 오답 복습, 친구와 점수 공유까지 회원가입 없이 즐겨요.',home+guides['home'],'home')
guidance={
 '상식':'답을 고르면 정답과 함께 기억해 둘 만한 배경지식이 나와요. 헷갈린 내용은 마지막에 다시 확인해 보세요.',
 '초성':'문제에 나온 초성을 한 글자씩 읽고 힌트에 딱 맞는 낱말을 골라 보세요. 글자 수를 먼저 세어 보아도 좋아요.',
 '넌센스':'문장을 소리 내어 읽어 보세요. 같은 소리도 다른 뜻으로 들릴 수 있어요. 답을 누르면 수수께끼의 풀이를 볼 수 있어요.',
 '맞춤법':'문장 안에서 어떤 뜻으로 쓰였는지 생각하며 표기를 골라 보세요. 매번 답을 고른 뒤 올바른 쓰임을 확인할 수 있어요.',
 '추리':'문제에 주어진 조건을 먼저 짚어 보세요. 단서를 하나씩 대조하며 맞지 않는 보기를 지워 나가면 답에 가까워져요.'
}
for s in slugs:
    q=items[s]
    cat=q['category']
    within=sets[cat]
    pos=within.index(s)
    others=within[pos+1:]+within[:pos]
    more=others[:3]+[next(t for t in slugs[(slugs.index(s)+1):]+slugs if items[t]['category']!=cat)]
    qs=q['questions']
    previewList=''.join(
        f'<details class="study"><summary><span>{i:02}</span>{h(v["q"])}</summary><div><strong>정답 · {h(v["options"][0])}</strong><p>{h(v["explanation"])}</p></div></details>'
        for i,v in enumerate(qs,1)
    )
    top=f'''
<div id="intro">
<article class="panel startbox">
<div class="introart">{icon(s)}</div>
<div class="introcopy"><p class="subline"><b>{cat}</b><span>10문제</span><span>시간 제한 없음</span></p>
<h1>{h(q['title'])}</h1><p class="desc">{h(q['description'])}</p>
<div class="tools"><button class="primary" id="start">퀴즈 시작하기 {ico('arrow')}</button>{bookmark(s)}</div>
<noscript>문제를 풀려면 자바스크립트를 켜 주세요.</noscript></div>
</article>
<div class="guide"><h2>이렇게 풀어 보세요</h2><p>{guidance[cat]}</p>
<details class="studylist"><summary>문제와 해설 미리 보기</summary><p>각 문제를 누르면 정답과 해설이 펼쳐져요.</p>{previewList}</details></div></div>
<div id="stage" hidden></div>
<section class="related" id="related"><h2>다음 퀴즈도 도전해 볼까요?</h2><div class="grid">{cards(more)}</div></section>'''
    shell(s,q['title']+' | '+brand,q['description']+' 10문제를 풀고 각 문항의 정답과 해설을 바로 확인해 보세요.',top,payload={k:q[k] for k in ['slug','title','category','questions']})
def info(s,title,desc,body):shell(s,title+' | '+brand,desc,'<article class="panel reading"><h1>'+title+'</h1>'+body+'<a class="primary" href="/#quizzes">퀴즈 고르기 '+ico('arrow')+'</a></article>','info')
for s,title,desc,body in guides['pages']: info(s,title,desc,body)
reference_notes='\n'.join(p.read_text() for p in data.glob('*-sources.txt'))
references=[('https://www.korean.go.kr/kornorms/m/m_regltn.do','국립국어원 · 한글 맞춤법과 해설'),
    ('https://www.korean.go.kr/hangeul/principle/004.html','국립국어원 · 외래어 표기'),
    ('https://krdict.korean.go.kr/kor/dicSearch/SearchView?ParaWordNo=80709','국립국어원 한국어기초사전 · 칠전팔기'),
    ('https://science.nasa.gov/solar-system/planets/','미국 항공우주국(NASA) · 태양계 행성'),
    ('https://oceanservice.noaa.gov/facts/biggestocean.html','미국 해양대기청(NOAA) · 세계에서 가장 큰 바다'),
    ('https://www.usgs.gov/water-science-school/science/evaporation-and-water-cycle','미국 지질조사국(USGS) · 증발과 물의 순환')]
links=''.join(f'<li><a href="{h(ref)}">{h(name)}</a></li>' for ref,name in references if ref in reference_notes)
sources='<h2>함께 읽어 볼 자료</h2><p>맞춤법과 상식 문제를 만들 때 참고한 자료 중 일부예요. 해설을 읽고 더 궁금한 내용이 생기면 아래에서 살펴보세요.</p><ul>'+links+'</ul>' if links else ''
info('about','퀴즈모아24 소개','오늘의 퀴즈, 과목별 문제 풀이와 해설, 점수 공유 및 저장 목록 사용법을 알려드려요.',f'''
<p>퀴즈모아24는 쉬는 시간에 한 주제씩 가볍게 도전할 수 있는 무료 퀴즈 모음이에요. 상식, 초성, 넌센스, 맞춤법, 추리 다섯 가지 분야에 {count}개의 퀴즈를 준비했어요.</p>
<h2>오늘의 퀴즈는 매일 바뀌어요</h2><p>한국 시간으로 날짜가 바뀌면 첫 화면에서 다른 주제를 소개해요. 랜덤 퀴즈를 눌러 새로운 분야에 도전하거나 북마크를 눌러 다음에 풀 문제를 모아 보세요.</p>
<h2>답을 고르면 바로 해설이 나와요</h2><p>퀴즈마다 열 문제가 있어요. 제한 시간은 없으며 각 문제의 답은 한 번만 고를 수 있어요. 한 문제당 10점씩, 만점은 100점이에요. 마지막에 틀린 문제와 내가 고른 답, 올바른 풀이를 다시 볼 수 있어요. 틀린 문제만 다시 풀어 정답을 기억할 수 있습니다. 오답 연습 점수는 전체 10문제 점수에 합산하지 않아요.</p>
<h2>내 학습 기록</h2><p>전체 10문제를 완료하면 이 브라우저에 퀴즈별 최고 정답 수와 최근 정답 수만 기록합니다. 홈에서 도전한 퀴즈 수와 만점 달성을 확인하고 기록을 삭제할 수 있어요.</p><h2>친구에게 점수로 도전장을 보내요</h2><p>점수 링크를 보내면 친구가 같은 퀴즈에 도전할 수 있어요. 공유 점수는 URL에 저장되는 재미용 기록이에요. 한 번 더 풀 때는 보기 순서가 달라질 수 있어요.</p>{sources}''')
info('privacy','개인정보 및 쿠키 안내','퀴즈 응답의 처리와 저장한 퀴즈 삭제, 결과 공유, 방문 통계와 광고 쿠키 설정을 안내합니다.','''
<h2>퀴즈와 저장 목록</h2><p>퀴즈를 풀 때 이름이나 연락처를 묻지 않아요. 채점과 복습은 지금 쓰는 브라우저에서 처리하며 운영자에게 개별 답안이 전송되지 않아요. 새로고침하면 풀던 내용과 해당 회차의 오답 연습 목록은 사라져요. 전체 10문제를 완료하면 각 퀴즈의 최근·최고 정답 수만 브라우저의 로컬 저장소에 저장합니다. 개별 답안은 저장하지 않으며 홈의 점수 기록 삭제 버튼으로 지울 수 있어요. 저장한 퀴즈의 식별자는 브라우저의 로컬 저장소에 남아요. 북마크를 다시 누르거나 사이트 데이터를 삭제해 지울 수 있어요. 퀴즈 목록의 분류와 검색 내용은 브라우저의 방문 기록 상태에 임시로 보관될 수 있어요.</p>
<h2>링크 공유</h2><p>점수를 공유하면 링크에 맞힌 개수가 들어가요. 링크를 받은 사람은 그 점수를 볼 수 있어요. 개별 답안은 공유 링크에 포함되지 않아요.</p>
<h2>접속 정보와 방문 통계</h2><p>호스팅 업체 Cloudflare는 서비스 제공과 보안을 위해 IP 주소와 요청 정보 등을 처리할 수 있어요. Google 애널리틱스를 통해 페이지 조회, 기기 정보, 퀴즈 시작 및 완료 등 이용 통계를 분석할 수 있어요.</p>
<h2>광고와 쿠키</h2><p>Google 애드센스 등 광고 서비스에서 쿠키와 기기 식별자를 사용할 수 있어요. Google과 협력업체는 이 사이트 또는 다른 웹사이트의 방문 정보를 바탕으로 광고를 제공할 수 있어요. 쿠키는 브라우저 설정에서 삭제하거나 차단할 수 있어요.</p>
<ul><li><a href="https://policies.google.com/technologies/partner-sites?hl=ko">Google 파트너 사이트의 데이터 이용 안내</a></li><li><a href="https://myadcenter.google.com/">Google 내 광고 센터</a></li><li><a href="https://tools.google.com/dlpage/gaoptout?hl=ko">Google 애널리틱스 수집 거부</a></li><li><a href="https://www.cloudflare.com/privacypolicy/">Cloudflare 개인정보 처리방침</a></li></ul>''')
print(f"{domain} – {len(items)} quizzes, {count*10} questions, {len(list(out.glob('*.html')))} public pages")
