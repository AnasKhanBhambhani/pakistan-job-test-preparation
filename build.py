#!/usr/bin/env python3
import json, glob, os, html, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'public')

_src = json.load(open(os.path.join(ROOT, 'source-data.json')))
cat = {'bodies': _src['bodies'], 'subjects': _src['subjects']}
qs = {q['id']: q for q in _src['questions']}

assert cat, 'catalog not found'
print('questions extracted:', len(qs))
missing = [i for i in range(1, 4330) if i not in qs]
print('missing ids:', missing[:10], 'count', len(missing))

NAME2CODE = {s['name']: s['code'] for s in cat['subjects']}
# subjectName variants
NAME2CODE.update({'General Knowledge': 'GK', 'Pakistan Studies': 'PS', 'English': 'EN',
                  'Islamiyat': 'IS', 'Everyday Science': 'SC', 'Computer': 'CS',
                  'Urdu': 'UR', 'Maths & Reasoning': 'MA'})

questions = []
for qid in sorted(qs):
    q = qs[qid]
    code = NAME2CODE.get(q.get('subjectName'))
    if not code:
        print('unknown subject', q.get('subjectName')); continue
    # compact: [id, subject, level, text, options, answer, explanation]
    questions.append([q['id'], code, q['level'], q['text'], q['options'], q['answer'], q.get('explanation', '')])

bodies = []
for b in cat['bodies']:
    bodies.append({k: b.get(k) for k in
                   ['id','short','full','route','category','parentId','group','region','blurb','patternName',
                    'patternNote','totalMcqs','durationMin','negativePolicy','negativeNote','hasPastPapers',
                    'pastNote','keywords','yearTag','weightage','subjects','sourceLabel','sourceUrl']})
subjects = [{k: s.get(k) for k in ['code','name','topics','total','easy','medium','hard']} for s in cat['subjects']]

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'assets'))

with open(os.path.join(OUT, 'data.json'), 'w') as f:
    json.dump({'bodies': bodies, 'subjects': subjects, 'totalQuestions': len(questions)}, f, ensure_ascii=False, separators=(',', ':'))
for code in sorted({q[1] for q in questions}):
    for level in ['easy', 'medium', 'hard']:
        with open(os.path.join(OUT, f'questions-{code}-{level}.json'), 'w') as f:
            json.dump([q for q in questions if q[1] == code and q[2] == level], f, ensure_ascii=False, separators=(',', ':'))

CSS = r'''
:root{--bg:#f4f7f4;--card:#fff;--text:#14231a;--muted:#5a6b60;--green:#0b6e3c;--green2:#0a5a31;--border:#a9c2b0;--accent:#e8f4ec;--bad:#b3261e;--good:#0b6e3c}
[data-theme=dark] select,[data-theme=dark] input[type=search]{border-color:#3d5a46}
select:focus,input[type=search]:focus{outline:2px solid var(--green);outline-offset:1px}
[data-theme=dark]{--bg:#0e1511;--card:#17211a;--text:#e8f0ea;--muted:#9db3a5;--green:#2fae66;--green2:#27a05c;--border:#2a3a2f;--accent:#1d2f24;--bad:#ff8a80;--good:#5fd598}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text)}
[dir=rtl] body{font-family:'Noto Nastaliq Urdu',system-ui,sans-serif}
header{position:sticky;top:0;background:var(--card);border-bottom:1px solid var(--border);z-index:10}
.hwrap{max-width:980px;margin:auto;display:flex;align-items:center;gap:10px;padding:10px 16px}
.logo{font-weight:800;color:var(--green);text-decoration:none;font-size:18px;flex:1}
button,.btn{background:var(--green);color:#fff;border:0;border-radius:10px;padding:10px 16px;font-size:15px;cursor:pointer;text-decoration:none;display:inline-block}
button:hover,.btn:hover{background:var(--green2)}
button.ghost{background:var(--accent);color:var(--text);border:1px solid var(--border)}
button:disabled{opacity:.5;cursor:not-allowed}
main{max-width:980px;margin:auto;padding:16px}
.hero{background:linear-gradient(135deg,var(--green),#084d2a);color:#fff;border-radius:16px;padding:26px 22px;margin-bottom:16px}
.hero h1{margin:0 0 8px;font-size:28px}.hero p{margin:0;opacity:.92}
.card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:18px;margin-bottom:16px}
label{display:block;font-weight:600;margin:12px 0 6px}
select,input[type=search]{width:100%;padding:12px;border:2px solid #7fa68c;box-shadow:0 1px 3px rgba(20,35,26,.12);border-radius:10px;background:var(--card);color:var(--text);font-size:16px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:640px){.grid{grid-template-columns:1fr}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.chip{background:var(--accent);border:1px solid var(--border);border-radius:999px;padding:5px 12px;font-size:14px}
.bar{height:10px;background:var(--accent);border-radius:6px;overflow:hidden;flex:1}
.bar>i{display:block;height:100%;background:var(--green)}
.wrow{display:flex;align-items:center;gap:10px;margin:7px 0;font-size:14px}
.wrow span:first-child{width:46%}.wrow b{width:64px;text-align:end}
.muted{color:var(--muted);font-size:14px}
.opt{display:block;width:100%;text-align:start;background:var(--card);color:var(--text);border:1px solid var(--border);margin:8px 0;padding:13px 15px;border-radius:11px;font-size:16px}
.opt.sel{border-color:var(--green);background:var(--accent)}
.opt.correct{border-color:var(--good);background:var(--accent)}
.opt.wrong{border-color:var(--bad)}
.qmeta{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;color:var(--muted);font-size:14px;margin-bottom:8px}
.feedback{border-radius:11px;padding:12px 14px;margin:12px 0;background:var(--accent);border:1px solid var(--border)}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.big{font-size:34px;font-weight:800}
footer{max-width:980px;margin:auto;padding:10px 16px 34px;color:var(--muted);font-size:14px}
footer a{color:var(--green)}
.links{display:flex;flex-wrap:wrap;gap:8px}.links a{color:var(--green)}
.check{display:flex;gap:9px;align-items:center;margin-top:14px;font-weight:600}
.check input{width:19px;height:19px}
.review{border-top:1px solid var(--border);padding:12px 0}
'''

JS = r'''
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
'''

def page_html(title, desc, keywords, route, body=None):
    canonical = 'https://pakistan-job-test-preparation.vercel.app' + (route if route != '/' else '/')
    ld = {'@context': 'https://schema.org', '@type': 'Quiz', 'name': title, 'description': desc, 'url': canonical}
    if body:
        ld['about'] = body['full']
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="keywords" content="{html.escape(keywords)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<link rel="stylesheet" href="/assets/style.css">
<link href="https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>window.__ROUTE__={json.dumps(route)};</script>
</head>
<body>
<header><div class="hwrap"><a class="logo" href="/">Pakistan Job Test Preparation</a>
<button class="ghost" id="themeBtn">🌙 Dark</button><button class="ghost" id="langBtn">اردو</button></div></header>
<main id="app"><p>Loading…</p></main>
<footer>Free MCQ practice for Pakistan government job tests. Pattern can vary by post advertisement; the advertisement is final.
<br><a href="/sitemap">Sitemap</a></footer>
<script src="/assets/app.js"></script>
</body></html>'''

with open(os.path.join(OUT, 'assets', 'style.css'), 'w') as f: f.write(CSS)
with open(os.path.join(OUT, 'assets', 'app.js'), 'w') as f: f.write(JS)

home_title = 'Pakistan Job Test Preparation — PPSC, FPSC, NTS MCQs with Real Paper Pattern'
home_desc = f'Free MCQ practice for PPSC, FPSC, NTS, ASF, NCCIA, FIA, Police and 47 Pakistan government job tests. {len(questions)} MCQs, Easy/Medium/Hard and Past Paper sets with real MCQ count and content weightage.'
with open(os.path.join(OUT, 'index.html'), 'w') as f:
    f.write(page_html(home_title, home_desc, 'PPSC MCQs, FPSC MCQs, NTS test preparation, Pakistan job test, ASF test, NCCIA test, MCQ practice Pakistan', '/'))

routes = ['/']
for b in bodies:
    route = b['route']; routes.append(route)
    title = f"{b['short']} Test Preparation — {b['totalMcqs']} MCQs, Pattern & Weightage"
    desc = f"{b['full']} ({b['short']}) free MCQ practice: {b['totalMcqs']} MCQs in {b['durationMin']} minutes, Easy/Medium/Hard sets split by real content weightage. {b.get('blurb') or ''}"
    d = os.path.join(OUT, route.strip('/'))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(page_html(title, desc, b.get('keywords') or title, route, b))

os.makedirs(os.path.join(OUT, 'sitemap'), exist_ok=True)
with open(os.path.join(OUT, 'sitemap', 'index.html'), 'w') as f:
    f.write(page_html('Sitemap — Pakistan Job Test Preparation', 'All test and job pages.', 'sitemap', '/sitemap'))
routes.append('/sitemap')

base = 'https://pakistan-job-test-preparation.vercel.app'
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for r in routes:
        f.write(f'<url><loc>{base}{r}</loc></url>\n')
    f.write('</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
with open(os.path.join(OUT, 'vercel.json'), 'w') as f:
    json.dump({'cleanUrls': True, 'trailingSlash': False}, f)

total = 0; nfiles = 0
for dp, _, fns in os.walk(OUT):
    for fn in fns:
        total += os.path.getsize(os.path.join(dp, fn)); nfiles += 1
print(f'built: {nfiles} files, {total/1024:.0f} KB, {len(bodies)} bodies, {len(questions)} questions, {len(routes)} routes')
