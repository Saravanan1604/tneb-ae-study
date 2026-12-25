/* TNPSC AE app: exams, past papers by year, "which question was asked", strategy and class notes.
   Loaded before app.js. app.js calls TN_VIEWS(helpers) and adds these routes:
   #exam (hub)  #exam-a26 / -new / -rep (start page)  #run (the exam)  #result-<k>
   #pyq  #pyq-a26  #pyq-a26-178 (jump to a question)  #ask  #ask-71 (one repeated idea)  #strat  #strat-5  #class  #class-<id>
   Data: data/papers.json, concepts.json, strategy.json, models.json, classes.json; xNN.json is merged by unit() in app.js.
   Kept on this device only: tn-exam (exam in progress), tn-exams (results), tn-mode (last exam mode), tn-cls (class ticks). */
window.TN_VIEWS = H => {
  const { $, $$, main, esc, get, toast, ic, sayBtn, units, unit, UD, itemOf, itemOfQ, qCard, qBody, optHtml, reveal, restore, right, scoreBar, setNav, crumbs, P, save } = H;
  const ls = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }, del(k) { localStorage.removeItem(k); } };

  /* ---------- data ---------- */
  let PP, CC, SS, CL;
  const papers = async () => PP ||= (await get('data/papers.json')).papers;
  const conc = async () => CC ||= await get('data/concepts.json').then(D => { D.n = {}; D.c.forEach(c => { D.n[c.n] = c; }); return D; });
  const strat = async () => SS ||= await get('data/strategy.json');
  const classes = async () => CL ||= await get('data/classes.json').catch(() => null);
  const YR = [['a26', 'Aug 2026'], ['m26', 'Mar 2026'], ['a25', 'Aug 2025'], ['n24', 'Nov 2024'], ['o24', 'Oct 2024'], ['j24', 'Jan 2024']];   // newest first
  const yr = Object.fromEntries(YR), OLD = YR.slice().reverse();
  const refNm = r => { const [p, n] = r.split('-'); return `${yr[p]} Q${n}`; };
  const refA = r => `<a class="chip ref" href="#pyq-${r}">${refNm(r)}</a>`;
  const KEY = { f: ['T', 'Final key'], t: ['N', 'Tentative key'], w: ['W', 'Worked answers'], x: ['', 'Past paper'], p: ['', 'Practice'] };
  const keyChip = p => `<span class="chip ${KEY[p.key][0]}">${KEY[p.key][1]}</span>`;
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const hms = s => { s = Math.max(0, Math.round(s)); const p = x => String(x).padStart(2, '0'); return `${Math.floor(s / 3600)}:${p(Math.floor(s / 60) % 60)}:${p(s % 60)}`; };
  const secs = s => s < 120 ? `${Math.round(s)} s` : mins(s);
  const mins = s => s < 60 ? `${Math.round(s)} s` : Math.round(s / 60) < 60 ? `${Math.round(s / 60)} min` : `${Math.floor(Math.round(s / 60) / 60)} h${Math.round(s / 60) % 60 ? ` ${Math.round(s / 60) % 60} min` : ''}`;
  const mk = r => { const m = r * 1.5; return m % 1 ? m.toFixed(1) : String(m); };   // right answers -> marks, one and a half each
  const dur = m => m === 180 ? '3 hours' : m === 90 ? '1½ hours' : m + ' min';
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const loading = t => { main.innerHTML = `<div class="card">${esc(t || 'Loading…')}</div>`; };
  const load = L => Promise.all([...new Set(L)].map(unit));
  const seg = (name, L, v) => `<div class="seg" role="radiogroup">${L.map(([k, t]) => `<label><input type="radio" name="${name}" value="${k}" ${String(k) === String(v) ? 'checked' : ''}><span>${t}</span></label>`).join('')}</div>`;
  const pick = n => { const e = $(`input[name="${n}"]:checked`); return e && e.value; };
  // six small boxes, oldest paper on the left: in which papers an idea or a topic came, and how many times
  const strip = f => `<span class="ps">${OLD.map(([k, n]) => { const c = f(k); return `<i class="p${Math.min(c, 4)}" title="${n}: ${plural(c, 'question')}">${c || '·'}</i>`; }).join('')}</span>`;
  const stripHead = `<span class="ps ph" aria-hidden="true">${OLD.map(([, n]) => `<i>${n.replace(' 20', ' ')}</i>`).join('')}</span>`;
  const stripRefs = r => strip(k => r.filter(x => x.startsWith(k + '-')).length);

  /* ---------- the five ways to study, shown on the home page ---------- */
  const MODES = [['#exam', 'clipboard-check', '#0f766e', 'Exams', 'Full papers with a clock, like the real computer test'],
    ['#pyq', 'files', '#2563eb', 'Past papers', '6 Paper II and 10 Paper I papers, year by year'],
    ['#ask', 'search', '#ea580c', 'Which question asked', 'Search 1,200 real questions and see what repeats'],
    ['#strat', 'target', '#16a34a', 'Topic strategy', 'What to study first, and how each topic is asked'],
    ['#class', 'graduation-cap', '#db2777', 'My class', 'Key points of your classes, with their past questions']];
  const modeTiles = () => `<div class="modes">${MODES.map(([h, i, c, t, s]) => `<a href="${h}" style="--c:${c}"><b class="mi">${ic(i)}</b><span><b>${t}</b><small>${s}</small></span></a>`).join('')}</div>`;
  const left = () => X.end ? (X.end - Date.now()) / 1000 : X.left;   // real exam: the clock runs even when the app is closed
  const resumeCard = () => !X ? '' : `<a class="card resume" href="#run"><b class="mi">${ic(X.ck && left() <= 0 ? 'trophy' : 'play')}</b><span><b>${X.ck && left() <= 0 ? 'Time is over' : 'Continue your exam'}: ${esc(X.name)}</b><small>${X.ck && left() <= 0 ? 'Open it to see your marks.' : `${X.a.filter(a => a >= 0).length} of ${X.n} answered${X.ck ? ` · ${mins(left())} left. ${X.end ? 'The clock is running.' : 'The clock is stopped.'}` : ''}`}</small></span></a>`;

  /* =====================================================================================
     EXAMS
     X = exam in progress: k id name p(aper) q:[[unit,qid]] n a:[-1 none, 0-3 option, 4 = E] v:[visited] m:[marked] pt:[seconds on each] i left lim end(real clock) used md(mode) rule ck e
     ===================================================================================== */
  let X = ls.get('tn-exam', null), clock = 0, last = 0, sel = -1;
  if (X && (!X.q || !X.a || !X.pt)) X = null;
  const keep = () => { if (X && !ls.set('tn-exam', X)) toast('This phone is out of storage space, so the exam may not be saved.'); };
  const results = () => ls.get('tn-exams', []);
  const saveResults = L => { while (!ls.set('tn-exams', L) && L.length > 1) L = L.slice(0, -1); };   // drop the oldest if storage is full
  const MODE = { real: ['timer', 'Real exam', 'The clock never stops, even if you close the app.'], easy: ['repeat', 'Practice', 'The clock stops when you leave. Every tap is saved.'], free: ['book-open-text', 'No clock', 'Take your time. Every tap is saved.'] };
  const modePick = omr => { const md = localStorage.getItem('tn-mode') || 'real'; return `<div class="mpick">${Object.entries(MODE).map(([k, [i, t, s]]) => `<label><input type="radio" name="xm" value="${k}" ${k === md ? 'checked' : ''}><b class="mi">${ic(i)}</b><span><b>${t}</b><small>${s}${k === 'real' && !omr ? ' An answer counts only after Save & Next.' : ''}</small></span></label>`).join('')}</div>`; };

  const OFFICIAL = [25, 20, 20, 15, 25, 30, 15, 15, 10, 25];   // questions per unit in the syllabus, units 1 to 10
  const EXTRA = {
    new: { id: 'new', name: 'New paper, official pattern', p: 'M', n: 200, min: 180, mk: 300, key: 'p', kt: 'A fresh mix each time: the official number of questions from every unit, about 7 in 10 theory, in unit blocks like the real paper. Questions you have not tried come first.' },
    rep: { id: 'rep', name: 'Repeated ideas test', p: 'M', n: 50, min: 45, mk: 75, key: 'p', kt: 'Only ideas that came in two or more papers, one question from each idea. The most repeated ideas come first.' }
  };

  async function vExam(p1) {
    setNav('exam'); const L = await papers(), R = results();
    const best = id => { const r = R.filter(x => x.id === id); return r.length ? Math.max(...r.map(x => x.r)) : null; };
    const row = (p, t, s) => { const b = best(p.id); return `<a class="item" href="#exam-${p.id}" style="--u:var(--brand)"><span class="n">${ic(p.id === 'new' ? 'shuffle' : p.id === 'rep' ? 'repeat' : 'clipboard-check')}</span><span class="t"><b>${esc(t || p.name)}</b><span class="tiny">${s || `${p.n} questions · ${dur(p.min)}${p.key === 'x' ? '' : ' · ' + KEY[p.key][1].toLowerCase()}`}</span></span>${b == null ? '' : `<span class="best"><b>${mk(b)}</b><small>best</small></span>`}<span aria-hidden="true">›</span></a>`; };
    const by = k => L.filter(p => p.p === k);
    main.innerHTML = `<div class="card hero"><h1>${ic('clipboard-check')} Exams</h1><p id="xh">Same as the real computer test: 200 questions, 3 hours, one and a half marks each. Choose the real clock that never stops, or a practice clock you can pause for your shift.</p>${sayBtn('xh')}</div>
      ${resumeCard()}
      <h2>Real Paper II papers <span class="tiny">Electrical, code 400</span></h2><div class="two">${by('II').map(p => row(p)).join('')}</div>
      <h2>Practice papers</h2><div class="two">${row(EXTRA.new, 0, '200, 100 or 50 questions · new mix every time')}${row(EXTRA.rep, 0, '25, 50 or 100 questions · ideas TNPSC asked again')}${by('M').map(p => row(p)).join('')}
      <a class="item" href="#mock" style="--u:var(--brand)"><span class="n">${ic('timer')}</span><span class="t"><b>Make my own test</b><span class="tiny">Choose units, number of questions, or only your wrong answers</span></span><span aria-hidden="true">›</span></a></div>
      <details class="fold" id="p1"${p1 ? ' open' : ''}><summary><h2>Real Paper I papers <span class="tiny">Tamil, GS, Aptitude · ${by('I').length} papers</span></h2></summary><div class="two">${by('I').map(p => row(p)).join('')}</div></details>
      ${R.length ? `<h2>My marks</h2>${R.slice(0, 5).map(resRow).join('')}${R.length > 5 ? `<a class="btn" href="#marks">${ic('trophy')} All ${R.length} exams</a>` : ''}` : ''}`;
    if (p1) setTimeout(() => $('#p1') && $('#p1').scrollIntoView(), 40);
  }
  const resRow = r => `<a class="item" href="#result-${r.k}" style="--u:var(--brand)"><span class="n mkn"><b>${mk(r.r)}</b><small>/${r.n * 1.5}</small></span><span class="t"><b>${esc(r.nm)}</b><span class="tiny">${new Date(r.d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' })} · ${r.r} of ${r.n} right · ${mins(r.t)}${r.lg ? ' · in second brain' : ''}</span></span><span aria-hidden="true">›</span></a>`;

  async function vStart(id) {
    setNav('exam'); const L = await papers(), p = L.find(x => x.id === id) || EXTRA[id]; if (!p) return vExam(id === 'p1');
    const omr = p.p === 'I';
    const own = id === 'new' ? `<h3>How many questions</h3>${seg('xn', [[200, '200 · 3 h'], [100, '100 · 1½ h'], [50, '50 · 45 min']], 200)}<h3>Questions from</h3>${seg('xs', [['mix', 'Real and practice papers'], ['real', 'Real papers only']], 'mix')}`
      : id === 'rep' ? `<h3>How many questions</h3>${seg('xn', [[25, '25'], [50, '50'], [100, '100']], 50)}` : '';
    main.innerHTML = `${crumbs(['#exam', 'Exams'], [0, p.name])}
      <div class="card hero"><h1>${esc(p.p === 'II' ? 'Paper II · ' + p.name : p.p === 'I' ? 'Paper I · ' + p.name : p.name)}</h1><p>${esc(p.p === 'I' ? p.t : p.kt)}</p>
        <div class="tiles"><div><b id="xt1">${p.n}</b>questions</div><div><b id="xt2">${p.min === 180 ? '3 h' : p.min === 90 ? '1½ h' : p.min + ' min'}</b>time</div><div><b id="xt3">${p.n * 1.5}</b>marks, 1½ each</div><div><b>54 s</b>per question</div></div></div>
      ${X ? `<div class="card warnc"><b>${ic('triangle-alert')} You have an unfinished exam: ${esc(X.name)}</b><p class="small">Starting this one will remove it.</p><a class="btn sm" href="#run">${ic('play')} Continue the old one</a></div>` : ''}
      <div class="card">${own}<h3>Choose your exam hall</h3>${modePick(omr)}
        <div class="row" style="margin-top:16px"><button class="btn go big" id="xgo">${ic('play')} Start the exam</button>${L.includes(p) ? `<a class="btn" href="#pyq-${id}">${ic('book-open-text')} Study it with answers</a>` : ''}</div></div>
      <div class="card"><h3>${ic('list-checks')} ${omr ? 'In the real Paper I (OMR sheet)' : 'In the real Paper II (computer test)'}</h3><ul class="small" id="xrl">${(omr ? [
        'Tamil 100 questions, General Studies 75, Aptitude 25. Three hours together.', 'Tamil is only a pass test: 60 of 150. General Studies and Aptitude, 150 marks, count for your rank.',
        'Do not leave any question blank on the sheet. A blank one costs half a mark. If you do not know, darken E.', 'The notification does not mention a minus mark for a wrong answer, so a good guess is better than E.'] : [
        'One question on the screen at a time. Use the mouse, not the keyboard.', 'An answer counts only after you press Save and Next.', 'You can go back, skip, and mark a question for review.',
        'Every question has a fifth option E, Answer not known. It gives no marks.', 'The notification does not mention a minus mark for a wrong answer, so a good guess is better than E.',
        'The clock is at the top right. The test closes by itself when time is over.', 'No calculator and no log table.']).map(x => `<li>${x}</li>`).join('')}</ul>${sayBtn('xrl')}
        <p class="tiny">From TNPSC Notification 14/2026. </p></div>`;
    const tl = () => { const n = +pick('xn') || p.n; $('#xt1').textContent = n; $('#xt2').textContent = n === 200 ? '3 h' : n === 100 ? '1½ h' : Math.round(n * 0.9) + ' min'; $('#xt3').textContent = n * 1.5; };
    $$('input[name="xn"]').forEach(e => { e.onchange = tl; });
    $('#xgo').onclick = async e => {
      e.target.disabled = true; let q = p.o, n = p.n;
      if (!q) { n = +pick('xn'); q = id === 'new' ? await makePaper(n, pick('xs') === 'mix') : await repeatPaper(n); }
      begin({ id, name: p.name, p: p.p, q, min: q.length * 0.9, md: pick('xm'), e: p.n !== 100 });
    };
  }

  // a new 200 / 100 / 50 question paper: official share of every unit, about 72% theory, unseen questions first, no idea twice
  async function pool(mix) {
    const D = await conc(), out = Object.values(D.q).map(([u, id, , , , ts, , con]) => ({ u, id, n: u, s: ts === 'S', con }));
    if (mix) for (const k of ['me', 'mm', 'mh']) { const U = await unit(k); for (const id in U.Q) { const q = U.Q[id]; out.push({ u: k, id, n: q.u, s: q.num, con: q.con || 0 }); } }
    return shuffle(out).sort((a, b) => (P.a[a.id] ? 1 : 0) - (P.a[b.id] ? 1 : 0));
  }
  async function makePaper(n, mix) {
    const A = await pool(mix), usedCon = new Set(), blocks = [];
    OFFICIAL.forEach((c, i) => {
      const want = Math.round(c * n / 200), sums = Math.round(want * 0.28), got = [], C = A.filter(x => x.n === i + 1);
      const take = (f, k) => { for (const x of C) { if (k <= 0) break; if (got.includes(x) || !f(x) || (x.con && usedCon.has(x.con))) continue; got.push(x); if (x.con) usedCon.add(x.con); k--; } };
      take(x => x.s, sums); take(x => !x.s, want - got.length); take(() => true, want - got.length);
      if (got.length < want) got.push(...C.filter(x => !got.includes(x)).slice(0, want - got.length));
      blocks.push(shuffle(got).map(x => [x.u, x.id]));
    });
    return shuffle(blocks).flat().slice(0, n);
  }
  async function repeatPaper(n) {
    const D = await conc();
    return D.c.slice().sort((a, b) => b.pp - a.pp || b.r.length - a.r.length || a.n - b.n).slice(0, n).map(c => { const fresh = c.r.filter(r => !P.a[D.q[r][1]]), r = shuffle(fresh.length ? fresh : c.r.slice())[0]; return [D.q[r][0], D.q[r][1]]; });
  }

  async function begin(o) {
    toast('Getting your questions ready…'); await load(o.q.map(x => x[0]));
    const n = o.q.length, f = v => Array(n).fill(v), s = Math.round(o.min * 60), md = MODE[o.md] ? o.md : 'real'; localStorage.setItem('tn-mode', md);
    X = { k: Date.now(), id: o.id, name: o.name, p: o.p || '', q: o.q, n, a: f(-1), v: f(0), m: f(0), pt: f(0), i: 0, left: s, lim: s, end: md === 'real' ? Date.now() + s * 1000 : 0, used: 0, md, rule: md === 'real' && o.p !== 'I' ? 'cbt' : 'tap', ck: md !== 'free', e: o.e !== false };
    keep(); location.hash = '#run';
    // pictures are fetched now, so the exam also works if the network drops
    [...new Set(o.q.map(([u, id]) => UD[u].Q[id]).map(q => (q.img || q.fig || [])[0]).filter(Boolean))].forEach((u, i) => setTimeout(() => fetch(u).catch(() => {}), i * 40));
  }

  const state = k => X.m[k] ? (X.a[k] >= 0 ? 'am' : 'mr') : X.a[k] >= 0 ? 'an' : X.v[k] ? 'na' : 'nv';
  const SN = { an: 'Answered', na: 'Not answered', nv: 'Not visited', mr: 'Marked for review', am: 'Answered and marked' };
  const tally = () => { const c = { an: 0, na: 0, nv: 0, mr: 0, am: 0 }; for (let k = 0; k < X.n; k++) c[state(k)]++; return c; };

  async function vRun() {
    if (!X) { location.hash = '#exam'; return; }
    setNav('exam'); if (!X.q.every(x => UD[x[0]])) { loading('Opening your exam…'); await load(X.q.map(x => x[0])); if (location.hash !== '#run') return; }
    document.body.classList.add('exam-on'); main.classList.add('wide');
    main.innerHTML = `<div class="xtop"><button class="ib" id="xexit" aria-label="Save and leave the exam" title="Save and leave">${ic('log-out')}</button>
        <div class="xname"><b>${esc(X.name)}</b><span class="tiny" id="xct"></span></div>
        <div class="xclock" id="xcl" role="timer" aria-label="Time left"></div><button class="btn" id="xpb" aria-expanded="false" aria-controls="xpal">${ic('layout-grid')}<span>All</span></button><i class="xpace" id="xpace" aria-hidden="true"><i></i><b></b></i></div>
      <div class="xgrid"><section id="xq" aria-live="polite"></section>
        <aside class="xpal" id="xpal" aria-label="All questions"><div class="xph"><b>All questions</b>${document.fullscreenEnabled ? `<button class="ib" id="xfs" aria-label="Full screen" title="Full screen">${ic('maximize')}</button>` : ''}<button class="ib" id="xpx" aria-label="Close">${ic('x')}</button></div><div class="xleg" id="xleg"></div>
          <div class="xcells" id="xcells">${X.q.map((_, k) => `<button data-k="${k}"></button>`).join('')}</div><p class="tiny" id="xpt"></p><button class="btn go big" id="xsub">Submit the exam</button></aside></div><div class="xback" id="xback"></div>
      <div class="xact"><button class="btn" id="xpv" aria-label="Previous question">${ic('chevron-left')}<span>Back</span></button><button class="btn" id="xcr">Clear</button><button class="btn" id="xmk">${ic('star')}<span>Mark &amp; next</span></button><button class="btn go" id="xnx">Save &amp; Next</button></div>
      <dialog class="xdlg" id="xdlg"></dialog>`;
    const pal = on => { $('#xpal').classList.toggle('open', on); $('#xback').classList.toggle('open', on); $('#xpb').setAttribute('aria-expanded', on); };
    $('#xexit').onclick = () => { if (!X.end) { location.hash = '#exam'; return toast('Saved. The clock is stopped. Continue any time.'); } ask('Leave the exam hall?', '<p class="small">The clock keeps running, like the real exam. Saved answers are safe, and you can come back before the time is over.</p>', 'Stay', 'Leave', () => { location.hash = '#exam'; }); };
    if ($('#xfs')) $('#xfs').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().catch(() => {});
    awake();
    $('#xpb').onclick = () => pal(true); $('#xpx').onclick = $('#xback').onclick = () => pal(false);
    $('#xcells').onclick = e => { const b = e.target.closest('button'); if (b) { pal(false); go(+b.dataset.k); } };
    $('#xpv').onclick = () => go(X.i - 1);
    $('#xcr').onclick = () => { sel = -1; X.a[X.i] = -1; keep(); mark(); cell(X.i); };
    $('#xmk').onclick = () => store(1); $('#xnx').onclick = () => store(0); $('#xsub').onclick = () => { pal(false); confirmEnd(); };
    $('#xq').onclick = e => { const b = e.target.closest('.opt'); if (!b) return; const k = +b.dataset.i; sel = sel === k ? -1 : k; if (X.rule === 'tap') { X.a[X.i] = sel; keep(); cell(X.i); } mark(); };
    for (let k = 0; k < X.n; k++) cell(k, 1);
    show(); last = Date.now(); clearInterval(clock); clock = setInterval(beat, 1000); beat(1);
  }
  function show() {
    if (window.speechSynthesis) speechSynthesis.cancel();   // the voice stops when the next question opens
    const [u, id] = X.q[X.i], q = UD[u].Q[id]; X.v[X.i] = 1; sel = X.a[X.i];
    $('#xq').innerHTML = `<div class="q xq"><div class="row xh"><b>Question ${X.i + 1}</b><span class="tiny">of ${X.n} · 1½ marks</span>${q.img ? '' : `<span style="flex:1"></span><button class="say ico" data-sayq="i" aria-label="Read this question aloud" title="Read aloud">${ic('volume-2')}</button>`}</div><div id="xqt">${qBody(q)}</div>${optHtml(q, X.e)}<div class="tiny xhint" id="xhint"></div></div>`;
    cell(X.i); mark(); $$('#xcells .cur').forEach(b => b.classList.remove('cur')); const c = $(`#xcells [data-k="${X.i}"]`); c.classList.add('cur');
    const pl = $('#xpal'); if (c.offsetTop < pl.scrollTop + 60 || c.offsetTop > pl.scrollTop + pl.clientHeight - 130) pl.scrollTop = c.offsetTop - 160;
    $('#xpv').disabled = !X.i; $('#xnx').textContent = X.rule === 'tap' ? (X.i === X.n - 1 ? 'Finish' : 'Next') : X.i === X.n - 1 ? 'Save' : 'Save & Next'; scrollTo(0, 0); keep();
  }
  function mark() {
    $$('#xq .opt').forEach((b, k) => { b.classList.toggle('sel', k === sel); b.setAttribute('aria-pressed', k === sel); });
    const dirty = X.rule === 'cbt' && sel !== X.a[X.i]; $('#xhint').textContent = dirty ? 'Not saved yet. Press Save & Next.' : X.a[X.i] >= 0 ? 'Saved.' : ''; $('#xhint').classList.toggle('dirty', dirty);
  }
  function cell(k, quiet) {
    const b = $(`#xcells [data-k="${k}"]`), s = state(k); b.className = s + (k === X.i ? ' cur' : ''); b.textContent = k + 1; b.setAttribute('aria-label', `Question ${k + 1}, ${SN[s]}`);
    if (quiet && k < X.n - 1) return;
    const c = tally(); $('#xct').textContent = `${c.an + c.am}/${X.n} answered`; $('#xleg').innerHTML = Object.keys(SN).map(s => `<span><i class="${s}">${c[s]}</i>${SN[s]}</span>`).join('');
  }
  function go(k) {
    if (k < 0 || k >= X.n) return;
    if (X.rule === 'cbt' && sel !== X.a[X.i]) toast('That answer was not saved. Use “Save & Next” to keep it.');
    X.i = k; show();
  }
  function store(m) {
    if (m && !X.m[X.i] && sel < 0 && X.a[X.i] < 0) toast('Marked for review.');
    X.a[X.i] = sel; X.m[X.i] = m; keep(); cell(X.i);
    if (X.i < X.n - 1) { X.i++; show(); } else { mark(); confirmEnd(); }
  }
  function beat(first) {
    const now = Date.now(), d = Math.min(3, (now - last) / 1000); last = now; if (!X || !$('#xcl')) return;
    const w = X.left; if (!first) { X.used += d; X.pt[X.i] = Math.round((X.pt[X.i] + d) * 10) / 10; } if (X.ck) X.left = X.end ? (X.end - now) / 1000 : first ? w : w - d;
    if (!first) { if (w > 600 && X.left <= 600 && X.lim > 1200) toast('10 minutes left.'); if (Math.floor(X.used) % 10 === 0) keep(); }
    if (X.ck) { const c = tally(), an = c.an + c.am, el = 1 - Math.max(0, X.left) / X.lim, at = Math.min(X.n, Math.floor(el * X.n)); $('#xpace i').style.width = an / X.n * 100 + '%'; $('#xpace b').style.left = el * 100 + '%'; $('#xpt').textContent = `Pace: ${an} answered. At 54 seconds each you would be at ${at} now.`; }
    const el = $('#xcl'); el.innerHTML = `${ic('timer')}<span>${hms(X.ck ? X.left : X.used)}</span>`; el.classList.toggle('low', X.ck && X.left < 600);
    if (X.ck && X.left <= 0) finish(1);
  }
  // keep the phone screen on during an exam
  let WL = null; const awake = () => { if (navigator.wakeLock && !document.hidden) navigator.wakeLock.request('screen').then(w => { if (document.body.classList.contains('exam-on')) WL = w; else w.release(); }).catch(() => {}); }, asleep = () => { if (WL) { WL.release().catch(() => {}); WL = null; } };
  function ask(t, h, no, yes, f) { const d = $('#xdlg'); d.innerHTML = `<h2>${t}</h2>${h}<div class="row"><button class="btn" id="xno">${no}</button><button class="btn go" id="xok">${yes}</button></div>`; $('#xno').onclick = () => d.close(); $('#xok').onclick = () => { d.close(); f(); }; d.showModal(); }
  function confirmEnd() {
    const c = tally(), un = c.na + c.nv + c.mr;
    ask('Submit the exam?', `<table>${Object.keys(SN).map(s => `<tr><td>${SN[s]}</td><td><b>${c[s]}</b></td></tr>`).join('')}</table>
      ${un ? `<p class="small">${plural(un, 'question')} without an answer. A guess is better than a blank, so use the time you have.</p>` : '<p class="small">Every question has an answer. நல்லது!</p>'}`, 'Go back', 'Submit', () => finish());
  }
  function finish(auto) {
    clearInterval(clock); let r = 0, e = 0, s = 0; const t = X.end ? X.lim - Math.max(0, (X.end - Date.now()) / 1000) : X.used;
    X.q.forEach(([u, id], k) => { const a = X.a[k], q = UD[u].Q[id], ok = a >= 0 && a < 4 && right(q, a); if (ok) r++; if (a === 4) e++; if (a < 0) s++; else P.a[id] = [ok ? 1 : 0, a, Date.now()]; });
    const fixed = X.p && !(X.id in EXTRA), R = { k: X.k, id: X.id, nm: X.name, p: X.p, md: X.md, d: X.end && X.end < Date.now() ? X.end : Date.now(), n: X.n, r, e, s, t: Math.round(t), a: X.a, m: X.m, pt: X.pt.map(Math.round), q: fixed ? 0 : X.q };
    P.mocks.push({ d: R.d, n: R.n, r, u: X.name, k: R.k }); save();
    saveResults([R, ...results()].slice(0, 40));
    X = null; ls.del('tn-exam'); if (auto) toast('Time is over. Your exam is submitted.'); location.hash = '#result-' + R.k;
  }
  // called by the router before every page: stop the clock, keep the exam
  function leave() { clearInterval(clock); clock = 0; asleep(); if (X && document.body.classList.contains('exam-on')) keep(); document.body.classList.remove('exam-on'); main.classList.remove('wide'); }
  document.addEventListener('visibilitychange', () => {
    if (!X || !document.body.classList.contains('exam-on')) return;
    if (document.hidden) { clearInterval(clock); clock = 0; keep(); } else if (!clock) { last = Date.now(); clock = setInterval(beat, 1000); beat(1); awake(); }
  });

  /* ---------- result ---------- */
  let RF = 'w', RP = 0;
  async function vResult(k) {
    setNav('exam'); const RS = results(), R = RS.find(r => r.k === k); if (!R) return vExam();
    loading('Checking your answers…'); const L = await papers(), p = L.find(x => x.id === R.id), Q = R.q || p.o, D = await conc(), S = await strat(), I = await units(); await load(Q.map(x => x[0]));
    const rows = Q.map(([u, id], j) => { const q = UD[u].Q[id], a = R.a[j], n = typeof u === 'number' ? u : q.u, it = typeof u === 'number' ? (itemOfQ(UD[u], id) || {}).id : q.i;
      return { j, u, id, q, a, n, it, m: R.m[j], st: a < 0 ? 's' : a === 4 ? 'e' : right(q, a) ? 'r' : 'w', con: q.con }; });
    const cnt = s => rows.filter(x => s.includes(x.st)).length, r = cnt('r'), pc = Math.round(r / R.n * 100);
    const ttl = (n, it) => { const t = n <= 10 ? S.u[n - 1].t.find(x => x.i === it) : itemOf(UD[n], it); return t ? t.t || t.title : ''; };
    const group = f => { const g = {}; rows.forEach(x => { const k = f(x); if (k == null) return; const v = g[k] ||= { k, a: 0, r: 0, w: 0, x }; v.a++; if (x.st === 'r') v.r++; if (x.st === 'w') v.w++; }); return Object.values(g); };
    const meter = (t, v, h) => `<${h ? `a href="${h}"` : 'div'} class="mtr"><span class="mt">${t}</span><span class="mv"><b>${v.r}</b>/${v.a} · ${mk(v.r)} marks</span><span class="bar"><i style="width:${v.r / v.a * 100}%"></i></span></${h ? 'a' : 'div'}>`;
    // kept with the result for the marks page and the second brain log: unit scores, and wrong questions by paper
    if (!R.u) {
      const back = {}; Object.entries(D.q).forEach(([ref, v]) => { back[v[1]] = ref; }); R.u = {}; R.wr = {};
      rows.forEach(x => { const v = R.u[x.n] ||= [0, 0]; v[1]++; if (x.st === 'r') v[0]++; if (x.st !== 'w') return; const ref = !R.q ? [p.name, x.j + 1] : back[x.id] ? [yr[back[x.id].split('-')[0]], +back[x.id].split('-')[1]] : null; if (ref) (R.wr[ref[0]] ||= []).push(ref[1]); });
      saveResults(RS);
    }
    const un = n => I.units.find(u => u.n === +n), G = group(x => x.n).sort((a, b) => a.r / a.a - b.r / b.a);
    const weak = group(x => x.it ? x.n + '-' + x.it : null).filter(v => v.r < v.a).sort((a, b) => (b.a - b.r) - (a.a - a.r) || a.r / a.a - b.r / b.a).slice(0, 8);
    const rep = [...new Set(rows.filter(x => x.st !== 'r' && x.con).map(x => x.con))].map(n => D.n[n]).filter(Boolean).sort((a, b) => b.pp - a.pp || b.r.length - a.r.length).slice(0, 8);
    const ts = group(x => x.q.num || (x.q.A && x.q.A.st === 'S') ? 'Sums' : 'Theory');
    const full1 = R.n === 200 && p && p.p === 'I', sec = n => G.filter(v => (n === 13) === (+v.k === 13)).reduce((a, v) => a + v.r, 0) ;
    const facts = R.n !== 200 ? '' : full1 ? `<p class="small">Tamil: <b>${mk(sec(13))}</b> of 150 (60 is a pass). General Studies and Aptitude: <b>${mk(sec(11))}</b> of 150, and only these count for your rank.${cnt('s') ? ` On the real OMR sheet, ${plural(cnt('s'), 'blank question')} would also cut ${cnt('s') / 2} marks.` : ''}</p>`
      : '<p class="small">Paper II is 300 of the 450 rank marks. To be ranked, both papers together need at least 135 (SC, SC(A), ST, MBC/DC, BC, BCM) or 180 (others). Selection depends on rank, so aim well above it.</p>';
    if (vResult.k !== k) { vResult.k = k; RF = cnt('w') ? 'w' : 'a'; RP = 0; }
    main.innerHTML = `${crumbs(['#exam', 'Exams'], [0, 'Result'])}
      <div class="card hero"><div class="tiny" style="color:inherit;opacity:.9">${esc(R.nm)} · ${new Date(R.d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' })}</div>
        <div class="bigm" id="rs"><b>${mk(r)}</b> of ${R.n * 1.5} marks</div><p>${r} of ${R.n} right (${pc}%) in ${mins(R.t)}. ${pc >= 75 ? 'மிக நன்று! Keep this level.' : pc >= 50 ? 'Good base. Fix the topics below and try again.' : 'A start. Read the topics below, then take it again.'}</p>
        <div class="tiles"><div><b>${r}</b>right</div><div><b>${cnt('w')}</b>wrong</div><div><b>${cnt('e')}</b>answer not known</div><div><b>${cnt('s')}</b>no answer</div></div>
        <div class="row" style="margin-top:12px"><button class="btn sm" data-log="${R.k}">${ic(R.lg ? 'circle-check' : 'brain')} ${R.lg ? 'Saved to second brain' : 'Save to second brain'}</button><a class="btn sm" href="#marks">${ic('trophy')} All my marks</a></div></div>
      ${facts ? `<div class="card">${facts}</div>` : ''}
      <div class="cols"><div class="card"><h3>${ic('chart-column')} Unit by unit, weakest first</h3>${G.map(v => meter(`${+v.k <= 10 ? 'U' + v.k + ' · ' : ''}${esc(un(v.k).name)}`, v, `#u${v.k}`)).join('')}<h3>Theory and sums</h3>${ts.map(v => meter(v.k, v)).join('')}</div>
      <div>${timeCard(rows, R)}<div class="card"><h3>${ic('target')} Read these first</h3>${weak.length ? weak.map(v => { const [n, it] = v.k.split('-'); return `<a class="lk" href="#u${n}-${it}-read"><span><b>${esc(ttl(+n, it))}</b><span class="tiny">Unit ${n} · ${v.a - v.r} of ${v.a} missed</span></span>›</a>`; }).join('') : '<p class="small">Nothing missed. மிக நன்று!</p>'}</div>
      ${rep.length ? `<div class="card"><h3>${ic('repeat')} Repeated ideas you missed</h3><p class="tiny">TNPSC asked these in more than one paper, so they are the best marks to win back.</p>${rep.map(c => `<a class="lk" href="#ask-${c.n}"><span><b>${esc(c.t)}</b><span class="tiny">Unit ${c.u} · came in ${c.pp} papers</span></span>›</a>`).join('')}</div>` : ''}</div></div>
      <h2 id="rev">Check your answers</h2><div id="rv"></div>
      <div class="row" style="margin-top:14px">${R.id in EXTRA || p ? `<a class="btn go" href="#exam-${R.id}">${ic('repeat')} Take it again</a>` : R.id.startsWith('cls-') ? `<a class="btn go" href="#class-${R.id.slice(4)}">${ic('graduation-cap')} Back to the class</a>` : `<a class="btn go" href="#mock">${ic('timer')} New test</a>`}<a class="btn" href="#exam">All exams</a></div>`;
    const F = { w: ['Wrong', x => x.st === 'w'], s: ['Not answered', x => 'se'.includes(x.st)], r: ['Right', x => x.st === 'r'], m: ['Marked', x => x.m], a: ['All', () => true] };
    const draw = jump => {
      const Z = rows.filter(F[RF][1]), N = 20, pg = Math.max(1, Math.ceil(Z.length / N)); RP = Math.min(RP, pg - 1);
      $('#rv').innerHTML = `<div class="seg">${Object.entries(F).map(([f, [t, g]]) => `<label><input type="radio" name="rf" value="${f}" ${f === RF ? 'checked' : ''}><span>${t} (${rows.filter(g).length})</span></label>`).join('')}</div>
        ${Z.slice(RP * N, RP * N + N).map(x => `<div class="rq"><div class="small rqh"><b>Q${x.j + 1}</b> ${x.st === 'r' ? `<span class="st ok">${ic('circle-check')} right</span>` : x.st === 'w' ? `<span class="st no">${ic('x')} you chose ${'ABCD'[x.a]}</span>` : `<span class="st">${x.st === 'e' ? 'answer not known' : 'no answer'}</span>`}${R.pt && R.pt[x.j] ? `<span class="tiny">${secs(R.pt[x.j])}</span>` : ''}</div>${qCard(UD[x.u], x.id, { noReveal: true })}</div>`).join('') || '<div class="card">Nothing here.</div>'}${pager(RP, pg)}`;
      $$('#rv .q').forEach((c, i) => reveal(c, Z[RP * N + i].a < 0 ? null : Z[RP * N + i].a));
      $$('input[name="rf"]').forEach(e => { e.onchange = () => { RF = e.value; RP = 0; draw(1); }; }); onPage(n => { RP = n; draw(1); }); if (jump) $('#rev').scrollIntoView();
    };
    draw(); scrollTo(0, 0);
  }
  // where the time went, against the 54 seconds a question of the real exam
  function timeCard(rows, R) {
    const T = R.pt ? rows.filter(x => R.pt[x.j] > 0).map(x => ({ x, t: R.pt[x.j], s: x.q.num || (x.q.A && x.q.A.st === 'S') })) : []; if (T.length < 5) return '';
    const av = L => L.length ? L.reduce((a, v) => a + v.t, 0) / L.length : 0, sum = T.filter(v => v.s), th = T.filter(v => !v.s), bar = (n, v) => v ? `<div class="mtr"><span class="mt">${n}</span><span class="mv"><b>${secs(v)}</b> each</span><span class="bar"><i style="width:${Math.min(100, v / 108 * 100)}%"></i></span></div>` : '';
    const slow = T.slice().sort((a, b) => b.t - a.t).slice(0, 4).filter(v => v.t > 54);
    return `<div class="card"><h3>${ic('timer')} Your time</h3><p class="small">You took <b>${secs(av(T))}</b> for each question you opened. The exam gives 54 s.</p>${bar('Theory', av(th))}${bar('Sums', av(sum))}${slow.length ? `<p class="tiny">Longest: ${slow.map(v => `Q${v.x.j + 1} (${secs(v.t)}, ${v.x.st === 'r' ? 'right' : v.x.st === 'w' ? 'wrong' : 'no answer'})`).join(', ')}.</p>` : ''}</div>`;
  }
  const pager = (p, n) => n < 2 ? '' : `<nav class="pg" aria-label="Pages"><button class="btn" data-pg="${p - 1}" ${p ? '' : 'disabled'} aria-label="Previous page">${ic('chevron-left')}</button><span>Page ${p + 1} of ${n}</span><button class="btn" data-pg="${p + 1}" ${p < n - 1 ? '' : 'disabled'} aria-label="Next page">${ic('chevron-right')}</button></nav>`;
  const onPage = f => $$('[data-pg]').forEach(b => { b.onclick = () => f(+b.dataset.pg); });

  /* =====================================================================================
     PAST PAPERS, YEAR BY YEAR
     ===================================================================================== */
  const PF = { id: '', u: 0, k: 'a', p: 0 };
  const qTabs = cur => `<div class="tabs">${[['#tnq', 'By topic'], ['#pyq', 'By paper'], ['#ask', 'Search and repeats']].map(([h, t]) => `<a href="${h}"${h === cur ? ' aria-current="page"' : ''} style="--u:var(--brand)">${t}</a>`).join('')}</div>`;
  async function vPyq(id, qn) {
    setNav('tnq'); const L = await papers(), p = L.find(x => x.id === id);
    if (!p) {
      const row = p => { const A = p.o.filter(x => P.a[x[1]]), r = A.filter(x => P.a[x[1]][0]).length;
        return `<div class="card pp"><div class="pph"><h3>${esc(p.name)}</h3>${p.key === 'x' ? '' : keyChip(p)}</div><p class="tiny">${esc(p.key === 'x' ? p.kt.replace('TNPSC ', '') : p.kt)}</p>
          <div class="bar"><i style="width:${A.length / p.n * 100}%"></i></div><p class="tiny">${A.length ? `${A.length} of ${p.n} answered · ${r} right` : `${p.n} questions · not started`}</p>
          <div class="row"><a class="btn sm go" href="#pyq-${p.id}">${ic('book-open-text')} Study</a><a class="btn sm" href="#exam-${p.id}">${ic('timer')} Exam</a></div></div>`; };
      main.innerHTML = `<h1>Past papers</h1><p class="muted" id="pyi">Open a paper to see every question with its answer and reason, or take it as an exam.</p>${qTabs('#pyq')}
        <h2>Paper II · Electrical (code 400)</h2><div class="units">${L.filter(p => p.p === 'II').map(row).join('')}</div>
        <h2>Paper I · Tamil, GS, Aptitude</h2><div class="units">${L.filter(p => p.p === 'I').map(row).join('')}</div>
        <h2>Practice papers</h2><p class="small muted">Made from the past pattern. They are not leaked papers.</p><div class="units">${L.filter(p => p.p === 'M').map(row).join('')}</div>`;
      return;
    }
    if (PF.id !== id || qn) Object.assign(PF, { id, u: 0, k: 'a', p: 0 });
    loading('Opening the paper…'); const I = await units(); await load(p.o.map(x => x[0]));
    const all = p.o.map(([u, qid], j) => ({ u, qid, j, q: UD[u].Q[qid] })), un = x => typeof x.u === 'number' ? x.u : x.q.u, sum = x => x.q.num || (x.q.A && x.q.A.st === 'S');
    const us = [...new Set(all.map(un))].sort((a, b) => a - b), nm = n => I.units.find(u => u.n === n).name, two = p.p !== 'I';
    const KS = { a: ['All', () => true], t: ['Theory', x => !sum(x)], s: ['Sums', sum], ...(two ? { r: ['Repeated ideas', x => x.q.con] } : {}), w: ['My wrong ones', x => P.a[x.qid] && !P.a[x.qid][0]] }, N = 25;
    if (qn) PF.p = Math.floor((qn - 1) / N);
    const draw = top => {
      const Z = all.filter(x => (!PF.u || un(x) === PF.u) && KS[PF.k][1](x)), pg = Math.max(1, Math.ceil(Z.length / N)); PF.p = Math.min(PF.p, pg - 1);
      $('#pl').innerHTML = (Z.length ? scoreBar(Z.map(x => x.qid)) : '') + (Z.slice(PF.p * N, PF.p * N + N).map(x => `<div class="rq" id="q${x.j + 1}"><div class="small rqh"><b>Q${x.j + 1}</b> <span class="muted">${two ? 'Unit ' + un(x) + ' · ' : ''}${esc(nm(un(x)))}</span></div>${qCard(UD[x.u], x.qid, { bare: true })}</div>`).join('') || '<div class="card">No question here with this filter. Choose “All”.</div>') + pager(PF.p, pg);
      restore(); onPage(n => { PF.p = n; draw(1); }); if (top) $('#pl').scrollIntoView();
    };
    main.innerHTML = `${crumbs(['#pyq', 'Past papers'], [0, p.name])}<div class="card hero"><h1>${p.p === 'M' ? '' : 'Paper ' + p.p + ' · '}${esc(p.name)}</h1><p id="ppk">${esc(p.key === 'x' ? p.kt : p.kt)} Tap an option to answer; the reason opens below it.</p><div class="row">${sayBtn('ppk')}<a class="btn sm" href="#exam-${id}">${ic('timer')} Take it as an exam</a></div></div>
      <div class="flt"><label>Unit <select id="fu"><option value="0">All units</option>${us.map(n => `<option value="${n}" ${n === PF.u ? 'selected' : ''}>${two ? n + ' · ' : ''}${esc(nm(n))} (${all.filter(x => un(x) === n).length})</option>`).join('')}</select></label>${seg('fk', Object.entries(KS).map(([k, [t]]) => [k, t]), PF.k)}</div><div id="pl"></div>`;
    $('#fu').onchange = e => { PF.u = +e.target.value; PF.p = 0; draw(); }; $$('input[name="fk"]').forEach(e => { e.onchange = () => { PF.k = e.value; PF.p = 0; draw(); }; });
    draw(); const t = qn && $('#q' + qn); if (t) { t.classList.add('hit'); setTimeout(() => t.scrollIntoView({ block: 'start' }), 60); } else scrollTo(0, 0);
  }

  /* =====================================================================================
     WHICH QUESTION WAS ASKED: search the 1,200 real questions, and the ideas that repeat
     ===================================================================================== */
  const AF = { q: '', u: 0, pp: 2 };
  const plain = s => String(s).replace(/<[^>]+>/g, '').normalize('NFKC').replace(/\u0304/g, '').toLowerCase();
  const askRow = (D, r) => { const [u, , t, a, at, ts] = D.q[r]; return `<a class="qa" href="#pyq-${r}"><span class="qr">${refNm(r)}</span><span class="qt2"><span class="qc">${esc(t)}</span><span class="tiny">Answer: ${esc(at || a)} · Unit ${u} · ${ts === 'S' ? 'sum' : 'theory'}</span></span></a>`; };
  async function vAsk() {
    setNav('tnq'); const D = await conc(), S = await strat(), I = await units();
    const T = {}; S.u.forEach(u => u.t.forEach(t => { T[u.n + t.i] = t.t; }));
    const HAY = vAsk.hay ||= Object.entries(D.q).map(([r, v]) => [r, plain(`${v[2]} ${v[8] || ''} ${v[4]} ${T[v[0] + v[6]] || ''} ${v[7] ? D.n[v[7]].t : ''}`)]);
    main.innerHTML = `<h1>Which question was asked?</h1><p class="muted" id="aki">Type a word to find it in the last six Paper II papers: 1,200 real questions. Or open an idea that TNPSC asked again.</p>${qTabs('#ask')}
      <label class="srch">${ic('search')}<input id="aq" type="search" placeholder="hunting, skin effect, 8085, M26 45…" value="${esc(AF.q)}" autocomplete="off" enterkeyhint="search" aria-label="Search the real questions"></label><div id="al"></div>`;
    const draw = () => {
      const s = AF.q.trim().toLowerCase(), code = s.match(/^([amnoj]2[456])[\s-]*q?(\d{1,3})$/), mod = s.match(/^([emh])\s*-?(\d{1,3})$/);
      if (s.length > 1) {
        const w = s.split(/\s+/), Z = HAY.filter(([, t]) => w.every(x => t.includes(x))).map(x => x[0]).sort((a, b) => YR.findIndex(y => a.startsWith(y[0])) - YR.findIndex(y => b.startsWith(y[0])) || a.split('-')[1] - b.split('-')[1]);
        const C = D.c.filter(c => w.every(x => plain(c.t + ' ' + c.f).includes(x))), jump = code && D.q[`${code[1]}-${+code[2]}`] ? askRow(D, `${code[1]}-${+code[2]}`) : mod && +mod[2] <= 200 && +mod[2] ? `<a class="qa" href="#pyq-m${mod[1]}-${+mod[2]}"><span class="qr">Model paper</span><span class="qt2">Question ${+mod[2]}</span></a>` : '';
        const per = YR.map(([k, n]) => [n, Z.filter(r => r.startsWith(k + '-')).length]).filter(x => x[1]);
        $('#al').innerHTML = `${jump}${C.length ? `<h2>Repeated ideas <span class="tiny">${C.length}</span></h2>${C.slice(0, 6).map(conRow).join('')}` : ''}<h2>${plural(Z.length, 'real question')} <span class="tiny">${per.map(([n, c]) => `${n}: ${c}`).join(' · ')}</span></h2>${Z.slice(0, 60).map(r => askRow(D, r)).join('') || (jump ? '' : `<div class="card">“${esc(AF.q)}” did not come in these six papers. It is a new word for TNPSC, or it is spelled another way. Try a shorter word.</div>`)}${Z.length > 60 ? '<p class="tiny">Showing the first 60. Add one more word to narrow it.</p>' : ''}`;
        return;
      }
      const L = D.c.filter(c => (!AF.u || c.u === AF.u) && c.pp >= AF.pp).sort((a, b) => b.pp - a.pp || b.r.length - a.r.length || a.u - b.u);
      $('#al').innerHTML = `<div class="flt"><label>Unit <select id="au"><option value="0">All units</option>${I.units.filter(u => u.n <= 10).map(u => `<option value="${u.n}" ${u.n === AF.u ? 'selected' : ''}>${u.n} · ${esc(u.name)}</option>`).join('')}</select></label>${seg('ap', [[2, '2 or more papers'], [3, '3 or more'], [4, '4 or more']], AF.pp)}</div>
        <h2>Ideas TNPSC asked again <span class="tiny">${L.length}</span></h2><div class="conh"><span class="tiny">Numbers show how many times it came in each paper</span>${stripHead}</div>${L.map(conRow).join('') || '<div class="card">No idea came that many times in this unit. Choose “2 or more papers”.</div>'}`;
      $('#au').onchange = e => { AF.u = +e.target.value; draw(); }; $$('input[name="ap"]').forEach(e => { e.onchange = () => { AF.pp = +e.value; draw(); }; });
    };
    let t; $('#aq').oninput = e => { AF.q = e.target.value; clearTimeout(t); t = setTimeout(draw, 160); }; draw();
  }
  const conRow = c => `<a class="con" href="#ask-${c.n}"><span class="cot"><b>${esc(c.t)}</b><span class="tiny">Unit ${c.u} · ${c.r.length} times in ${c.pp} papers</span></span>${stripRefs(c.r)}</a>`;

  async function vIdea(n) {
    setNav('tnq'); const D = await conc(), c = D.n[n]; if (!c) return vAsk(); const I = await units(), S = await strat(), U = I.units.find(u => u.n === c.u), T = S.u[c.u - 1].t.find(t => t.i === c.i);
    const L = D.c.slice().sort((a, b) => a.u - b.u || a.n - b.n), k = L.indexOf(c), prev = L[k - 1], next = L[k + 1], st = c.s || [], any = st.some(Boolean);
    main.innerHTML = `${crumbs(['#ask', 'Which question asked'], [0, c.t])}
      <div class="card hero"><div class="tiny" style="color:inherit;opacity:.9">Unit ${c.u} · ${esc(U.name)}</div><h1>${esc(c.t)}</h1><p>Asked ${c.r.length} times in ${c.pp} of the last 6 papers.</p><div class="conh light">${stripHead}${stripRefs(c.r)}</div></div>
      <div class="card" id="ci">${any ? `<ol class="see">${[['See this in the question', st[0]], ['Picture to remember', st[1]], ['Write this', st[2]]].filter(x => x[1]).map(([h, t]) => `<li><span class="tiny">${h}</span><b>${t}</b></li>`).join('')}</ol>` : ''}
        <h3>What to know</h3><div class="ff2">${c.f}</div>${c.m ? `<div class="hook">${ic('lightbulb')} ${c.m}</div>` : ''}${c.x ? `<p>${c.x}</p>` : ''}${c.z ? `<p class="trap">${ic('triangle-alert')} <span><b>Trap:</b> ${c.z}</span></p>` : ''}
        <h3>One of them, solved <a class="chip ref" href="#pyq-${c.w[0]}">${refNm(c.w[0])}</a></h3><p>${c.w[1]}</p></div>
      <div class="row">${sayBtn('ci')}<a class="btn" href="#u${c.u}-${c.i}-read">${ic('book-open-text')} Read the topic: ${esc(T ? T.t : 'notes')}</a></div>
      <h2>How it was asked</h2>${c.r.map(r => askRow(D, r)).join('')}
      <div class="row"><button class="btn go" id="cq">${ic('circle-help')} Answer these ${c.r.length} questions here</button></div><div id="cql"></div>
      <div class="row nx">${prev ? `<a class="btn sm" href="#ask-${prev.n}">‹ ${esc(prev.t)}</a>` : '<span></span>'}${next ? `<a class="btn sm" href="#ask-${next.n}">${esc(next.t)} ›</a>` : ''}</div>`;
    $('#cq').onclick = async e => { e.currentTarget.disabled = true; await load(c.r.map(r => D.q[r][0])); $('#cql').innerHTML = c.r.map(r => qCard(UD[D.q[r][0]], D.q[r][1])).join(''); restore(); $('#cql').scrollIntoView(); };
    scrollTo(0, 0);
  }

  /* =====================================================================================
     STRATEGY
     ===================================================================================== */
  async function vStrat() {
    setNav('menu'); const S = await strat(), I = await units(), D = await conc(), all = Object.entries(D.q);
    const tot = u => { const s = S.u[u - 1]; return s.t.reduce((a, t) => a + t.c.reduce((x, y) => x + y, 0), 0); };
    const R = I.units.filter(u => u.n <= 10).sort((a, b) => b.q - a.q || tot(b.n) - tot(a.n)), mx = Math.max(...R.map(u => u.q));
    const l3 = YR.slice(0, 3).map(y => y[0]), new3 = all.filter(([r]) => l3.includes(r.split('-')[0])), s3 = Math.round(new3.filter(([, v]) => v[5] === 'S').length / 3), rep = OLD.map(([k, n], i) => { const before = OLD.slice(0, i).map(x => x[0]); const c = i ? all.filter(([r, v]) => r.startsWith(k + '-') && v[7] && D.n[v[7]].r.some(x => before.includes(x.split('-')[0]))).length : 0; return [n, c]; }).slice(1);
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Topic strategy'])}<div class="card hero"><h1>${ic('target')} How to win Paper II</h1><p id="sh">200 questions, 300 marks, three hours. Most questions are one-line theory. The sums need one or two steps. What TNPSC asked before, it asks again.</p>${sayBtn('sh')}
        <div class="tiles"><div><b>${200 - s3}</b>theory, last 3 papers</div><div><b>${s3}</b>sums, last 3 papers</div><div><b>${D.c.length}</b>ideas repeat</div><div><b>${rep[rep.length - 1][1]}</b>of 200 were old ideas in ${OLD[5][1]}</div></div></div>
      <div class="card"><h3>Where the marks are</h3><p class="tiny">Official questions per unit. Open a unit for its study order and topics.</p>${R.map(u => `<a class="mtr" href="#strat-${u.n}"><span class="mt">U${u.n} · ${esc(u.name)}</span><span class="mv"><b>${u.q}</b> Qs</span><span class="bar"><i style="width:${u.q / mx * 100}%"></i></span></a>`).join('')}</div>
      <div class="card"><h3>Old ideas keep coming back</h3><p class="tiny">Questions built on an idea that an earlier paper already had, out of 200.</p>${rep.map(([n, c]) => `<div class="mtr"><span class="mt">${n}</span><span class="mv"><b>${c}</b></span><span class="bar"><i style="width:${c / 2}%"></i></span></div>`).join('')}<a class="btn sm" href="#ask">${ic('repeat')} See the ${D.c.length} ideas</a></div>
      <div class="card" id="sp"><h3>In the exam hall: three rounds</h3><ol class="see"><li><span class="tiny">First 90 minutes</span><b>All the theory you know. Read, choose, Save and Next.</b></li><li><span class="tiny">Next 60 minutes</span><b>One-formula sums. Mark the long ones for review.</b></li><li><span class="tiny">Last 30 minutes</span><b>Marked questions, then a best guess for every empty one.</b></li></ol>
        <p class="small">Questions come in unit blocks, and the order of the blocks changes every time. If one unit is hard, use the question box to jump to your strong unit first.</p><p class="tiny">The three rounds are my suggestion. The rest is from the notification and the papers.</p></div><div class="row">${sayBtn('sp')}<a class="btn" href="#weight">${ic('chart-column')} How deep to study each topic</a><a class="btn" href="#plan">${ic('calendar-check')} Study plan</a></div>`;
  }
  async function vStratUnit(n) {
    setNav('menu'); const S = await strat(), D = await conc(), I = await units(), s = S.u[n - 1], U = I.units.find(u => u.n === n); if (!s) return vStrat();
    const sum = t => t.c.reduce((a, b) => a + b, 0), T = s.t.slice().sort((a, b) => sum(b) - sum(a)), at = i => S.p[i][0], nm = i => (s.t.find(t => t.i === i) || {}).t, all = T.reduce((a, t) => a + sum(t), 0), sm = T.reduce((a, t) => a + t.s, 0);
    const per = S.p.map((_, j) => s.t.reduce((a, t) => a + t.c[j], 0));
    main.innerHTML = `${crumbs(['#home', 'Home'], ['#strat', 'Topic strategy'], [0, 'Unit ' + n])}
      <div class="card hero"><div class="tiny" style="color:inherit;opacity:.9">Unit ${n}</div><h1>${esc(U.name)}</h1><p>${U.q} questions in the official split. The last six papers had ${Math.min(...per)} to ${Math.max(...per)}. ${Math.round(sm / all * 100)}% were sums.</p><div class="conh light">${stripHead}${strip(k => per[S.p.findIndex(p => p[0] === k)]).replace(/p4/g, 'p2')}</div></div>
      <div class="card"><h3>${ic('list-checks')} Study in this order</h3><ol class="ord" id="so">${s.f.map(([t, L]) => `<li>${t}${L.length ? `<div>${L.map(i => `<a class="chip ref" href="#u${n}-${i}-read">${esc(nm(i) || i)}</a>`).join('')}</div>` : ''}</li>`).join('')}</ol>${sayBtn('so')}</div>
      <div class="card"><h3>${ic('eye')} What the papers show</h3><ul class="small" id="sb">${s.o.map(x => `<li>${x}</li>`).join('')}</ul><p class="tiny">Written from the four papers of Oct 2024 to Aug 2026.</p>${sayBtn('sb')}</div>
      <h2>Topics, most asked first</h2><div class="conh"><span class="tiny">Questions in each paper</span>${stripHead}</div>
      ${T.map((t, i) => `<details class="tp"${i ? '' : ' open'}><summary><span class="cot"><b>${esc(t.t)}</b><span class="tiny">${sum(t) ? `${plural(sum(t), 'question')}${t.s ? ` · ${plural(t.s, 'sum')}` : ' · all theory'}` : 'not asked in these six papers'}</span></span>${strip(k => t.c[S.p.findIndex(p => p[0] === k)])}</summary>
        <div class="tpb">${t.tip.length ? `<div class="tiny">How it is asked</div>${t.tip.map(x => `<p>${x}</p>`).join('')}` : ''}${t.con.length ? `<div class="tiny">Ideas that repeat</div><div>${t.con.map(c => `<a class="chip ref" href="#ask-${c}">${esc(D.n[c].t)} · ${D.n[c].pp} papers</a>`).join('')}</div>` : ''}
        <div class="row"><a class="btn sm go" href="#u${n}-${t.i}-read">${ic('book-open-text')} Read</a>${sum(t) ? `<a class="btn sm" href="#u${n}-${t.i}-tn">${ic('circle-help')} Past questions</a>` : ''}</div></div></details>`).join('')}
      <div class="row nx">${n > 1 ? `<a class="btn sm" href="#strat-${n - 1}">‹ Unit ${n - 1}</a>` : '<span></span>'}${n < 10 ? `<a class="btn sm" href="#strat-${n + 1}">Unit ${n + 1} ›</a>` : ''}</div>`;
    scrollTo(0, 0);
  }

  /* =====================================================================================
     MY CLASS: short notes of the recorded classes, each with the real questions on the same ideas
     ===================================================================================== */
  const CT = ls.get('tn-cls', {});
  const clsNm = c => /^\d/.test(c.no) ? (/\D/.test(c.no) ? 'Classes ' : 'Class ') + c.no : c.no;
  const clsNo = c => { const d = c.no.match(/\d+/g); return d.length > 1 ? d[0] + '–' + d[d.length - 1] : d[0]; };
  const video = (c, v, h) => { const [H, M] = (h || '0:00').split(':'), t = H * 60 + +M; return `https://drive.google.com/file/d/${c.v[v - 1][1]}/view${t ? `?t=${t}m0s` : ''}`; };
  const pdfUrl = id => `https://drive.google.com/file/d/${id}/view`;
  const out = 'target="_blank" rel="noopener"';
  // the classes that taught one syllabus topic, shown on the topic page
  const classLinks = async (n, id) => { const D = await classes(), k = `${n}-${id}`; if (!D) return ''; const L = D.s.flatMap(s => s.k.filter(c => c.it.some(i => i[0] === k)).map(c => [s, c])); return L.length ? `<div class="row clk"><span class="tiny">${ic('graduation-cap')} Your class on this:</span>${L.map(([s, c]) => `<a class="chip ref" href="#class-${c.id}">${esc(s.n)}, ${clsNm(c).toLowerCase()}</a>`).join('')}</div>` : ''; };

  async function vClass(id) {
    setNav('menu'); const D = await classes(); if (!D) { main.innerHTML = `<div class="card">Your class notes could not be loaded. Check your connection and try again.</div>`; return; }
    const A = D.s.flatMap(s => s.k.map(c => ({ s, c }))), k = A.findIndex(x => x.c.id === id); if (k >= 0) return classPage(D, A, k);
    const done = A.filter(x => CT[x.c.id]).length, nx = A.find(x => !CT[x.c.id]), qs = new Set(A.flatMap(x => x.c.r)).size;
    const row = (s, c) => `<a class="cr" href="#class-${c.id}"><span class="n${CT[c.id] ? ' on' : ''}">${CT[c.id] ? ic('circle-check') : clsNo(c)}</span><span class="t"><b>${esc(c.t)}</b><span class="tiny">${/^\d/.test(c.no) ? esc(c.len) + ' · ' : ''}${plural(c.r.length, 'past question')}${CT[c.id] ? ' · understood' : ''}</span></span><span aria-hidden="true">›</span></a>`;
    const box = s => { const d = s.k.filter(c => CT[c.id]).length; return `<div class="card" style="--c:${s.c};--u:${s.c}"><div class="pph"><h2>${esc(s.n)}</h2><span class="tiny">${d} of ${s.k.length} understood</span></div><p class="small muted">${esc(s.d)}</p><div class="bar"><i style="width:${d / s.k.length * 100}%"></i></div>${s.k.map(c => row(s, c)).join('')}</div>`; };
    main.innerHTML = `<div class="card hero"><h1>${ic('graduation-cap')} My class</h1><p id="clh">Short notes of your recorded classes, in easy words. Each one has the real TNPSC questions on the same ideas. Read it, answer the questions, then tick it.</p>
        <div class="tiles"><div><b>${A.length}</b>lessons</div><div><b>${done}</b>understood</div><div><b>${qs}</b>real questions</div><div><b>${A.reduce((a, x) => a + x.c.e.length, 0)}</b>short sums</div></div>
        <div class="row" style="margin-top:12px">${nx ? `<a class="btn sm" href="#class-${nx.c.id}">${ic('play')} ${done ? 'Next' : 'Start'}: ${esc(nx.c.t)}</a>` : ''}${sayBtn('clh')}</div></div>
      <div class="cols"><div>${D.s.filter((_, i) => i < 2).map(box).join('')}</div><div>${D.s.filter((_, i) => i > 1).map(box).join('')}</div></div>
      <a class="item" href="#classes" style="--u:var(--brand)"><span class="n">${ic('video')}</span><span class="t"><b>All coaching classes on the site</b><span class="tiny">The full list with dates, and your notes folder</span></span><span aria-hidden="true">›</span></a>`;
    scrollTo(0, 0);
  }

  async function classPage(D, A, k) {
    const { s, c } = A[k], prev = A[k - 1], next = A[k + 1], L = await papers(), C = await conc(), two = s.id !== 'ap', many = c.v.length > 1;
    const Q = c.r.map(r => { const [p, n] = r.split('-'), pp = L.find(x => x.id === p), [u, id] = pp.o[n - 1], v = C.q[r]; return { r, u, id, y: pp.name, nm: `${pp.name} Q${n}`, t: v ? v[2] : D.x[r], k: v ? (v[5] === 'S' ? 'sum' : 'theory') : '' }; });
    const sums = Q.filter(q => q.k === 'sum').length, yrs = {}; Q.forEach(q => { const y = q.y.slice(-4), g = y > 2023 ? 'in ' + y : '2017 to 2023'; yrs[g] = (yrs[g] || 0) + 1; });
    const time = (v, h) => h ? `<a class="tm" href="${video(c, v, h)}" ${out} aria-label="Open the video${many ? ' part ' + v : ''} at ${h}">${ic('play')} ${many ? `Part ${v} · ` : ''}${h}</a>` : '';
    main.innerHTML = `${crumbs(['#class', 'My class'], [0, `${s.n}, ${clsNm(c).toLowerCase()}`])}
      <div class="card hero"><div class="tiny" style="color:inherit;opacity:.9">${esc(s.n)} · ${clsNm(c)}${/^\d/.test(c.no) ? ' · ' + esc(c.len) : ''}</div><h1>${esc(c.t)}</h1><p>${plural(Q.length, 'real question')} on these ideas${two ? `: ${Q.length - sums} theory, ${plural(sums, 'sum')}` : ' in the Paper I papers'}.</p>
        ${two ? `<div class="conh light">${stripHead}${stripRefs(c.r)}</div>` : `<div class="tiles">${Object.entries(yrs).map(([y, n]) => `<div><b>${n}</b>${y}</div>`).join('')}</div>`}</div>
      <div class="row">${c.v.map(([l], i) => `<a class="btn" href="${video(c, i + 1)}" ${out}>${ic('video')} ${many ? esc(l) : 'Watch the class'}</a>`).join('')}${c.b.map(([l, id]) => `<a class="btn" href="${pdfUrl(id)}" ${out}>${ic('file-text')} ${esc(l)}</a>`).join('')}</div>
      <div class="card hook big">${ic('lightbulb')} <span>${c.w}</span></div>
      <div class="cols"><div>
        <div class="card"><div id="kp">${c.p.map(([v, h, t, P]) => `<div class="ch"><h3>${t}</h3>${time(v, h)}</div><ul>${P.map(x => `<li>${x}</li>`).join('')}</ul>`).join('')}</div>${sayBtn('kp')}${c.v.length ? '<p class="tiny">The time opens your video in Drive. If it starts from the beginning, move to that minute.</p>' : ''}</div>
        <div class="card"><h3>Formulas to write down</h3>${c.f.map(f => `<div class="ff2">${f}</div>`).join('')}</div>
        <div class="card"><h3>Try these sums</h3><p class="tiny">Do each one on paper first. Then tap to see the answer.</p>${c.e.map(([q, a]) => `<details class="ex"><summary>${q}</summary><p>${a}</p></details>`).join('')}</div>
      </div><div>
        <div class="card"><h3>${ic('target')} How TNPSC asks it</h3><p id="ct">${c.tip}</p>${c.con.length ? `<div class="tiny">Ideas from this class that came again and again</div><div>${c.con.map(n => `<a class="chip ref" href="#ask-${n}">${esc(C.n[n].t)} · ${C.n[n].pp} papers</a>`).join('')}</div>` : ''}<div class="row" style="margin-top:10px">${sayBtn('ct')}</div></div>
        <div class="card"><h3>${ic('circle-help')} The real questions</h3><p class="tiny">Can you answer them after the class? Tap one to open it in its paper.</p><details class="ql"${Q.length < 12 || innerWidth > 899 ? ' open' : ''}><summary>${plural(Q.length, 'question')}</summary>${Q.map(q => `<a class="qa" href="#pyq-${q.r}"><span class="qr">${q.nm}</span><span class="qt2">${two ? esc(q.t) : q.t}${q.k ? `<span class="tiny">${q.k}</span>` : ''}</span></a>`).join('')}</details>
          <div class="row" style="margin-top:12px"><button class="btn go" id="cq">${ic('circle-help')} Answer them here</button><button class="btn" id="cx">${ic('timer')} Test with the clock · ${Q.length < 2 ? '54 s' : Math.round(Q.length * 0.9) + ' min'}</button></div></div>
        <label class="card okl"><input type="checkbox" id="ck"${CT[c.id] ? ' checked' : ''}><span class="okb">${ic('circle-check')}</span><span><b>I understood this class</b><small id="cks"></small></span></label>
        <div class="card"><h3>${ic('book-open-text')} Read more in the syllabus</h3>${c.it.map(([i, t]) => `<a class="lk" href="#u${i}-read"><span><b>${esc(t)}</b><span class="tiny">Unit ${i.split('-')[0]}</span></span>›</a>`).join('')}</div>
      </div></div><div id="cql"></div>
      <div class="row nx">${prev ? `<a class="btn sm" href="#class-${prev.c.id}">‹ ${esc(prev.c.t)}</a>` : '<span></span>'}${next ? `<a class="btn sm" href="#class-${next.c.id}">${esc(next.c.t)} ›</a>` : ''}</div>`;
    const say2 = () => { const n = A.filter(x => CT[x.c.id]).length; $('#cks').textContent = CT[c.id] ? `Ticked on ${new Date(CT[c.id]).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' })}. ${n} of ${A.length} lessons done.` : 'Tick it when you can answer the questions.'; }; say2();
    $('#ck').onchange = e => { if (e.target.checked) CT[c.id] = Date.now(); else delete CT[c.id]; ls.set('tn-cls', CT); say2(); toast(e.target.checked ? 'மிக நன்று! Lesson done.' : 'Tick removed'); };
    $('#cq').onclick = async e => { e.currentTarget.disabled = true; await load(Q.map(q => q.u)); $('#cql').innerHTML = `<h2>Answer them here</h2>${Q.map(q => `<div class="rq"><div class="small rqh"><b>${q.nm}</b></div>${qCard(UD[q.u], q.id, { bare: true })}</div>`).join('')}`; restore(); $('#cql').scrollIntoView(); };
    $('#cx').onclick = e => { if (X && !confirm(`Your unfinished exam (${X.name}) will be removed. Start this test?`)) return; e.currentTarget.disabled = true; begin({ id: 'cls-' + c.id, name: 'Class test · ' + c.t, q: shuffle(Q.map(q => [q.u, q.id])), min: Q.length * 0.9, md: localStorage.getItem('tn-mode') || 'real' }); };
    scrollTo(0, 0);
  }

  return { vExam, vStart, vRun, vResult, vPyq, vAsk, vIdea, vStrat, vStratUnit, vClass, classLinks, modeTiles, resumeCard, begin, leave, left, running: () => X, resRow, results, saveResults, qTabs, refA, seg, pick, modePick, pager, onPage, papers, mins, secs, mk };
};
