const $=id=>document.getElementById(id), all=selector=>Array.from(document.querySelectorAll(selector));
const favKey='quizmoa24.saved.1', saveButtons=all('[data-save]');
const quiz=$('quiz-data')?JSON.parse($('quiz-data').textContent):null;
const allowed=slugs.filter(s=>s!==quiz?.slug);
const esc=value=>String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const rand=n=>Math.floor(Math.random()*n);
let timer;
function notify(text){
 clearTimeout(timer);
 $('toast').textContent=text;
 timer=setTimeout(()=>{$('toast').textContent=''},2700);
}
function readFav(){
 try{
  const keys=JSON.parse(localStorage.getItem(favKey));
  return new Set(Array.isArray(keys)?keys.filter(s=>slugs.includes(s)):[]);
 }catch{return new Set()}
}
let favorites=readFav();
let refresh=()=>{};
function showSaved(){
 for(const b of saveButtons){
  const isSaved=favorites.has(b.dataset.save);
  b.setAttribute('aria-pressed',String(isSaved));
  b.setAttribute('aria-label',b.getAttribute('aria-label').replace(/ 저장( 해제)?$/,isSaved?' 저장 해제':' 저장'));
  b.title=isSaved?'저장 해제':'저장하기';
 }
 refresh();
}
for(const b of saveButtons)b.addEventListener('click',()=>{
 const key=b.dataset.save,remove=favorites.has(key);
 if(remove)favorites.delete(key);else favorites.add(key);
 let good=true;
 try{if(favorites.size)localStorage.setItem(favKey,JSON.stringify([...favorites]));else localStorage.removeItem(favKey)}catch{good=false}
 showSaved();
 notify(!good?'이 창에서만 저장 목록을 사용할 수 있어요.':remove?'저장 목록에서 뺐어요.':'저장한 퀴즈에 담았어요.');
 if(b.closest('article')?.hidden)($('empty').hidden?document.querySelector('article:not([hidden]) .keep'):$('reset'))?.focus({preventScroll:true});
});
window.addEventListener('storage',e=>{if(!e.key||e.key===favKey){favorites=readFav();showSaved()}});
window.addEventListener('pageshow',e=>{if(e.persisted){favorites=readFav();showSaved()}});
$('random').onclick=()=>location.assign('/'+allowed[rand(allowed.length)]);
if($('grid')){
 const cards=all('#grid article'), filters=all('[data-catfilter]'),search=$('search');
 const fold=s=>s.normalize('NFC').toLowerCase().replace(/[\s·?!.,·–-]+/g,'');
 const aliases={'상식':'지식 일반 교양','맞춤법':'띄어쓰기 맞춤법 국어 우리말','초성':'초성퀴즈 단어','추리':'두뇌 논리 퍼즐','넌센스':'난센스 유머 아재개그'};
 const keys=cards.map(c=>fold(c.dataset.cat+' '+aliases[c.dataset.cat]+' '+c.querySelector('h3').textContent+' 퀴즈 '+c.dataset.key+' '+c.dataset.keywords));
 const stamp=Math.floor((Date.now()+32400000)/86400000);
 const daily=cards[stamp%cards.length];
 $('daytitle').textContent=daily.querySelector('h3').textContent;
 $('today').href='/'+daily.dataset.key;
 const prev=history.state?.quizList;
 let active=filters.some(b=>b.dataset.catfilter===prev?.category)?prev.category:'전체';
 let mine=!!prev?.mine,limit=Math.min(cards.length,Math.max(20,Number(prev?.limit)||20));
 search.value=typeof prev?.query==='string'?prev.query:'';
 function remember(){
  try{history.replaceState({...history.state,quizList:{category:active,mine,limit,query:search.value}},'')}catch{}
 }
 refresh=()=>{
  const terms=search.value.trim().split(/\s+/).map(fold).filter(Boolean);
  let total=0;
  cards.forEach((c,i)=>{
   const allowed=(!mine||favorites.has(c.dataset.key))&&(active==='전체'||active===c.dataset.cat)&&terms.every(word=>keys[i].includes(word));
   if(allowed)total++;
   c.hidden=!allowed||total>limit;
  });
  filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.catfilter===active)));
  $('saved').setAttribute('aria-pressed',String(mine));
  $('heading').textContent=mine?'저장한 퀴즈':terms.length?'검색 결과':active+' 퀴즈';
  $('total').textContent=String(total);
  $('empty').hidden=total>0;
  $('hint').textContent=mine&&!favorites.size?'아직 저장한 퀴즈가 없어요. 카드의 북마크를 눌러 보세요.':'일치하는 퀴즈가 없어요. 검색어나 분류를 바꿔 보세요.';
  $('more').hidden=total<=limit;
  $('more').textContent='퀴즈 더 보기 ('+Math.min(total,limit)+' / '+total+')';
  remember();
 };
 function reset(){mine=false;active='전체';limit=20;search.value='';refresh()}
 filters.forEach(b=>b.onclick=()=>{active=b.dataset.catfilter;limit=20;refresh()});
 $('saved').onclick=()=>{mine=!mine;active='전체';limit=20;search.value='';refresh();$('quizzes').scrollIntoView({block:'start'})};
 $('more').onclick=()=>{
  const last=limit;
  limit+=20;
  refresh();
  const first=cards.filter(c=>!c.hidden)[last];
  if(first){first.querySelector('a').focus({preventScroll:true});first.scrollIntoView({block:'start'})}
 };
 $('reset').onclick=()=>{reset();filters[0].focus()};
 search.addEventListener('input',()=>{limit=20;refresh()});
 search.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();search.blur();$('quizzes').scrollIntoView({block:'start'})}});
 window.addEventListener('pageshow',()=>refresh());
}
showSaved();
if(!quiz)return;
const {slug,title,questions}=quiz, stage=$('stage'), intro=$('intro'),related=$('related');
const base=document.querySelector('link[rel="canonical"]').href;
let current=0,answers=[],score=null,peer=null;
function track(event){
 if(typeof window.gtag==='function')window.gtag('event',event,{quiz_id:slug,page_location:base});
}
function show(html,more=false){
 intro.hidden=true;stage.hidden=false;related.hidden=!more;
 stage.innerHTML='<section class="panel game">'+html+'</section>';
 window.scrollTo(0,0);
 const heading=stage.querySelector('h1');
 heading.tabIndex=-1;heading.focus({preventScroll:true});
}
function showIntro(){
 stage.hidden=true;stage.innerHTML='';intro.hidden=false;related.hidden=false;
 current=0;answers=[];score=null;peer=null;window.scrollTo(0,0);
}
function clearHash(){
 if(location.hash)history.replaceState(history.state,'',location.pathname+location.search);
}
function start(compare=null){
 clearHash();peer=compare;current=0;answers=[];score=null;
 track('quiz_start');ask();
}
$('start').onclick=()=>start();
function ask(){
 const q=questions[current];
 const order=q.options.map((_,i)=>i);
 for(let i=order.length-1;i>0;i--){const j=rand(i+1);[order[i],order[j]]=[order[j],order[i]]}
 const choices=order.map((key,i)=>'<button class="option" data-answer="'+key+'"><b>'+String.fromCharCode(65+i)+'</b><span>'+esc(q.options[key])+'</span><em></em></button>').join('');
 show('<div class="progressline"><span>'+esc(title)+'</span><strong>'+String(current+1).padStart(2,'0')+' / 10</strong></div><div class="track"><i style="width:'+(current+1)*10+'%"></i></div><h1>'+esc(q.q)+'</h1><div class="answers">'+choices+'</div><div id="feedback"></div><button id="stop" class="plain">퀴즈 그만두기</button>');
 $('stop').onclick=()=>{if((!current&&!answers.length)||confirm('지금까지의 답안을 지우고 처음으로 돌아갈까요?'))showIntro()};
 const picks=all('[data-answer]');
 let done=false;
 picks.forEach(b=>b.onclick=()=>{
  if(done)return;
  done=true;
  const key=Number(b.dataset.answer);
  answers.push(key);
  for(const pick of picks){
   pick.disabled=true;
   const correct=pick.dataset.answer==='0';
   if(correct||pick===b){
    pick.classList.add(correct?'correct':'wrong');
    pick.querySelector('em').textContent=correct?'정답':'내 답';
   }
  }
  const fb=$('feedback'),next=current===9?'결과 보기':'다음 문제';
  fb.innerHTML='<div class="reason '+(key===0?'hit':'miss')+'"><h2 tabindex="-1">'+(key===0?'맞았어요!':'정답은 ‘'+esc(q.options[0])+'’!')+'</h2><p>'+esc(q.explanation)+'</p></div><button id="next" class="primary">'+next+' '+icons.arrow+'</button>';
  fb.querySelector('h2').focus({preventScroll:true});
  fb.scrollIntoView({block:'nearest'});
  $('next').onclick=function(){this.disabled=true;if(++current<10)ask();else{score=answers.filter(k=>k===0).length;track('quiz_complete');result(score,false)}};
 });
}
function review(){
 const rows=answers.map((key,i)=>{
  if(key===0)return '';
  const q=questions[i];
  return '<article><h3>'+(i+1)+'. '+esc(q.q)+'</h3><p>내 답 · '+esc(q.options[key])+'</p><b>정답 · '+esc(q.options[0])+'</b><p>'+esc(q.explanation)+'</p></article>';
 }).join('');
 return rows?'<details class="review"><summary>틀린 문제 복습하기 ('+(10-score)+')</summary>'+rows+'</details>':'';
}
async function copy(link){
 try{await navigator.clipboard.writeText(link);notify('점수 링크를 복사했어요.')}catch{window.prompt('아래 점수 링크를 복사해 주세요.',link)}
}
function result(n,shared){
 const link=base+'#score='+n;
 const caption=shared?'친구의 점수':n===10?'완벽해요!':n>=8?'아주 잘했어요!':n>=5?'절반 이상 맞혔어요!':'한 번 더 도전해 봐요!';
 const challenge=peer===null?'':'<p class="peer">친구는 '+peer*10+'점 · '+(n===peer?'동점이에요!':n>peer?(n-peer)*10+'점 앞섰어요!':(peer-n)*10+'점 차이예요.')+'</p>';
 const actions=shared?'<button id="challenge" class="primary">나도 도전하기 '+icons.arrow+'</button>':'<div class="sharebox"><button id="share" class="primary">'+icons.share+' 점수 공유하기</button><button id="copy" class="outline">'+icons.link+' 링크 복사</button></div>'+review()+'<button id="retry" class="plain">'+icons.again+' 다시 풀기</button>';
 show('<div class="result"><p class="quizname">'+esc(title)+'</p><h1>'+caption+'</h1><div class="score" style="--score:'+n*10+'%"><strong>'+n*10+'점</strong></div><p>10문제 중 '+n+'문제 정답</p>'+challenge+actions+'<a class="plain" href="/#quizzes">전체 퀴즈 보기</a></div>',true);
 if(shared){$('challenge').onclick=()=>start(n);return}
 $('retry').onclick=()=>start(peer);
 $('copy').onclick=()=>copy(link);
 $('share').onclick=async()=>{
  if(navigator.share){
   try{await navigator.share({title:title+' · 퀴즈모아24',text:title+'에서 '+n*10+'점! 같이 풀어 보자.',url:link});return}
   catch(e){if(e.name==='AbortError')return}
  }
  await copy(link);
 };
}
function route(){
 const m=/^#score=(10|[0-9])$/.exec(location.hash);
 if(m)result(Number(m[1]),true);
 else if(!location.hash)showIntro();
}
window.addEventListener('hashchange',route);
if(location.hash)route();
