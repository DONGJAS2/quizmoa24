const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const dir=path.join(__dirname,process.argv.includes('--preview')?'preview':'../public');
const read=file=>fs.readFileSync(path.join(dir,file),'utf8'),runtime=new vm.Script(read('app.js'));
const home=read('index.html'),slugs=Array.from(home.matchAll(/<article data-key="([^"]+)"/g),m=>m[1]);
let n=0,comparisons=0,played=0;
const el=()=>({textContent:'',dataset:{},value:'',hidden:false,attrs:{},listeners:{},classList:{add(){}},setAttribute(k,v){this.attrs[k]=v},getAttribute(k){return this.attrs[k]||''},addEventListener(k,f){this.listeners[k]=f},querySelector(){return el()},scrollIntoView(){},focus(){},blur(){},closest(){return null}});
function setup(items,selectors={},hash=''){
 const state=new Map(),log={},actions={},location={hash,assign(w){log.goto=w},pathname:'/test',search:''};
 const canonical=items.canonical;
 const history={replaceState(s){this.state=s}};
 const document={getElementById:id=>items[id]||null,querySelectorAll:s=>selectors[s]||[],querySelector:s=>s.startsWith('link')?{href:canonical}:el()};
 const localStorage={getItem:k=>state.get(k),setItem:(k,v)=>state.set(k,v),removeItem:k=>state.delete(k)};
 runtime.runInNewContext({document,window:{scrollTo(){},addEventListener(k,f){actions[k]=f}},navigator:{clipboard:{writeText:s=>{log.link=s}}},history,localStorage,location,setTimeout(){},clearTimeout(){},confirm:()=>true});
 return {actions,state,location,log,history};
}
for(const slug of slugs){
 const raw=read(slug+'.html');const data=raw.match(/id="quiz-data">(.+?)<\/script>/)[1];const quiz=JSON.parse(data);
 const nodes=Object.fromEntries('stage intro related start challenge stop feedback next retry copy share toast random'.split(' ').map(id=>[id,el()]));
 nodes.canonical=raw.match(/rel="canonical" href="([^"]+)"/)[1];nodes['quiz-data']={textContent:data};
 const selectors={};
 Object.defineProperty(nodes.stage,'innerHTML',{set(markup){this.html=markup;selectors['[data-answer]']=Array.from(markup.matchAll(/data-answer="(\d+)"/g),m=>Object.assign(el(),{dataset:{answer:m[1]}}))}});
 const {actions,location,log}=setup(nodes,selectors);
 nodes.random.onclick();assert.notEqual(log.goto,'/'+slug);assert(slugs.includes(log.goto.slice(1)));
 nodes.start.onclick();nodes.stop.onclick();assert(!nodes.intro.hidden&&nodes.stage.hidden);
 for(let hits=0;hits<=10;hits++){
  nodes.start.onclick();
  for(let i=0;i<10;i++){
   const options=selectors['[data-answer]'];
   assert.equal(options.length,quiz.questions[i].options.length);
   assert.deepEqual(options.map(b=>Number(b.dataset.answer)).sort(),Array.from({length:options.length},(_,j)=>j));
   const chosen=options.find(b=>b.dataset.answer===(i<hits?'0':'1'));chosen.onclick();chosen.onclick();
   assert(options.every(b=>b.disabled));
   assert(nodes.feedback.innerHTML.includes(i<hits?'맞았어요':'정답은'));
   nodes.next.onclick();n++;
  }
  assert(nodes.stage.html.includes('<strong>'+hits*10+'점</strong>'));
  assert.equal(nodes.stage.html.includes('틀린 문제 복습하기'),hits!==10);
  assert.equal((nodes.stage.html.match(/내 답 ·/g)||[]).length,10-hits);
  nodes.copy.onclick();assert.equal(log.link,nodes.canonical+'#score='+hits);
  location.hash='#score='+hits;actions.hashchange();assert(nodes.stage.html.includes('친구의 점수'));nodes.challenge.onclick();
  for(let i=0;i<10;i++){selectors['[data-answer]'].find(b=>b.dataset.answer==='0').onclick();nodes.next.onclick()}
  assert(nodes.stage.html.includes('친구는 '+hits*10+'점'));comparisons++;
  nodes.retry.onclick();assert.equal(selectors['[data-answer]'].length,quiz.questions[0].options.length);played++;
 }
}
const nodes=Object.fromEntries('random saved toast more reset heading total empty hint quizzes daytitle today search grid'.split(' ').map(id=>[id,el()]));
const cards=Array.from(home.matchAll(/<article data-key="([^"]+)" data-cat="([^"]+)" data-keywords="([^"]+)".*?<h3>(.+?)<\/h3>/g),m=>({...el(),dataset:{key:m[1],cat:m[2],keywords:m[3]},querySelector(){return {...el(),textContent:m[4]}}}));
const filters=['전체','상식','초성','넌센스','맞춤법','추리'].map(cat=>({...el(),dataset:{catfilter:cat}})),keeps=cards.map(c=>({...el(),dataset:{save:c.dataset.key}}));
const {state,history}=setup(nodes,{'#grid article':cards,'[data-catfilter]':filters,'[data-save]':keeps});
const vis=()=>cards.filter(c=>!c.hidden).length;
assert.equal(vis(),20);assert.equal(Number(nodes.total.textContent),slugs.length);
while(!nodes.more.hidden)nodes.more.onclick();
assert.equal(vis(),slugs.length);
for(const f of filters.slice(1)){
 f.onclick();assert.equal(vis(),cards.filter(c=>c.dataset.cat===f.dataset.catfilter).length);
}
nodes.reset.onclick();assert.equal(vis(),20);nodes.search.value=cards[0].querySelector().textContent;nodes.search.listeners.input();assert(vis()>0);
nodes.search.value='no_match_x88_';nodes.search.listeners.input();assert.equal(vis(),0);assert.equal(nodes.empty.hidden,false);
nodes.reset.onclick();keeps[0].listeners.click();keeps.at(-1).listeners.click();assert.equal(state.size,1);
nodes.saved.onclick();assert.equal(vis(),2);keeps[0].listeners.click();assert.equal(vis(),1);keeps.at(-1).listeners.click();assert.equal(vis(),0);
nodes.reset.onclick();assert.equal(history.state.quizList.limit,20);assert.equal(state.size,0);
console.log('PASS',slugs.length,'quizzes',n,'scored choices',played,'all-score routes',comparisons,'peer score comparisons, favorites, reset, category/search/pagination');
