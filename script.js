// Main script for CDCFIB Practice Portal
// LocalStorage keys
const KEY_NAME = 'cdcfib_username';
const KEY_CATEGORY = 'cdcfib_category';
const KEY_ANSWERS = 'cdcfib_answers';
const KEY_RESULT = 'cdcfib_result';

// Shared helper
function qs(sel){return document.querySelector(sel)}

// ---------- Login Page ----------
function initLogin(){
  const form = qs('#loginForm');
  if(!form) return;
  form.addEventListener('submit', e=>{
    e.preventDefault();
    const name = qs('#username').value.trim();
    if(!name) return alert('Please enter your name');
    localStorage.setItem(KEY_NAME, name);
    // clear any previous exam data
    localStorage.removeItem(KEY_ANSWERS);
    localStorage.removeItem(KEY_RESULT);
    window.location.href = 'index.html';
  });
}

// Common initialization for header actions used cross-pages
function initCommon(){
  // brand click handled by anchor; bind logout if present
  const logout = qs('#logoutBtn');
  if(logout){
    logout.addEventListener('click', ()=>{
      if(confirm('Log out and clear session data?')){
        localStorage.removeItem(KEY_NAME);
        localStorage.removeItem(KEY_CATEGORY);
        localStorage.removeItem(KEY_ANSWERS);
        localStorage.removeItem(KEY_RESULT);
        localStorage.removeItem('cdcfib_qindex');
        localStorage.removeItem('cdcfib_timer');
        window.location.href = 'login.html';
      }
    });
  }
}

// ---------- Index Page (Category selection) ----------
function initIndex(){
  const greet = qs('#greeting');
  const welcome = qs('#welcome');
  const name = localStorage.getItem(KEY_NAME);
  if(!name){
    // if no name, redirect to login
    window.location.href = 'login.html';
    return;
  }
  if(greet) greet.textContent = name;
  if(welcome) welcome.textContent = `Welcome, ${name}`;

  document.querySelectorAll('.card[data-cat]').forEach(btn=>{
    btn.addEventListener('click', ()=>{
      const cat = btn.dataset.cat;
      localStorage.setItem(KEY_CATEGORY, cat);
      // clear prior answers
      localStorage.removeItem(KEY_ANSWERS);
      localStorage.removeItem(KEY_RESULT);
      window.location.href = 'exam.html';
    });
  });
  
  // also show simple greeting in topbar if available
  const topGreet = qs('.topbar #greeting');
  if(topGreet) topGreet.textContent = name;
}

// ---------- Exam Page ----------
let currentIndex = 0;
let currentQuestions = [];
let answers = []; // store selected option values (strings)
let timerInterval = null;
let remainingSeconds = 60 * 60; // 60 minutes default

function initExam(){
  const qbox = qs('#questionBox');
  if(!qbox) return;

  // Validate session first
  const name = localStorage.getItem(KEY_NAME);
  const cat = localStorage.getItem(KEY_CATEGORY);
  if(!name || !cat){ 
    alert('Session expired or invalid. Please log in again.');
    window.location.href = 'login.html'; 
    return; 
  }

  // Set user info
  qs('#userNameTop').textContent = name;
  const catNameEl = qs('#categoryName');
  const catLabel = {
    nscdc: 'Civil Defence (NSCDC)', immigration: 'Immigration', correctional: 'Correctional',
    correctional_part1: 'Correctional (Part 1)', correctional_part2: 'Correctional (Part 2)',
    fireService: 'Fire Service'
  }[cat] || cat;
  if(catNameEl) catNameEl.textContent = `• ${catLabel}`;

  // Validate and load questions
  if(typeof questions === 'undefined'){
    alert('Error: Question data not loaded. Please refresh the page.');
    return;
  }
  
  // Get questions for selected category
  currentQuestions = questions[cat] || [];
  if(!currentQuestions.length){
    qbox.innerHTML = '<p>No questions found for category: ' + cat + '</p>';
    return;
  }

  // Reset/restore exam state
  localStorage.removeItem('cdcfib_timer'); // Fresh timer for new attempts

  // Load or initialize answers
  try {
    const saved = JSON.parse(localStorage.getItem(KEY_ANSWERS) || 'null');
    if(Array.isArray(saved) && saved.length === currentQuestions.length){
      answers = saved;
    } else {
      answers = new Array(currentQuestions.length).fill(null);
      localStorage.setItem(KEY_ANSWERS, JSON.stringify(answers));
    }
  } catch(e) {
    // Reset on any parse error
    answers = new Array(currentQuestions.length).fill(null);
    localStorage.setItem(KEY_ANSWERS, JSON.stringify(answers));
  }

  // restore current index if stored
  const storedIndex = parseInt(localStorage.getItem('cdcfib_qindex')||'0',10);
  currentIndex = isNaN(storedIndex)?0:storedIndex;

  renderQuestion();

  qs('#nextBtn').addEventListener('click', ()=>{ saveAnswer(); currentIndex=Math.min(currentQuestions.length-1,currentIndex+1); renderQuestion(); });
  qs('#prevBtn').addEventListener('click', ()=>{ saveAnswer(); currentIndex=Math.max(0,currentIndex-1); renderQuestion(); });
  qs('#submitBtn').addEventListener('click', ()=>{ if(confirm('Submit your answers for scoring?')) submitExam(); });

  // Timer: start from remainingSeconds if stored
  const storedRemaining = parseInt(localStorage.getItem('cdcfib_timer')||'',10);
  if(!isNaN(storedRemaining) && storedRemaining>0){ remainingSeconds = storedRemaining; }
  updateTimerDisplay();
  timerInterval = setInterval(()=>{
    remainingSeconds--; localStorage.setItem('cdcfib_timer', String(remainingSeconds));
    if(remainingSeconds<=0){ clearInterval(timerInterval); autoSubmit(); }
    updateTimerDisplay();
  },1000);
}

function updateTimerDisplay(){
  const el = qs('#timer');
  if(!el) return;
  el.textContent = formatTime(remainingSeconds);
}

function formatTime(sec){
  if(sec<0) sec=0;
  const m = Math.floor(sec/60); const s= sec%60;
  return `${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;
}

function renderQuestion(){
  const qbox = qs('#questionBox');
  const q = currentQuestions[currentIndex];
  if(!q){ qbox.innerHTML='<p>Question not found.</p>'; return; }

  let html = `<div class="question-num">Question ${currentIndex+1} of ${currentQuestions.length}</div>`;
  html += `<div class="question-text"><strong>${q.question}</strong></div>`;
  html += '<div class="options">';
  q.options.forEach((opt, idx)=>{
    const id = `opt_${currentIndex}_${idx}`;
    const checked = answers[currentIndex]===opt ? 'checked' : '';
    html += `<label class="option"><input type="radio" name="option" value="${escapeHtml(opt)}" ${checked} /> <span>${escapeHtml(opt)}</span></label>`;
  });
  html += '</div>';
  // progress bar
  const pct = Math.round(((currentIndex)/currentQuestions.length)*100);
  html += `<div style="margin-top:0.8rem"><div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div><div style="font-size:0.85rem;margin-top:0.35rem;color:var(--muted)">Progress: ${currentIndex+1}/${currentQuestions.length}</div></div>`;
  qbox.innerHTML = html;

  // enable/disable prev/next
  qs('#prevBtn').disabled = (currentIndex===0);
  qs('#nextBtn').disabled = (currentIndex===currentQuestions.length-1);

  // attach change listener
  qbox.querySelectorAll('input[name="option"]').forEach(inp=>{
    inp.addEventListener('change', ()=>{ answers[currentIndex]=inp.value; localStorage.setItem(KEY_ANSWERS, JSON.stringify(answers)); });
  });

  // store index
  localStorage.setItem('cdcfib_qindex', String(currentIndex));

  // update topbar progress text if exists
  const progressText = qs('#progressText');
  if(progressText) progressText.textContent = `${currentIndex+1}/${currentQuestions.length}`;
}

function saveAnswer(){
  const qbox = qs('#questionBox');
  if(!qbox) return;
  
  // Get selected answer if any
  const sel = qbox.querySelector('input[name="option"]:checked');
  const newAnswer = sel ? sel.value : null;
  
  // Only update if changed
  if(answers[currentIndex] !== newAnswer){
    answers[currentIndex] = newAnswer;
    try {
      localStorage.setItem(KEY_ANSWERS, JSON.stringify(answers));
    } catch(e) {
      console.error('Failed to save answer:', e);
      alert('Warning: Failed to save your answer. Please check your browser storage settings.');
    }
  }
}

function autoSubmit(){
  alert('Time is up — your answers will be submitted automatically.');
  submitExam();
}

function submitExam(){
  saveAnswer();
  clearInterval(timerInterval);
  localStorage.removeItem('cdcfib_timer');

  // grading
  const cat = localStorage.getItem(KEY_CATEGORY);
  const qset = (questions && questions[cat])?questions[cat]:[];
  const total = qset.length;
  let correct = 0; const wrongList = [];
  for(let i=0;i<qset.length;i++){
    const user = answers[i]; const correctAns = qset[i].correct;
    if(user && user === correctAns) correct++; else wrongList.push({index:i, question:qset[i].question, correct:correctAns, yourAnswer:user});
  }

  const percent = total?Math.round((correct/total)*100):0;
  const result = {total,correct,incorrect: total-correct,percent, wrongList, category:cat, answers:answers};
  localStorage.setItem(KEY_RESULT, JSON.stringify(result));
  // redirect to result
  window.location.href = 'result.html';
}

function escapeHtml(s){ return (s+'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

// ---------- Result Page ----------
function initResult(){
  const resEl = qs('#summary');
  const congrats = qs('#congrats');
  const failedList = qs('#failedList');
  const name = localStorage.getItem(KEY_NAME) || '';
  const result = JSON.parse(localStorage.getItem(KEY_RESULT) || 'null');
  if(!result){ window.location.href='index.html'; return; }

  congrats.textContent = `🎉 Congratulations, ${name}!`;
  resEl.innerHTML = `<div class="summary">You scored ${result.correct}/${result.total} (${result.percent}%) — ${result.correct} correct, ${result.incorrect} incorrect.</div>`;

  if(result.wrongList && result.wrongList.length){
    failedList.innerHTML = '';
    result.wrongList.forEach(item=>{
      const el = document.createElement('div'); el.className='failed-item';
      el.innerHTML = `<div><strong>Q${item.index+1}:</strong> ${item.question}</div>
        <div><strong>Your answer:</strong> ${item.yourAnswer || '<i>Not answered</i>'}</div>
        <div><strong>Correct answer:</strong> ${item.correct}</div>`;
      failedList.appendChild(el);
    });
  } else {
    failedList.innerHTML = '<p>Great job! You passed all the questions in this session.</p>';
  }

  qs('#tryAgainBtn').addEventListener('click', ()=>{
    // reset answers and go to exam
    localStorage.removeItem(KEY_ANSWERS);
    localStorage.removeItem(KEY_RESULT);
    localStorage.removeItem('cdcfib_qindex');
    window.location.href = 'exam.html';
  });

  qs('#homeBtn').addEventListener('click', ()=>{
    localStorage.removeItem(KEY_ANSWERS);
    localStorage.removeItem(KEY_RESULT);
    localStorage.removeItem('cdcfib_qindex');
    window.location.href = 'index.html';
  });
}

// ---------- Mounting logic on DOM ready ----------
document.addEventListener('DOMContentLoaded', ()=>{
  // Always init common features (logout, etc)
  initCommon();
  
  // Then init only the current page's logic
  const page = document.location.pathname.split('/').pop() || 'index.html';
  switch(page) {
    case 'login.html': initLogin(); break;
    case 'index.html': initIndex(); break;
    case 'exam.html': initExam(); break;
    case 'result.html': initResult(); break;
  }
});
