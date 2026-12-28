
const $=s=>document.querySelector(s);
let DATA=null,QS=null,state={body:null,quiz:null,idx:0,answers:{},mode:'practice',neg:false,timer:null,left:0,started:0};
const UR={home:'ہوم',title:'پاکستان جاب ٹیسٹ تیاری',tag:'PPSC، FPSC، NTS اور مشہور سرکاری نوکریوں کے ٹیسٹ کی مفت MCQ مشق — اصل پیپر جتنی تعداد اور ویٹیج کے ساتھ۔',
step1:'1) مرکزی ٹیسٹ چنیں',step2:'2) اس کے تحت جاب ٹیسٹ چنیں',step3:'3) لیول چنیں',step4:'4) سیٹ اور موڈ چنیں',
easy:'آسان (Easy)',medium:'درمیانہ (Medium)',hard:'مشکل (Hard)',past:'پاسٹ پیپرز',set:'سیٹ',practice:'مشق موڈ',exam:'امتحان موڈ',
start:'مشق شروع کریں',mcqs:'MCQs',minutes:'منٹ',neg:'منفی مارکنگ',negYes:'ہر غلط جواب پر −0.25',negNo:'نہیں ہے — ہر سوال حل کریں',
weightage:'مضمون وار ویٹیج',pattern:'پیپر پیٹرن',next:'اگلا سوال',prev:'پچھلا',submit:'ٹیسٹ جمع کریں',question:'سوال',
correct:'درست جواب',wrong:'غلط جواب',result:'نتیجہ',score:'نمبر',skipped:'چھوڑے گئے',again:'دوبارہ کوشش',back:'واپس',
bookmark:'محفوظ کریں',bookmarked:'محفوظ شدہ',progress:'میری پیش رفت',attempts:'دیے گئے ٹیسٹ',best:'بہترین فیصد',
note:'نوٹ: ہر پوسٹ کا پیٹرن اشتہار کے مطابق تھوڑا بدل سکتا ہے، اشتہار ہی حتمی ہے۔',allTests:'تمام ٹیسٹ',
search:'MCQ تلاش کریں…',daily:'روز کی مشق',timeLeft:'باقی وقت',explanation:'وضاحت',yourAns:'آپ کا جواب',rightAns:'صحیح جواب'};
const EN={home:'Home',title:'Pakistan Job Test Preparation',tag:'Free MCQ practice for PPSC, FPSC, NTS and famous government job tests — with the real paper MCQ count and content weightage.',
step1:'1) Choose main test',step2:'2) Choose job test under it',step3:'3) Choose level',step4:'4) Choose set and mode',
easy:'Easy',medium:'Medium',hard:'Hard',past:'Past Papers',set:'Set',practice:'Practice Mode',exam:'Exam Mode',
start:'Start Practice',mcqs:'MCQs',minutes:'minutes',neg:'Negative marking',negYes:'−0.25 per wrong answer',negNo:'None — attempt every question',
weightage:'Subject-wise weightage',pattern:'Paper pattern',next:'Next',prev:'Previous',submit:'Submit Test',question:'Question',
correct:'Correct',wrong:'Wrong',result:'Result',score:'Score',skipped:'Skipped',again:'Try Again',back:'Back',
bookmark:'Bookmark',bookmarked:'Bookmarked',progress:'My Progress',attempts:'Tests attempted',best:'Best %',
note:'Note: the pattern can vary slightly by post advertisement; the advertisement is final.',allTests:'All Tests',
search:'Search MCQs…',daily:'Daily Practice',timeLeft:'Time left',explanation:'Explanation',yourAns:'Your answer',rightAns:'Correct answer'};
let lang=localStorage.getItem('lang')||'en';
const t=k=>(lang==='ur'?UR:EN)[k]||k;
function applyPrefs(){
  document.documentElement.dataset.theme=localStorage.getItem('theme')||'light';
  document.documentElement.lang=lang==='ur'?'ur':'en';
  document.documentElement.dir=lang==='ur'?'rtl':'ltr';
  $('#themeBtn').textContent=(localStorage.getItem('theme')==='dark')?'☀ Light':'🌙 Dark';
  $('#langBtn').textContent=lang==='ur'?'English':'اردو';
}
function esc(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
async function load(){
  if(!DATA){DATA=await(await fetch('/data.json')).json();}
  if(!QS){const codes=['PS','IS','EN','MA','GK','SC','CS','UR']; const lv=['easy','medium','hard']; const parts=await Promise.all(codes.flatMap(c=>lv.map(l=>fetch('/questions-'+c+'-'+l+'.json').then(r=>r.json())))); QS=parts.flat();}
}
function bodies(){return DATA.bodies}
function mainBodies(){return bodies().filter(b=>b.category==='main')}
function subs(id){return bodies().filter(b=>b.parentId===id)}
function byRoute(r){return bodies().find(b=>b.route===r)}
function byId(id){return bodies().find(b=>b.id===id)}
function pool(subject,level){
  let p=QS.filter(q=>q[1]===subject&&(level==='past'||q[2]===level));
  if(level==='past')p=p.filter(q=>q[2]!=='easy'||true);
  return p.sort((a,b)=>a[0]-b[0]);
}
function pick(subject,level,count,setNo){
  const p=pool(subject,level); if(!p.length)return[];
  const third=Math.ceil(p.length/3); let start=((setNo-1)*third)%p.length; const out=[];
  for(let i=0;i<count;i++)out.push(p[(start+i)%p.length]);
  return out;
}
function buildQuiz(body,level,setNo){
  // aggregate weightage by subject (some bodies list a subject twice)
  const agg={}; body.weightage.forEach(w=>{agg[w.subject]=(agg[w.subject]||0)+w.count});
  let qs=[]; Object.entries(agg).forEach(([s,c])=>{qs=qs.concat(pick(s,level,c,setNo))});
  return qs;
}
function negCheckbox(body){
  if(body.negativePolicy==='no')return `<p class="muted">${t('neg')}: ${t('negNo')}</p>`;
  const checked=body.negativePolicy==='yes'?'checked':'';
  const label=body.negativePolicy==='varies'
    ?(lang==='ur'?'منفی مارکنگ صرف تب آن کریں جب آپ کے اشتہار میں لکھا ہو':'Negative marking — turn on only if your advertisement says so')
    :`${t('neg')} (−0.25)`;
  return `<label class="check"><input type="checkbox" id="neg" ${checked}> ${label}</label>`;
}
function bodyInfo(b){
  const w=b.weightage.map(x=>`<div class="wrow"><span>${esc(x.label)}</span><div class="bar"><i style="width:${x.percent}%"></i></div><b>${x.count} (${x.percent}%)</b></div>`).join('');
  return `<h2>${esc(b.short)} — ${esc(b.full)}</h2><p>${esc(b.blurb||'')}</p>
  <div class="chips"><span class="chip">${b.totalMcqs} ${t('mcqs')}</span><span class="chip">${b.durationMin} ${t('minutes')}</span>
  <span class="chip">${t('neg')}: ${b.negativePolicy==='yes'?'−0.25':b.negativePolicy==='varies'?(lang==='ur'?'اشتہار کے مطابق':'As per advertisement'):(lang==='ur'?'نہیں ہے':'None')}</span>
  ${b.yearTag?`<span class="chip">${esc(b.yearTag)}</span>`:''}</div>
  <h3>${t('pattern')}: ${esc(b.patternName||'')}</h3><p>${esc(b.patternNote||'')}</p>
  ${b.negativeNote?`<p class="muted">${esc(b.negativeNote)}</p>`:''}
  ${!b.hasPastPapers&&b.pastNote?`<p class="muted">${esc(b.pastNote)}</p>`:''}
  <h3>${t('weightage')}</h3>${w}<p class="muted">${t('note')}</p>`;
}
function renderHome(preselect){
  clearInterval(state.timer);
  const mains=mainBodies();
  let selMain=preselect?(preselect.parentId||preselect.id):mains[0].id;
  $('#app').innerHTML=`
  <section class="hero"><h1>${t('title')}</h1><p>${t('tag')}</p></section>
  <section class="card">
    <label>${t('step1')}</label>
    <select id="mainSel">${mains.map(b=>`<option value="${b.id}" ${b.id===selMain?'selected':''}>${esc(b.short)} — ${esc(b.full)}</option>`).join('')}</select>
    <div id="subWrap"></div>
    <div id="info"></div>
    <div class="grid">
      <div><label>${t('step3')}</label><select id="levelSel"></select></div>
      <div><label>${t('step4')}</label><div class="grid">
        <select id="setSel"><option value="1">${t('set')} 1</option><option value="2">${t('set')} 2</option><option value="3">${t('set')} 3</option></select>
        <select id="modeSel"><option value="practice">${t('practice')}</option><option value="exam">${t('exam')}</option></select>
      </div></div>
    </div>
    <div id="negWrap"></div>
    <div class="row"><button id="startBtn" style="flex:1;padding:14px"></button></div>
  </section>
  <section class="card"><h2>${t('progress')}</h2><div id="prog"></div>
    <label>${t('search')}</label><input type="search" id="searchBox" placeholder="${t('search')}"><div id="searchOut"></div></section>
  <section class="card"><h2>${t('allTests')}</h2><div class="links">
    ${bodies().map(b=>`<a href="${b.route}">${esc(b.short)}</a>`).join(' · ')}
  </div></section>`;
  const prog=JSON.parse(localStorage.getItem('progress')||'[]');
  const best=prog.length?Math.max(...prog.map(p=>p.percent)):0;
  $('#prog').innerHTML=`<div class="chips"><span class="chip">${t('attempts')}: ${prog.length}</span><span class="chip">${t('best')}: ${best.toFixed(1)}%</span><span class="chip">Bookmarks: ${(JSON.parse(localStorage.getItem('bookmarks')||'[]')).length}</span></div>`;
  function currentBody(){
    const sub=$('#subSel'); return sub&&sub.value?byId(sub.value):byId($('#mainSel').value);
  }
  function refresh(){
    const main=byId($('#mainSel').value); const ss=subs(main.id);
    $('#subWrap').innerHTML=ss.length?`<label>${t('step2')}</label><select id="subSel">
      <option value="">${esc(main.short)} (${lang==='ur'?'مرکزی ٹیسٹ':'main test'})</option>
      ${ss.map(b=>`<option value="${b.id}" ${preselect&&b.id===preselect.id?'selected':''}>${esc(b.short)}</option>`).join('')}</select>`:'';
    const sub=$('#subSel'); if(sub)sub.onchange=refreshInfo;
    refreshInfo();
  }
  function refreshInfo(){
    const b=currentBody(); state.body=b;
    $('#info').innerHTML=bodyInfo(b);
    const lv=$('#levelSel'); const cur=lv.value||'easy';
    lv.innerHTML=['easy','medium','hard'].concat(b.hasPastPapers?['past']:[])
      .map(l=>`<option value="${l}" ${l===cur?'selected':''}>${t(l)}</option>`).join('');
    $('#negWrap').innerHTML=negCheckbox(b);
    updStart();
  }
  function updStart(){
    const b=state.body;
    $('#startBtn').textContent=`${t('start')} — ${b.short} ${t($('#levelSel').value)} ${t('set')} ${$('#setSel').value} (${b.totalMcqs} ${t('mcqs')})`;
  }
  $('#mainSel').onchange=()=>{preselect=null;refresh()};
  ['levelSel','setSel','modeSel'].forEach(id=>$('#'+id).onchange=updStart);
  $('#startBtn').onclick=async()=>{
    await load();
    const b=state.body, level=$('#levelSel').value, setNo=+$('#setSel').value;
    state.mode=$('#modeSel').value;
    state.neg=b.negativePolicy==='no'?false:($('#neg')?$('#neg').checked:false);
    state.quiz=buildQuiz(b,level,setNo); state.idx=0; state.answers={};
    state.level=level; state.setNo=setNo; state.started=Date.now();
    state.left=b.durationMin*60;
    renderQuiz();
    clearInterval(state.timer);
    state.timer=setInterval(()=>{state.left--; const el=$('#timer'); if(el)el.textContent=fmtTime(state.left);
      if(state.left<=0){clearInterval(state.timer); submitQuiz();}},1000);
  };
  $('#searchBox').oninput=async e=>{
    const q=e.target.value.trim().toLowerCase(); const out=$('#searchOut');
    if(q.length<3){out.innerHTML='';return}
    await load();
    const hits=QS.filter(x=>(x[3]+' '+x[4].join(' ')).toLowerCase().includes(q)).slice(0,10);
    out.innerHTML=hits.map(x=>`<div class="review" dir="ltr"><b>${esc(x[3])}</b><br><span class="muted">${t('rightAns')}: ${esc(x[4][x[5]])}</span></div>`).join('')||'<p class="muted">—</p>';
  };
  refresh();
}
function fmtTime(s){s=Math.max(0,s);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')}
function renderQuiz(){
  const q=state.quiz[state.idx]; const b=state.body;
  const ans=state.answers[q[0]];
  const showFb=state.mode==='practice'&&ans!==undefined;
  const bm=(JSON.parse(localStorage.getItem('bookmarks')||'[]')).includes(q[0]);
  $('#app').innerHTML=`<section class="card">
    <div class="qmeta"><span>${esc(b.short)} · ${t(state.level)} · ${t('set')} ${state.setNo}</span>
    <span>${t('question')} ${state.idx+1} / ${state.quiz.length}</span>
    <span>${t('timeLeft')}: <b id="timer">${fmtTime(state.left)}</b></span></div>
    <div dir="ltr"><h2 style="font-size:20px">${esc(q[3])}</h2>
    ${q[4].map((o,i)=>`<button class="opt ${ans===i?'sel':''} ${showFb&&i===q[5]?'correct':''} ${showFb&&ans===i&&i!==q[5]?'wrong':''}" data-i="${i}">${'ABCD'[i]}. ${esc(o)}</button>`).join('')}
    ${showFb?`<div class="feedback"><b>${ans===q[5]?t('correct'):t('wrong')}</b> — ${esc(q[6])}</div>`:''}
    </div>
    <div class="row">
      <button class="ghost" id="prevBtn" ${state.idx===0?'disabled':''}>${t('prev')}</button>
      <button class="ghost" id="bmBtn">${bm?t('bookmarked'):t('bookmark')}</button>
      ${state.idx<state.quiz.length-1?`<button id="nextBtn">${t('next')}</button>`:`<button id="submitBtn">${t('submit')}</button>`}
      ${state.idx<state.quiz.length-1?`<button class="ghost" id="submitBtn2">${t('submit')}</button>`:''}
    </div></section>`;
  document.querySelectorAll('.opt').forEach(el=>el.onclick=()=>{state.answers[q[0]]=+el.dataset.i; renderQuiz();});
  const pv=$('#prevBtn'); if(pv)pv.onclick=()=>{state.idx--;renderQuiz()};
  const nx=$('#nextBtn'); if(nx)nx.onclick=()=>{state.idx++;renderQuiz()};
  const sb=$('#submitBtn')||$('#submitBtn2'); if(sb)sb.onclick=()=>{if(confirm(t('submit')+'?'))submitQuiz()};
  $('#bmBtn').onclick=()=>{
    let bm=JSON.parse(localStorage.getItem('bookmarks')||'[]');
    bm=bm.includes(q[0])?bm.filter(x=>x!==q[0]):bm.concat(q[0]);
    localStorage.setItem('bookmarks',JSON.stringify(bm)); renderQuiz();
  };
  window.scrollTo(0,0);
}
function submitQuiz(){
  clearInterval(state.timer);
  const b=state.body; let correct=0,wrong=0,skipped=0;
  state.quiz.forEach(q=>{const a=state.answers[q[0]];
    if(a===undefined)skipped++; else if(a===q[5])correct++; else wrong++;});
  const score=correct-(state.neg?wrong*0.25:0);
  const percent=state.quiz.length?Math.max(0,score)/state.quiz.length*100:0;
  const prog=JSON.parse(localStorage.getItem('progress')||'[]');
  prog.push({body:b.id,level:state.level,setNo:state.setNo,correct,wrong,skipped,score,percent,at:new Date().toISOString()});
  localStorage.setItem('progress',JSON.stringify(prog));
  $('#app').innerHTML=`<section class="card"><h2>${t('result')} — ${esc(b.short)}</h2>
    <div class="big">${score.toFixed(2)} / ${state.quiz.length}</div>
    <div class="chips"><span class="chip">${t('correct')}: ${correct}</span><span class="chip">${t('wrong')}: ${wrong}</span>
    <span class="chip">${t('skipped')}: ${skipped}</span><span class="chip">${percent.toFixed(1)}%</span>
    ${state.neg?`<span class="chip">${t('neg')}: −${(wrong*0.25).toFixed(2)}</span>`:''}</div>
    <div class="row"><button onclick="location.href='${b.route}'">${t('again')}</button>
    <button class="ghost" onclick="location.href='/'">${t('home')}</button></div>
    <h3>${t('explanation')}</h3>
    ${state.quiz.map((q,i)=>{const a=state.answers[q[0]];return `<div class="review" dir="ltr">
      <b>${i+1}. ${esc(q[3])}</b><br>
      <span class="muted">${t('yourAns')}: ${a===undefined?'—':esc(q[4][a])} · ${t('rightAns')}: ${esc(q[4][q[5]])}</span>
      <br>${esc(q[6])}</div>`}).join('')}
  </section>`;
  window.scrollTo(0,0);
}
async function init(){
  applyPrefs();
  $('#themeBtn').onclick=()=>{localStorage.setItem('theme',localStorage.getItem('theme')==='dark'?'light':'dark');applyPrefs()};
  $('#langBtn').onclick=()=>{lang=lang==='ur'?'en':'ur';localStorage.setItem('lang',lang);applyPrefs();initRoute()};
  await load(); initRoute();
}
function initRoute(){
  const route=window.__ROUTE__||location.pathname.replace(/\/$/,'')||'/';
  if(route==='/sitemap'){
    $('#app').innerHTML=`<section class="card"><h1>Sitemap</h1><div class="links">
      <a href="/">${t('home')}</a>${bodies().map(b=>`<a href="${b.route}">${esc(b.short)} — ${esc(b.full)}</a>`).join('')}
      </div></section>`; return;
  }
  renderHome(byRoute(route));
}
init();
