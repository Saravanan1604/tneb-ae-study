/* TNPSC AE app: the menu that slides in from the right, my marks, the second brain log, settings, exam pattern, wrong answers.
   Loaded before app.js. app.js calls TN_MENU(helpers) and adds these routes:
   #marks  #wrong  #facts  #set  #help
   Kept on this device only: tn-brain (address of the private notes the marks are saved to), tn-size (question text size). */
window.TN_MENU = H => {
  const { $, $$, main, esc, get, toast, ic, sayBtn, units, unit, UD, qCard, setNav, crumbs, P, TV, route, theme } = H;
  const { mins, secs, mk, seg, pick, results } = TV;
  const LSG = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const day = d => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });

  /* =====================================================================================
     THE MENU
     ===================================================================================== */
  const GROUPS = [
    ['Exam hall', [['#exam', 'clipboard-check', 'Paper II real papers'], ['#exam-p1', 'files', 'Paper I real papers'], ['#exam-new', 'shuffle', 'New paper, real pattern'], ['#exam-rep', 'repeat', 'Repeated ideas test'],
      ['#mock', 'timer', 'Make my own test'], ['#marks', 'trophy', 'My marks'], ['#facts', 'info', 'Exam pattern and rules']]],
    ['Past questions', [['#ask', 'search', 'Which question asked'], ['#pyq', 'files', 'By paper and year'], ['#tnq', 'circle-help', 'By topic'], ['#wrong', 'circle-x', 'My wrong answers']]],
    ['Study', [['#units', 'book-open', 'Syllabus, all units'], ['#class', 'graduation-cap', 'My class'], ['#strat', 'target', 'Topic strategy'], ['#plan', 'calendar-check', '11-week study plan'],
      ['#weight', 'chart-column', 'How deep to study'], ['#tricks', 'lightbulb', 'Formula mind maps'], ['#notes', 'notebook-pen', 'Key point sheets']]],
    ['This app', [['#me', 'trending-up', 'My progress'], ['#set', 'settings', 'Settings'], ['#help', 'circle-help', 'How to use this app']]]
  ];
  const wrap = document.createElement('div');
  wrap.innerHTML = '<div class="mscrim" id="mscrim"></div><aside class="mdr" id="mdr" role="dialog" aria-modal="true" aria-label="Menu" tabindex="-1" inert></aside>';
  document.body.append(...wrap.children);
  const dr = $('#mdr'), btn = $('#mbtn'), rest = () => [$('header.top'), main, $('nav.bot')];
  let on = false, TOP = null;

  const here = h => { const c = location.hash || '#home'; return h === c || (h === '#class' && c === '#classes') || (h !== '#exam' && c.startsWith(h + '-')); };
  function topCard() {
    const X = TV.running(), R = results();
    if (X) return `<a class="mtop" href="#run"><b class="mi">${ic('play')}</b><span><b>${TV.left() <= 0 && X.ck ? 'Time is over' : 'Continue your exam'}</b><small>${esc(X.name)}${X.ck ? ` · ${TV.left() > 0 ? mins(TV.left()) + ' left' : 'see your marks'}` : ''}</small></span></a>`;
    if (!R.length) return `<a class="mtop" href="#exam-a26"><b class="mi">${ic('clipboard-check')}</b><span><b>Take your first exam</b><small>Aug 2026 paper · 200 questions, 3 hours</small></span></a>`;
    return `<a class="mtop" href="#marks"><b class="mi">${ic('trophy')}</b><span><b>${mk(R[0].r)} of ${R[0].n * 1.5} marks</b><small>Last exam: ${esc(R[0].nm)} · ${day(R[0].d)}</small></span></a>`;
  }
  async function build() {
    const I = await units(), un = I.units.filter(u => u.ready);
    dr.innerHTML = `<div class="mh"><i>AE</i><b>TNPSC AE</b><button class="ib" id="mth" aria-label="Day or night mode">${ic(theme() === 'night' ? 'sun' : 'moon')}</button><button class="ib" id="mx" aria-label="Close the menu">${ic('x')}</button></div>
      ${topCard()}${GROUPS.slice(0, 3).map(grp).join('')}
      <h4>Units</h4>${un.map(u => `<details class="mu" data-n="${u.n}" style="--c:${u.col}"><summary><i></i><span>${esc(u.n > 10 ? short(u) : `${u.n}. ${u.name}`)}</span><em></em><span class="bar"><i style="width:0"></i></span></summary><div class="mul"></div></details>`).join('')}
      ${grp(GROUPS[3])}`;
    $('#mx').onclick = () => hide(); $('#mth').onclick = () => { theme(theme() === 'night' ? 'day' : 'night'); $('#mth').innerHTML = ic(theme() === 'night' ? 'sun' : 'moon'); };
    dr.querySelectorAll('.mu').forEach(d => { d.ontoggle = () => { if (d.open && !d.dataset.f) { d.dataset.f = 1; topics(d); } }; });
    bars(un);
  }
  const grp = ([t, L]) => `<h4>${t}</h4>${L.map(([h, i, n]) => `<a class="mi1" href="${h}"${here(h) ? ' aria-current="page"' : ''}>${ic(i)}<span>${n}</span>${h === '#wrong' ? '<em id="mwr"></em>' : ''}</a>`).join('')}`;
  const short = u => ({ 11: 'Paper I · Aptitude', 12: 'Paper I · General Studies', 13: 'Paper I · தமிழ்' })[u.n] || u.name;
  async function topics(d) {
    const n = +d.dataset.n, box = d.querySelector('.mul'); box.innerHTML = '<span class="tiny">Opening…</span>';
    const L = n <= 10 ? (TOP ||= await get('data/strategy.json')).u[n - 1].t.map(t => [t.i, t.t]) : (await unit(n)).items.map(i => [i.id, i.title]);
    box.innerHTML = `<div class="muq"><a href="#u${n}">Unit page</a><a href="#tnq-${n}">Questions</a>${n <= 10 ? `<a href="#strat-${n}">Strategy</a>` : ''}<a href="#mock-${n}">Test</a></div>${L.map(([i, t]) => `<a class="mt1" href="#u${n}-${i}-read">${esc(t)}</a>`).join('')}`;
  }
  // how much of each unit is answered; the unit files are fetched after the menu is on the screen
  async function bars(L) {
    let w = 0;
    for (const u of L) {
      const U = await unit(u.n).catch(() => null); if (!U || !on) return;
      const q = Object.keys(U.Q), a = q.filter(id => P.a[id]).length, d = dr.querySelector(`.mu[data-n="${u.n}"]`), p = Math.round(a / q.length * 100); if (!d) return;
      w += q.filter(id => P.a[id] && !P.a[id][0]).length; d.querySelector('em').textContent = a && !p ? '<1%' : p + '%'; d.querySelector('.bar i').style.width = p + '%';
    }
    const e = $('#mwr'); if (e && w) e.textContent = w;
  }
  async function show() {
    if (on) return; on = true; await build(); if (!on) return;
    document.body.classList.add('menu-on'); dr.inert = false; rest().forEach(e => { e.inert = true; }); btn.setAttribute('aria-expanded', 'true'); dr.scrollTop = 0; dr.focus({ preventScroll: true });
    history.pushState({ menu: 1 }, '');   // so the phone's Back button closes the menu first
    const c = dr.querySelector('.mi1[aria-current]'); if (c && c.offsetTop > dr.clientHeight - 80) dr.scrollTop = c.offsetTop - 200;
  }
  function shut() { on = false; document.body.classList.remove('menu-on'); dr.inert = true; rest().forEach(e => { e.inert = false; }); btn.setAttribute('aria-expanded', 'false'); }
  function hide() { if (!on) return; shut(); btn.focus({ preventScroll: true }); if (history.state && history.state.menu) history.back(); }
  btn.onclick = () => on ? hide() : show(); $('#mscrim').onclick = hide;
  addEventListener('popstate', () => { if (on) { shut(); btn.focus({ preventScroll: true }); } });
  addEventListener('keydown', e => { if (e.key === 'Escape' && on) hide(); });
  dr.addEventListener('click', e => { const a = e.target.closest('a'); if (!a) return; e.preventDefault(); const h = a.getAttribute('href'); if (h === location.hash) return hide(); shut(); history.replaceState(null, '', h); route(); });
  let sx = 0, sy = 0; dr.addEventListener('touchstart', e => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
  dr.addEventListener('touchend', e => { const t = e.changedTouches[0]; if (t.clientX - sx > 70 && Math.abs(t.clientY - sy) < 60) hide(); }, { passive: true });

  /* =====================================================================================
     MY MARKS, AND THE LOG TO MY SECOND BRAIN
     A result r: k id nm d(ate) n r(ight) e s(kipped) t(ime) p(aper) md(mode) u{unit:[right,total]} wr{paper:[wrong question numbers]} lg(logged on)
     ===================================================================================== */
  const isII = r => r.n === 200 && (r.p === 'II' || r.p === 'M'), isI = r => r.n === 200 && r.p === 'I';
  const bc = r => r.u ? [11, 12].reduce((a, n) => a + (r.u[n] ? r.u[n][0] : 0), 0) : null;
  async function vMarks() {
    setNav('menu'); await TV.papers(); const R = results(), II = R.filter(isII), I1 = R.filter(isI), last = II[0], p1 = I1.find(r => bc(r) != null), fresh = R.filter(r => !r.lg);
    const best = II.length ? Math.max(...II.map(r => r.r)) : 0, T = II.slice(0, 8).reverse();
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'My marks'])}<div class="card hero"><h1>${ic('trophy')} My marks</h1>${R.length ? `<div class="tiles">
        <div><b>${last ? mk(last.r) : '–'}</b>last Paper II, of 300</div><div><b>${II.length ? mk(best) : '–'}</b>best, of 300</div><div><b>${R.length}</b>${R.length === 1 ? 'exam' : 'exams'} taken</div><div><b>${II.length ? secs(II.reduce((a, r) => a + r.t / Math.max(1, r.n - r.s), 0) / II.length) : '–'}</b>per answer</div></div>`
        : '<p>No exam yet. Take one and your marks will come here, paper by paper.</p>'}</div>
      ${R.length ? '' : `<a class="btn go big" href="#exam-a26">${ic('play')} Start with the Aug 2026 paper</a>`}
      ${last || p1 ? `<div class="card"><h3>${ic('target')} If this was the real exam</h3>${p1 && last ? `<div class="bigm"><b>${mk(last.r + bc(p1))}</b> of 450 marks</div><p class="small">Last Paper II ${mk(last.r)} of 300, and Paper I General Studies with Aptitude ${mk(bc(p1))} of 150.</p>`
        : `<p class="small">${last ? `Paper II: <b>${mk(last.r)}</b> of 300. Take one full Paper I to see your total out of 450.` : `Paper I General Studies with Aptitude: <b>${mk(bc(p1))}</b> of 150. Take one Paper II to see your total out of 450.`}</p>`}
        <p class="tiny">To be ranked you need at least 135 (SC, SC(A), ST, MBC/DC, BC, BCM) or 180 (others) of 450, and 60 of 150 in Tamil. Jobs go by rank, so aim well above it.</p>${last && !p1 ? `<a class="btn sm" href="#exam-p1">${ic('files')} Paper I papers</a>` : ''}</div>` : ''}
      ${T.length > 1 ? `<div class="card"><h3>${ic('trending-up')} Paper II, exam by exam</h3><p class="tiny">Marks out of 300, oldest first.</p><div class="mch">${T.map(r => `<a href="#result-${r.k}" title="${esc(r.nm)}: ${mk(r.r)} of 300"><b>${mk(r.r)}</b><i style="height:${Math.max(3, r.r / 200 * 120)}px"></i><span>${day(r.d)}</span></a>`).join('')}</div></div>` : ''}
      ${R.length ? `<div class="card logc"><b class="mi">${ic('brain')}</b><div><b>Second brain</b><p class="small">${fresh.length ? `${fresh.length === 1 ? '1 result is' : fresh.length + ' results are'} not saved there yet.` : 'All results are saved there.'}</p></div>${fresh.length ? '<button class="btn go" data-log="new">Save</button>' : ''}</div>
        <h2>All exams</h2>${R.map(r => TV.resRow(r)).join('')}` : ''}`;
  }

  const p2 = x => String(x).padStart(2, '0'), iso = d => { d = new Date(d); return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}`; };
  const full = r => r.nm + (r.p === 'I' || r.p === 'II' ? `, Paper ${r.p}` : ''), MD = { real: 'real exam clock', easy: 'practice clock', free: 'no clock' };
  const wrongOf = r => Object.entries(r.wr || {}).map(([p, L]) => `${p} ${L.slice().sort((a, b) => a - b).map(q => 'Q' + q).join(', ')}`).join('; ');
  const weakOf = (r, I) => Object.entries(r.u || {}).filter(([, v]) => v[1] > 2 && v[0] / v[1] < 0.6).sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]).slice(0, 4).map(([n, v]) => `${I.units.find(u => u.n === +n).name.replace(/^Paper I · /, '').replace(/ \(.*/, '')} ${v[0]}/${v[1]}`).join(', ');
  const counts = r => [r.r, r.n - r.r - r.e - r.s, r.e, r.s];
  const asText = (L, I) => 'Log this in my second brain (TNPSC AE marks):\n' + L.map(r => { const c = counts(r), w = wrongOf(r), k = weakOf(r, I);
    return `- ${iso(r.d)} | ${full(r)} (${r.n} questions, ${MD[r.md] || 'clock'}) | ${mk(r.r)}/${r.n * 1.5} marks | ${c[0]} right, ${c[1]} wrong, ${c[2]} not known, ${c[3]} blank | ${mins(r.t)}${k ? ` | weak: ${k}` : ''}${w ? ` | wrong: ${w}` : ''}`; }).join('\n');
  const asNote = (L, I, short) => `---\ntags: [inbox, tnpsc, study]\ntype: inbox\nupdated: ${iso(Date.now())}\npurpose: 'TNPSC AE marks from the study app, to be filed in the study log.'\n---\n# TNPSC AE marks, ${iso(L[0].d)}\n\n| Date | Paper | Clock | Marks | Right | Wrong | Not known | Blank | Time |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n`
    + L.map(r => `| ${iso(r.d)} | ${full(r)} | ${MD[r.md] || ''} | ${mk(r.r)} / ${r.n * 1.5} | ${counts(r).join(' | ')} | ${mins(r.t)} |`).join('\n') + '\n'
    + L.map(r => { const w = wrongOf(r), k = weakOf(r, I); return (k || w) ? `\n## ${full(r)}\n${k ? `- Weak: ${k}\n` : ''}${w && !short ? `- Wrong: ${w}\n` : ''}` : ''; }).join('');
  const brain = () => LSG('tn-brain') || (location.hostname.endsWith('.github.io') ? location.hostname.split('.')[0] + '/second-brain' : '');
  const okRepo = s => /^[\w.-]+\/[\w.-]+$/.test(s);
  function ghUrl(L, I) {
    const d = new Date(), name = `TNPSC-AE-marks-${iso(d)}-${p2(d.getHours())}${p2(d.getMinutes())}.md`;
    const f = short => `https://github.com/${brain()}/new/main/00-Inbox?filename=${name}&value=${encodeURIComponent(asNote(L, I, short))}`;
    return f().length < 7500 ? f() : f(1);
  }
  const DLG = document.createElement('dialog'); DLG.className = 'xdlg ldlg'; document.body.append(DLG);
  async function logDlg(k) {
    const I = await units(), all = results(), L = k === 'new' ? all.filter(r => !r.lg).slice(0, 12) : all.filter(r => r.k === +k); if (!L.length) return;
    const txt = asText(L, I), done = () => { L.forEach(r => { r.lg = Date.now(); }); TV.saveResults(all); DLG.close(); if (/^#(marks|result)/.test(location.hash)) route(); };
    // the app cannot see the private notes, so a result counts as saved only when he says so
    const sure = how => { DLG.innerHTML = `<h2>${ic('brain')} Is it in your notes now?</h2><p class="small">${how}</p><div class="row"><button class="btn" id="lnn">Not yet</button><button class="btn go" id="lyy">Yes, saved</button></div>`; $('#lnn').onclick = () => DLG.close(); $('#lyy').onclick = done; };
    DLG.innerHTML = `<h2>${ic('brain')} Save to my second brain</h2><pre>${esc(txt.split('\n').slice(1).join('\n'))}</pre>
      <button class="btn go big" id="lgh">${ic('cloud-upload')} Save in my notes on GitHub</button><p class="tiny">GitHub opens with this note already written. Press “Commit changes” there. Sign in first if it asks. The note is also copied, so you can paste it if the page opens empty.</p>
      <div id="lad" hidden><label class="small">Address of your notes (name/repo)<input id="lin" class="inp" value="${esc(brain())}" placeholder="name/second-brain" autocapitalize="off" autocomplete="off" spellcheck="false"></label></div>
      <div class="row">${navigator.share ? `<button class="btn" id="lsh">${ic('share-2')} Send to Claude</button>` : ''}<button class="btn" id="lcp">${ic('copy')} Copy</button><button class="btn" id="lno">Close</button></div>`;
    const ad = () => { if (okRepo(brain())) return true; $('#lad').hidden = false; $('#lin').focus(); toast('Type the address of your notes first, like name/second-brain.'); return false; };
    $('#lin').onchange = e => { const v = e.target.value.trim(); if (okRepo(v)) localStorage.setItem('tn-brain', v); };
    $('#lgh').onclick = () => { if (!ad()) return; navigator.clipboard && navigator.clipboard.writeText(asNote(L, I)).catch(() => {}); open(ghUrl(L, I), '_blank', 'noopener'); sure('Press “Commit changes” on the GitHub page that opened, then come back here.'); };
    if ($('#lsh')) $('#lsh').onclick = () => navigator.share({ text: txt }).then(() => sure('Claude will add it to your notes. Press Yes when it says it is done.')).catch(() => {});
    $('#lcp').onclick = () => navigator.clipboard.writeText(txt).then(() => sure('Copied. Paste it in your notes, or send it to Claude.')).catch(() => toast('Could not copy here. Use the GitHub button.'));
    $('#lno').onclick = () => DLG.close(); DLG.showModal();
  }
  DLG.onclick = e => { if (e.target === DLG) DLG.close(); };
  main.addEventListener('click', e => { const b = e.target.closest('[data-log]'); if (b) logDlg(b.dataset.log); });

  /* =====================================================================================
     WRONG ANSWERS · EXAM PATTERN · SETTINGS · HOW TO USE
     ===================================================================================== */
  const W = { u: 0, p: 0 };
  async function vWrong() {
    setNav('menu'); main.innerHTML = '<div class="card">Finding your wrong answers…</div>';
    const I = await units(), R = I.units.filter(u => u.ready); await Promise.all([...R.map(u => unit(u.n)), unit('me')]); if (location.hash !== '#wrong') return;
    const all = [...R.map(u => u.n), 'me', 'mm', 'mh'].flatMap(k => Object.keys(UD[k].Q).filter(id => P.a[id] && !P.a[id][0]).map(id => ({ k, id, u: typeof k === 'number' ? k : UD[k].Q[id].u, t: P.a[id][2] || 0 }))).sort((a, b) => b.t - a.t);
    const us = [...new Set(all.map(x => x.u))].sort((a, b) => a - b), nm = n => R.find(u => u.n === n).name; if (!us.includes(W.u)) W.u = 0;
    const draw = top => {
      const Z = all.filter(x => !W.u || x.u === W.u), n = Math.max(1, Math.ceil(Z.length / 15)); W.p = Math.min(W.p, n - 1);
      $('#wl').innerHTML = Z.slice(W.p * 15, W.p * 15 + 15).map(x => qCard(UD[x.k], x.id)).join('') + TV.pager(W.p, n); TV.onPage(p => { W.p = p; draw(1); }); if (top) $('#wl').scrollIntoView();
    };
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'My wrong answers'])}<h1>My wrong answers</h1>${all.length ? `<p class="muted" id="wi">${all.length} to win back, newest first. Answer again: when it is right, it leaves this list.</p>
      <div class="row">${sayBtn('wi')}<a class="btn go" href="#mock-w">${ic('timer')} Test me on these</a></div>
      <div class="flt"><label>Unit <select id="wu"><option value="0">All units (${all.length})</option>${us.map(n => `<option value="${n}"${n === W.u ? ' selected' : ''}>${n <= 10 ? n + ' · ' : ''}${esc(nm(n))} (${all.filter(x => x.u === n).length})</option>`).join('')}</select></label></div><div id="wl"></div>`
      : `<div class="card"><p>No wrong answers yet. When you miss a question, it waits here for you.</p><a class="btn go" href="#exam">${ic('clipboard-check')} Take an exam</a></div>`}`;
    if (all.length) { $('#wu').onchange = e => { W.u = +e.target.value; W.p = 0; draw(); }; draw(); }
  }

  function vFacts() {
    setNav('menu');
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Exam pattern and rules'])}<div class="card hero"><h1>${ic('info')} Exam pattern and rules</h1><p id="fa">Two papers. Paper two is your subject: 200 questions, 300 marks, 3 hours, on a computer. Paper one is Tamil, General Studies and Aptitude: 200 questions in 3 hours on an OMR sheet. Rank is out of 450.</p>${sayBtn('fa')}</div>
      <div class="card"><h3>${ic('clipboard-check')} Papers, marks and time</h3><div class="tw"><table><tr><th>Paper</th><th>Questions</th><th>Marks</th><th>Time</th></tr>
        <tr><td><b>Paper II</b><br>Electrical and Electronics (400), computer test</td><td>200</td><td><b>300</b></td><td>3 hours</td></tr>
        <tr><td><b>Paper I, Part A</b><br>Tamil eligibility, OMR</td><td>100</td><td>150, pass at 60</td><td rowspan="2">3 hours for both parts</td></tr>
        <tr><td><b>Paper I, Part B and C</b><br>General Studies 75, Aptitude 25</td><td>100</td><td><b>150</b></td></tr></table></div>
        <ul class="small"><li>Every question is <b>1½ marks</b>. The time works out to <b>54 seconds</b> a question.</li><li>Rank marks: Paper II 300 + Paper I Part B and C 150 = <b>450</b>. Tamil is only a pass test.</li><li>Minimum to be ranked: <b>135</b> (SC, SC(A), ST, MBC/DC, BC, BCM) or <b>180</b> (others).</li></ul></div>
      <div class="cols"><div class="card"><h3>${ic('timer')} Paper II, computer test</h3><ul class="small" id="fb"><li>One question at a time. Mouse only.</li><li>An answer counts only after Save and Next.</li><li>You can skip, go back and mark for review.</li><li>Clock at the top right. The test closes by itself at the end.</li><li>Fifth option E, Answer not known, gives no marks.</li><li>No calculator, no log table.</li></ul>${sayBtn('fb')}</div>
      <div class="card"><h3>${ic('files')} Paper I, OMR sheet</h3><ul class="small" id="fc"><li>Leave no circle blank: each blank question cuts half a mark.</li><li>If you do not know, darken E.</li><li>The notification does not mention a minus mark for a wrong answer, so a good guess is better than E.</li><li>Come one hour early. Gates close 30 minutes before the start.</li></ul>${sayBtn('fc')}</div></div>
      <div class="card"><h3>${ic('calendar-check')} Dates</h3><ul class="small"><li>Apply online by <b>6 Jan 2027, 11:59 PM</b>.</li><li>Correction window: 10 to 12 Jan 2027.</li><li>Exam date: <b>not announced yet</b>. Watch tnpsc.gov.in.</li></ul><p class="tiny">From TNPSC Notification 14/2026.</p></div>
      <h2>Questions in each unit</h2><div class="card" id="fu"></div><a class="btn go" href="#exam">${ic('clipboard-check')} Go to the exams</a>`;
    units().then(I => { const L = I.units.filter(u => u.n <= 10); if ($('#fu')) $('#fu').innerHTML = L.map(u => `<a class="mtr" href="#u${u.n}"><span class="mt">${u.n}. ${esc(u.name)}</span><span class="mv"><b>${u.q}</b> · ${mk(u.q)} marks</span><span class="bar"><i style="width:${u.q / 30 * 100}%"></i></span></a>`).join(''); });
  }

  const SZ = { n: 'Normal', l: 'Large', x: 'Very large' }, size = v => { if (v) localStorage.setItem('tn-size', v); const s = LSG('tn-size') || 'n'; document.documentElement.dataset.size = s; return s; }; size();
  function vSet() {
    setNav('menu');
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Settings'])}<h1>Settings</h1>
      <div class="card"><h3>${ic('sun')} Screen</h3>${seg('st', [['day', 'Day'], ['night', 'Night']], theme())}<h3>${ic('a-large-small')} Question text</h3>${seg('sz', Object.entries(SZ), size())}</div>
      <div class="card"><h3>${ic('volume-2')} Read-aloud speed</h3><input type="range" min="0.7" max="1.3" step="0.05" value="${LSG('tn-rate') || 0.95}" id="rate" aria-label="Read-aloud speed" style="width:100%;min-height:44px"><p id="sv" class="small">Induction motor slip is synchronous speed minus rotor speed, by synchronous speed.</p>${sayBtn('sv')}</div>
      <div class="card"><h3>${ic('brain')} Second brain</h3><p class="small">After an exam you can save your marks in your private notes on GitHub. This is the address the app opens. Your marks go there only when you press Commit.</p>
        <label class="small">Address of your notes (name/repo)<input id="sb" class="inp" value="${esc(brain())}" placeholder="name/second-brain" autocapitalize="off" autocomplete="off" spellcheck="false"></label></div>
      <div class="card"><h3>${ic('triangle-alert')} Start again</h3><p class="small">Clears your answers and exam marks on this device. Your study plan and class ticks stay.</p><button class="btn" id="reset">Clear my answers and marks</button></div>`;
    $$('input[name="st"]').forEach(e => { e.onchange = () => theme(e.value); }); $$('input[name="sz"]').forEach(e => { e.onchange = () => size(e.value); });
    $('#rate').onchange = e => localStorage.setItem('tn-rate', e.target.value);
    $('#sb').onchange = e => { const v = e.target.value.trim(); if (okRepo(v)) { localStorage.setItem('tn-brain', v); toast('Saved.'); } else toast('Write it like name/repo.'); };
    $('#reset').onclick = () => { if (confirm('Clear all your answers and exam marks on this device? This cannot be undone.')) { ['tn-p', 'tn-exams', 'tn-exam'].forEach(k => localStorage.removeItem(k)); location.hash = '#home'; location.reload(); } };
  }
  function vHelp() {
    setNav('menu');
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'How to use this app'])}<h1>How to use this app</h1><div class="card"><ol class="see" id="hu"><li><span class="tiny">Study a topic</span><b>Open a unit, read the topic, then answer its TNPSC questions.</b></li><li><span class="tiny">See the pattern</span><b>“Which question asked” shows every real question on a word, and the ideas that repeat.</b></li>
      <li><span class="tiny">Once a week</span><b>Take one full paper as a real exam. The result shows which topics to read first.</b></li><li><span class="tiny">On the bus or in a shift break</span><b>Press Read aloud, or do 10 questions with “Make my own test”.</b></li><li><span class="tiny">No network</span><b>Open a unit and press “Save this unit for offline”.</b></li><li><span class="tiny">After an exam</span><b>Press “Save to second brain” to keep the marks in your notes.</b></li></ol>${sayBtn('hu')}</div>`;
  }

  return { vMarks, vWrong, vFacts, vSet, vHelp, close: () => { if (on) shut(); } };
};
