/* TNPSC AE · EEE (Code 400) – a separate study app. Vanilla JS, no build step.
   Data: data/units.json (all 10 units) + data/uNN.json (one per unit, made by tools/tnpsc/app_data.py).
   Views (hash): #home  #units  #u5  #u5-d3[-warm|-read|-tn|-tneb|-gate|-ese]  #tnq[-tneb]  #tnq-5[-gate]  #mock  #me  #notes (discussion key points)  #classes (Pyramid coaching class list)  #weight[-5] (past-paper weightage map)  #plan (11-week study plan)  #tricks[-5] (formula family mind maps)
   Exams, past papers by year, "which question asked", strategy and class pages are in exams.js (TN_VIEWS). The right-side menu, marks, second brain log and settings are in menu.js (TN_MENU). */
(() => {
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const main = $('#main');
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const md = s => String(s || '').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  const get = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); });
  const toast = m => { $$('.toast').forEach(t => t.remove()); const t = document.createElement('div'); t.className = 'toast'; t.textContent = m; document.body.append(t); setTimeout(() => t.remove(), 2600); };
  const LET = 'ABCD';
  const EXN = { TNPSC: ['tn', 'TNPSC'], TNEB: ['tneb', 'TNEB'], GATE: ['gate', 'GATE 1-mark'], ESE: ['ese', 'ESE'], APGENCO: ['ese', 'APGENCO'], MODEL: ['md', 'Practice paper'] };

  /* ---------- icons (Lucide, ISC licence; inline so they work offline) ---------- */
  const ICONS = {
    'house': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    'book-open': '<path d="M12 5v16"/><path d="M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"/>',
    'circle-help': '<circle cx="12" cy="12" r="10"/><path d="M9 9.5a3 2.5 0 0 1 6 0c0 2-2 2-3 3.5"/><path d="M12 17h.01"/>',
    'timer': '<line x1="10" x2="14" y1="2" y2="2"/><line x1="12" x2="15" y1="14" y2="11"/><circle cx="12" cy="14" r="8"/>',
    'trending-up': '<path d="M16 7h6v6"/><path d="m22 7-8.5 8.5-5-5L2 17"/>',
    'moon': '<path d="M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    'volume-2': '<path d="M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"/><path d="M16 9a5 5 0 0 1 0 6"/><path d="M19.364 18.364a9 9 0 0 0 0-12.728"/>',
    'book-marked': '<path d="M10 2v7.751a.25.25 0 0 0 .407.195l2.28-1.834a.5.5 0 0 1 .627 0l2.28 1.834A.25.25 0 0 0 16 9.751V2"/><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/>',
    'triangle-alert': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    'lightbulb': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    'book-open-text': '<path d="M12 5v16"/><path d="M16 13h2"/><path d="M16 9h2"/><path d="M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"/><path d="M6 13h2"/><path d="M6 9h2"/>',
    'chart-column': '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'file-text': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    'flame': '<path d="M12 3q1 4 4 6.5t3 5.5a1 1 0 0 1-14 0 5 5 0 0 1 1-3 1 1 0 0 0 5 0c0-2-1.5-3-1.5-5q0-2 2.5-4"/>',
    'notebook-pen': '<path d="M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4"/><path d="M2 6h4"/><path d="M2 10h4"/><path d="M2 14h4"/><path d="M2 18h4"/><path d="M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"/>',
    'star': '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.12 2.12 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.12 2.12 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16z"/>',
    'repeat': '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
    'download': '<path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/>',
    'calendar-check': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="m9 16 2 2 4-4"/>',
    'play': '<path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"/>',
    'clipboard-check': '<rect width="8" height="4" x="8" y="2" rx="1" ry="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>',
    'search': '<path d="m21 21-4.34-4.34"/><circle cx="11" cy="11" r="8"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'graduation-cap': '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
    'files': '<path d="M15 2h-4a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8"/><path d="M16.706 2.706A2.4 2.4 0 0 0 15 2v5a1 1 0 0 0 1 1h5a2.4 2.4 0 0 0-.706-1.706z"/><path d="M5 7a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 1.732-1"/>',
    'layout-grid': '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
    'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    'chevron-left': '<path d="m15 18-6-6 6-6"/>',
    'chevron-right': '<path d="m9 18 6-6-6-6"/>',
    'circle-check': '<circle cx="12" cy="12" r="10"/><path d="m16 9-5.5 5.5L8 12"/>',
    'video': '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
    'shuffle': '<path d="m18 14 4 4-4 4"/><path d="m18 2 4 4-4 4"/><path d="M2 18h1.973a4 4 0 0 0 3.3-1.7l5.454-8.6a4 4 0 0 1 3.3-1.7H22"/><path d="M2 6h1.972a4 4 0 0 1 3.6 2.2"/><path d="M22 18h-6.041a4 4 0 0 1-3.3-1.8l-.359-.45"/>',
    'list-checks': '<path d="M13 5h8"/><path d="M13 12h8"/><path d="M13 19h8"/><path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/>',
    'log-out': '<path d="m16 17 5-5-5-5"/><path d="M21 12H9"/><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>',
    'menu': '<path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/>',
    'settings': '<path d="M9.671 4.136a2.34 2.34 0 0 1 4.659 0 2.34 2.34 0 0 0 3.319 1.915 2.34 2.34 0 0 1 2.33 4.033 2.34 2.34 0 0 0 0 3.831 2.34 2.34 0 0 1-2.33 4.033 2.34 2.34 0 0 0-3.319 1.915 2.34 2.34 0 0 1-4.659 0 2.34 2.34 0 0 0-3.32-1.915 2.34 2.34 0 0 1-2.33-4.033 2.34 2.34 0 0 0 0-3.831A2.34 2.34 0 0 1 6.35 6.051a2.34 2.34 0 0 0 3.319-1.915"/><circle cx="12" cy="12" r="3"/>',
    'brain': '<path d="M12 18V5"/><path d="M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4"/><path d="M17.707 6.294A3 3 0 1 0 12 5a3 3 0 1 0-5.707 1.294"/><path d="M17.996 5.125a4 4 0 0 1 2.526 5.77"/><path d="M18 18a4 4 0 0 0 2-7.465"/><path d="M19.967 17.482a4 4 0 1 1-7.967.517 4 4 0 1 1-7.967-.517"/><path d="M6 18a4 4 0 0 1-2-7.465"/><path d="M6.004 5.125a4 4 0 0 0-2.526 5.77"/>',
    'maximize': '<path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/>',
    'cloud-upload': '<path d="M12 13v8"/><path d="M5 16.75A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"/><path d="m9 16 3-3 3 3"/>',
    'share-2': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" x2="15.42" y1="13.51" y2="17.49"/><line x1="15.41" x2="8.59" y1="6.51" y2="10.49"/>',
    'copy': '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    'trophy': '<path d="M10 14.66V17a1 1 0 0 1-1 1 2 2 0 0 0-2 2v2"/><path d="M14 14.66V17a1 1 0 0 0 1 1 2 2 0 0 1 2 2v2"/><path d="M17.916 10H19.5A2.5 2.5 0 0 0 22 7.5V5a1 1 0 0 0-1-1h-3"/><path d="M4 22h16"/><path d="M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z"/><path d="M6.084 10H4.5A2.5 2.5 0 0 1 2 7.5V5a1 1 0 0 1 1-1h3"/>',
    'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    'circle-x': '<circle cx="12" cy="12" r="10"/><path d="m15 9-6 6"/><path d="m9 9 6 6"/>',
    'a-large-small': '<path d="m15 16 2.536-7.328a1.02 1.02 1 0 1 1.928 0L22 16"/><path d="M15.697 14h5.606"/><path d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"/><path d="M3.304 13h6.392"/>'
  };
  const ic = (n, fill) => `<svg class="ic" viewBox="0 0 24 24" fill="${fill ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[n]}</svg>`;
  /* ---------- progress (stays on this phone) ---------- */
  const P = (() => { try { return JSON.parse(localStorage.getItem('tn-p')) || {}; } catch (e) { return {}; } })();
  P.a ||= {}; P.seen ||= {}; P.mocks ||= [];
  const save = () => { try { localStorage.setItem('tn-p', JSON.stringify(P)); } catch (e) {} };

  /* ---------- theme ---------- */
  const paintTheme = () => { $('#theme').innerHTML = ic(document.documentElement.dataset.theme === 'night' ? 'sun' : 'moon'); };
  const theme = v => { if (v) { document.documentElement.dataset.theme = v; localStorage.setItem('tn-theme', v); paintTheme(); } return document.documentElement.dataset.theme; };
  $('#theme').onclick = () => theme(theme() === 'night' ? 'day' : 'night');
  paintTheme();

  /* ---------- read aloud ---------- */
  const idle = b => { b.innerHTML = ic('volume-2') + (b.dataset.sayq === 'i' ? '' : b.dataset.ta ? ' தமிழில் கேள்' : ' Read aloud'); delete b.dataset.on; };
  // signs as words, so the voice says "V squared" and not "V 2"
  const pw = t => t === '2' ? 'squared' : t === '3' ? 'cubed' : 'to the power ' + t.replace(/^[-−]/, 'minus ');
  const WORDS = [[/[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵗᵀˣ]+/g, m => ` ${pw(m.normalize('NFKC'))} `], [/[₀-₉₊₋ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ]+/g, m => ` ${m.normalize('NFKC')} `], [/½/g, ' half '], [/¼/g, ' one by four '], [/¾/g, ' three by four '], [/([A-Za-z])\u0307/g, '$1 dot '], [/([XYxyθ])\u0308/g, '$1 double dot '], [/([A-Za-z])[\u0304\u0305]/g, '$1 bar '], [/′/g, ' prime '], [/″/g, ' double prime '], [/(\d)\s*[φϕ]/g, '$1 phase '], [/k\s?Ω/g, ' kilo ohm '], [/M\s?Ω/g, ' mega ohm '], [/Ω/g, ' ohm '], [/[µμ](?=\s?[A-Z])/g, ' micro '],
    [/×/g, ' times '], [/÷/g, ' divided by '], [/≤/g, ' less than or equal to '], [/≥/g, ' greater than or equal to '], [/≠/g, ' not equal to '], [/≪/g, ' much less than '], [/≫/g, ' much greater than '], [/[∥‖]/g, ' parallel '], [/≈/g, ' about '], [/∝/g, ' is proportional to '], [/±/g, ' plus or minus '],
    [/−/g, ' minus '], [/√/g, ' root '], [/∞/g, ' infinity '], [/∠/g, ' angle '], [/∇/g, ' del '], [/∂/g, ' partial '], [/∮/g, ' closed integral '], [/∫/g, ' integral '], [/_{3,}/g, ' blank '],
    ...Object.entries({ α: 'alpha', β: 'beta', γ: 'gamma', δ: 'delta', Δ: 'delta', '∆': 'delta', ε: 'epsilon', ϵ: 'epsilon', ζ: 'zeta', η: 'eta', θ: 'theta', λ: 'lambda', µ: 'mu', μ: 'mu', π: 'pi', ρ: 'rho', σ: 'sigma', Σ: 'sum', τ: 'tau', φ: 'phi', ϕ: 'phi', Φ: 'phi', χ: 'chi', ψ: 'psi', ω: 'omega', Γ: 'gamma', '⊕': 'exclusive or', '⊙': 'exclusive nor', '↑': 'up', '↓': 'down' }).map(([a, b]) => [new RegExp(a, 'g'), ` ${b} `])];
  // text of a page part, with fractions, powers and matrices turned into words
  function spoken(el) {
    const c = el.cloneNode(true), T = x => x.textContent.replace(/\s+/g, ' ').trim();
    [...c.querySelectorAll('.sgm,.mx,.fr,.ov,sup,sub')].reverse().forEach(x => {   // inner parts first
      const k = x.classList, K = x.children, t = T(x), p = x.previousSibling; let w = t;
      if (k.contains('fr')) w = `${T(K[0])} over ${T(K[1])}`;
      else if (k.contains('sgm')) w = `sum from ${T(K[1])} to ${T(K[2])} of`;
      else if (k.contains('mx')) { const n = +x.style.getPropertyValue('--c') || 1; w = 'matrix ' + [...K].map((y, i) => T(y) + (i % n === n - 1 ? ';' : ',')).join(' '); }
      else if (k.contains('ov')) w = p && p.nodeType === 3 && /√\s*$/.test(p.data) ? t : t + ' bar';
      else if (x.tagName === 'SUP') w = /^[°o]$/.test(t) ? 'degrees' : pw(t);
      x.replaceWith(` ${w} `);
    });
    c.querySelectorAll('.eo').forEach(x => { const l = T(x.children[0]), y = document.createElement('p'); y.textContent = (/^[A-E]$/.test(l) ? l + ', ' : '') + T(x.children[1]); x.replaceWith(y); });   // "A, because ..." in one breath
    c.classList.add('hush'); c.style.cssText = 'position:absolute;left:-9999px;top:0;width:640px'; el.after(c);   // in the page for a moment, so hidden parts stay out of the text
    const t = c.innerText; c.remove(); return t;
  }
  // a question card: the question, its options, and the answer once it is open
  function sayCard(btn) {
    const c = btn.closest('.q'), x = c.querySelector('.exp:not(.hide)'), end = t => /[.?!:;]\s*$/.test(t) ? t : t.trimEnd() + '.';
    say(btn, [...c.querySelectorAll('.qt')].map(spoken).map(end).concat([...c.querySelectorAll('.opts .opt')].slice(0, 4).map(o => end(`${o.children[0].textContent}, ${spoken(o.children[1])}`)), x ? [spoken(x)] : []).join('\n'));
  }
  function say(btn, text) {
    const S = window.speechSynthesis; if (!S) return toast('Read-aloud is not available in this browser.');
    const on = btn.dataset.on; S.cancel(); $$('.say').forEach(idle);
    if (on) return;
    text = WORDS.reduce((t, [a, b]) => t.replace(a, b), text.normalize('NFD')).normalize('NFC');
    // short pieces, because some browsers stop a long text half way; a piece with Tamil letters gets the Tamil voice
    const L = [], ta = t => /[\u0B80-\u0BFF]/.test(t), back = () => idle(btn);
    (text.replace(/[✓✗✔✘⚠→⇒⇄↔←›∣|]/g, ' ').match(/(?:[^.?!\n]|[.?!](?!\s|$))+[.?!]*/g) || []).map(t => t.replace(/\s+/g, ' ').trim()).filter(t => /[\p{L}\p{N}]/u.test(t)).forEach(t => { const p = L[L.length - 1]; if (p && ta(p) === ta(t) && p.length + t.length < 180) L[L.length - 1] = /[.?!:,;]$/.test(p) ? p + ' ' + t : p + '. ' + t; else L.push(t); });
    if (!L.length) return;
    const U = L.map(t => { const u = new SpeechSynthesisUtterance(t); u.lang = ta(t) ? 'ta-IN' : 'en-IN'; u.rate = +(localStorage.getItem('tn-rate') || 0.95); return u; });
    U[U.length - 1].onend = back; U.forEach(u => { u.onerror = back; });
    btn.dataset.on = 1; btn.textContent = btn.dataset.sayq === 'i' ? '⏹' : '⏹ Stop'; say.u = U; U.forEach(u => S.speak(u));   // kept in say.u, or the browser may drop them before the end
  }
  const sayBtn = id => `<button class="say" data-say="${id}">${ic('volume-2')} Read aloud</button>`;

  /* ---------- data ---------- */
  let IDX = null; const UD = {};
  const units = async () => IDX ||= await get('data/units.json');
  const LOADING = {}, MODELS = ['me', 'mm', 'mh'];
  const unit = n => UD[n] ? Promise.resolve(UD[n]) : LOADING[n] ||= (MODELS.includes(n)
    ? get('data/models.json').then(M => { MODELS.forEach(k => { UD[k] = M[k]; }); return M[n]; })   // the three practice papers act like small units
    : loadUnit(n).then(U => UD[n] = U)).finally(() => { delete LOADING[n]; });
  async function loadUnit(n) {
    const f = String(n).padStart(2, '0'), [U, X] = await Promise.all([get(`data/u${f}.json`), n > 10 ? get(`data/u${n}_books.json`).catch(() => null) : get(`data/x${f}.json`).catch(() => null)]);
    if (n > 10) { U.B = X; return U; }   // Paper I: school-book map
    // one style of name for all six papers: month and year
    const PN = [['TNPSC CTSE EEE (400) 04/2026', 'Aug 2026'], ['TNPSC CTSE EEE (400) 09/2025', 'Aug 2025'], ['TNPSC EEE (400) PG-level paper', 'Oct 2024']];
    Object.values(U.Q).forEach(q => { const m = PN.find(m => q.src && q.src.startsWith(m[0])); if (m) q.src = 'TNPSC AE (400) ' + m[1] + q.src.slice(m[0].length); });
    if (X) {   // Paper II: Mar 2026, Nov 2024 and Jan 2024 questions, and answer-key notes on the older ones
      Object.assign(U.Q, X.Q); U.items.forEach(it => { it.tn = it.tn.concat(X.items[it.id] || []); });
      Object.entries(X.A).forEach(([id, a]) => {
        const q = U.Q[id]; if (!q) return;
        q.A = a; if (a.ka) q.ka = a.ka; if (a.con) q.con = a.con;
        if (a.h) { q.old = q.img; q.h = a.h; if (a.o) q.o = a.o; if (a.fig) q.fig = a.fig; delete q.img; }   // Oct 2024, Aug 2025, Aug 2026: typed text; the old picture stays one tap away
      });
    }
    return U;
  }
  const ready = () => IDX.units.filter(u => u.ready);
  const itemOf = (U, id) => U.items.find(i => i.id === id);
  const qsOf = (U, it) => [...it.tn, ...it.tneb, ...it.gate, ...it.ese];
  const done = (U, it) => { const L = qsOf(U, it); return L.length ? L.filter(q => P.a[q]).length / L.length : 0; };
  // question id -> its syllabus item (for "where am I weak")
  const itemOfQ = (U, id) => { if (!U.QI) { U.QI = {}; U.items.forEach(it => qsOf(U, it).forEach(q => U.QI[q] = it)); } return U.QI[id]; };
  // rows of [unit, id, right?] -> topic list, weakest first, with links to read and practise
  function weakHtml(rows, max) {
    const g = {};
    rows.forEach(([u, id, ok]) => { const U = UD[u], it = itemOfQ(U, id); if (!it) return; const k = u + '-' + it.id; (g[k] ||= [U, it, 0, 0])[3]++; if (ok) g[k][2]++; });
    const L = Object.values(g).sort((a, b) => a[2] / a[3] - b[2] / b[3] || b[3] - a[3]).slice(0, max || 99);
    return L.map(([U, it, r, a]) => { const p = Math.round(r / a * 100), c = p < 50 ? 'var(--bad)' : p < 70 ? 'var(--acc)' : 'var(--ok)';
      return `<a class="item" href="#u${U.n}-${it.id}-read" style="--u:${U.col}"><span class="n">${it.id.toUpperCase()}</span><span class="t"><b>${esc(it.title)}</b><span class="tiny">Unit ${U.n} · ${esc(U.name)} · <b style="color:${c}">${r}/${a} right (${p}%)</b>${p < 50 ? ' · ' + ic('triangle-alert') + ' weak' : p < 70 ? ' · revise' : ''}</span><div class="bar"><i style="width:${p}%;background:${c}"></i></div></span>›</a>`; }).join('');
  }

  /* ---------- a question ---------- */
  // q.img = the whole question as a picture · q.h = typed question (HTML) with an optional figure · q.q = plain text · q.old = picture of a question that is typed now
  const pic = (f, c) => `<div class="${c}"><img loading="lazy" src="${f[0]}" width="${f[1]}" height="${f[2]}" alt="${c === 'qimg' ? 'Question' : 'Figure for this question'}"></div>`;
  const qBody = q => q.img ? pic(q.img, 'qimg') : `<div class="qt">${q.h || esc(q.q)}</div>${q.fig ? pic(q.fig, 'qfig') : ''}`;
  const optHtml = (q, five) => q.o && !q.img ? `<div class="opts">${q.o.map(([l, t], i) => `<button class="opt" data-i="${i}"><b>${esc(l)}</b><span>${t}</span></button>`).join('')}${five ? '<button class="opt" data-i="4"><b>E</b><span>Answer not known</span></button>' : ''}</div>`
    : `<div class="lets${five ? ' five' : ''}">${(q.L.length ? q.L : ['A', 'B', 'C', 'D']).map((l, i) => `<button class="opt" data-i="${i}"><b>${esc(l)}</b></button>`).join('')}${five ? '<button class="opt" data-i="4" title="Answer not known"><b>E</b></button>' : ''}</div>${five ? '<div class="tiny">E = Answer not known</div>' : ''}`;
  function qCard(U, id, o = {}) {
    const q = U.Q[id], [cls, nm] = EXN[q.ex];
    const head = o.bare ? '' : `<div class="row"><span class="chip ${cls}">${esc(nm)}</span><span class="chip ${q.num ? 'N' : 'T'}">${q.num ? 'Numerical' : 'Theory'}</span><span class="tiny">${esc(q.src)}</span></div>`;
    return `<div class="q" data-q="${id}" data-u="${U.n}">${head}${qBody(q)}${optHtml(q)}<div class="row" style="margin-top:10px">${o.noReveal ? '' : '<button class="btn sm rv">' + ic('eye') + ' Show answer &amp; explanation</button>'}${q.img ? '' : `<button class="say ico" data-sayq="i" aria-label="Read this question aloud" title="Read aloud">${ic('volume-2')}</button>`}</div><div class="exp hide"></div></div>`;
  }
  // I_a, kV_old, e^{−t} -> small letters below and powers (typed with _ and ^ in the source notes)
  const sub = h => h.replace(/([A-Za-z\u0370-\u03ff)\]}\u0300-\u036f′²∫])_(?:\{([^}]{1,12})\}|((?:no|full)-load|Th|[a-z]{1,13}|[A-Z]{1,3}(?!_)|\d{1,2}))/g, (m, a, b, c) => `${a}<sub>${b || c}</sub>`)
    .replace(/\^\{([^{}]*)\}/g, '<sup>$1</sup>').replace(/\^\(((?:[^()]|\([^()]*\))*)\)/g, '<sup>$1</sup>').replace(/\^([-−]?\d+(?:\.\d+)?|[A-Za-z])/g, '<sup>$1</sup>');
  // the same for notes, maps and lists: text that comes to the page with _ or ^ in it is redrawn before it is seen
  const RAW = /[A-Za-z0-9\u0370-\u03ff)\]}′²∫][_^][A-Za-z0-9{(\-−]/;
  function tidy(n) {
    if (n.nodeType === 3) n = n.parentNode; if (!n || !n.isConnected) return;
    const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT), L = []; while (w.nextNode()) if (RAW.test(w.currentNode.data)) L.push(w.currentNode);
    L.forEach(t => { const e = t.parentElement; if (!e || e.closest('svg,textarea,script,style')) return; const x = document.createElement('span'), h = esc(t.data), k = sub(h); if (k === h) return; x.innerHTML = k; /flex|grid/.test(getComputedStyle(e).display) ? t.replaceWith(x) : t.replaceWith(...x.childNodes); });
  }
  new MutationObserver(M => M.forEach(m => m.addedNodes.forEach(tidy))).observe(main, { childList: true, subtree: true });
  // newest unit PDF: Paper II units use the fuller review copies in tnpsc/review/
  const unitPdf = n => n > 10
    ? `TNPSC-AE-Paper1-U${n}-${['Aptitude', 'General-Studies', 'Tamil'][n - 11]}.pdf`
    : 'review/TNPSC-AE-EEE-' + ['', 'U01-Electrical-Circuits-v1', 'U02-Fields-v1', 'U03-Measurements-v1', 'U04-Control-v1', 'U05-Machines-v5', 'U06-Power-Systems-v2', 'U07-Electronics-v1', 'U08-Power-Electronics-v1', 'U09-Processors-Comm-v1', 'U10-Renewables-v1'][n] + '.pdf';
  // where a Paper I question is in the Samacheer school books (made by tools/tnpsc/books_pdf.py's data)
  const bkName = m => `Class ${m.cls} ${m.subj}` + (m.term ? ` · ${m.term}` : '');
  function bookHtml(U, id) {
    const B = U && U.B; if (!B) return '';
    const it = U.items.find(i => i.tn.includes(id)); if (it && B.skip.includes(it.id)) return '';
    const m = B.map[id];
    if (!m) return `<div class="bk no">${ic('book-marked')} Not found in the Class 6–12 school books we checked</div>`;
    return `<div class="bk"><b>${ic('book-marked')} ${esc(bkName(m))} · ${m.page ? 'page ' + m.page : 'PDF page ' + m.pdf}</b> <span class="chip">${m.conf === 'H' ? 'Sure' : 'Likely'}</span>`
      + (m.unit ? `<div>Lesson: <b>${esc(m.unit)}</b></div>` : '') + (m.lines.length ? `<ul>${m.lines.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : '')
      + (m.also || []).map(a => `<div class="tiny">Also: ${esc(bkName(a))}, ${a.page ? 'page ' + a.page : 'PDF page ' + a.pdf}</div>`).join('') + '</div>';
  }
  const KEYS = { f: ['T', 'TNPSC final key'], t: ['N', 'TNPSC tentative key'], w: ['W', 'Worked answer'] }, SURE = { medium: ' · fairly sure', low: ' · doubtful' };
  function expHtml(q) {
    const L = q.L.length ? q.L : ['A', 'B', 'C', 'D'], A = q.A || q, ka = q.ka, our = q.ans || L[q.ok];
    let h = `<span class="ans">✔ ${ka === '*' ? 'TNPSC gave marks for every option' : ka ? 'TNPSC key: ' + [...ka].map(x => `(${x})`).join(' or ') : 'Answer: ' + esc(our)}</span>`;
    if (KEYS[A.kt]) h += ` <span class="chip ${KEYS[A.kt][0]}">${KEYS[A.kt][1]}${SURE[q.cf] || ''}</span>`;
    if (ka && ka !== '*' && !ka.includes(L[q.ok])) h += `<div class="nt">Our own working gives ${esc(our)}. In the exam the TNPSC key decides the marks.</div>`;
    let b = '';
    if (q.exp && q.exp.some(Boolean)) {
      const pic = q.exp[0].startsWith('**');
      b += `<div class="tiny">Every option explained</div>` + q.exp.map((e, i) => e ? `<div class="eo ${e.includes('✓') ? 'k' : ''}"><b>${pic ? '•' : L[i]}</b><span>${md(esc(e))}</span></div>` : '').join('');
    } else {
      if (q.sol.length) b += q.sol.map(s => `<div>${s}</div>`).join('');
      if (q.why) b += `<div>${q.why}</div>`;
    }
    h += q.h && !q.old ? b : sub(b);
    if (q.mis) h += `<div class="mis">${q.h && !q.old ? '<b>Trap:</b> ' + q.mis : sub(q.mis)}</div>`;
    if (A.trap) h += `<div class="mis"><b>Trap:</b> ${A.trap}</div>`;
    if (A.trick) h += `<div class="trk">${ic('lightbulb')} <span>${A.trick}</span></div>`;
    if (A.nt) h += `<div class="nt">${A.nt}</div>`;
    if (q.rf && q.rf.length) h += `<div class="small" style="margin-top:8px">Real questions like this: ${q.rf.map(TV.refA).join('')}</div>`;
    if (q.con) h += `<a class="btn sm" style="margin-top:8px" href="#ask-${q.con}">${ic('repeat')} This idea came in other papers too</a>`;
    if (q.old) h += `<details class="orig"><summary>${ic('maximize')} See the question picture</summary>${pic(q.old, 'qimg')}</details>`;
    return h;
  }
  function reveal(card, pick) {
    const U = UD[card.dataset.u], q = U.Q[card.dataset.q], btns = [...card.querySelectorAll('.opt')];
    btns.forEach((b, i) => { b.classList.toggle('ok', right(q, i)); b.classList.toggle('bad', pick != null && i === pick && !right(q, i)); b.disabled = true; });
    const e = card.querySelector('.exp'); e.innerHTML = expHtml(q) + bookHtml(U, card.dataset.q); e.classList.remove('hide');
    const rv = card.querySelector('.rv'); if (rv) rv.remove();
  }
  // answers are saved on tap (P.a); show them again when a page is opened
  const restore = () => $$('.q').forEach(c => { const a = P.a[c.dataset.q]; if (a) reveal(c, a[1]); });
  // top bar on question lists: score so far + clear to retest
  const scoreBar = ids => { const A = ids.filter(q => P.a[q]), r = A.filter(q => P.a[q][0]).length;
    return `<div class="card sbar" data-ids="${ids.join(',')}"><span><b>${A.length}/${ids.length}</b> answered${A.length ? ` · <b style="color:var(--ok)">${r} right</b> · <b style="color:var(--bad)">${A.length - r} wrong</b> · <b>${TV.mk(r)} marks</b>` : ''}</span>${A.length ? `<button class="btn sm clr">${ic('repeat')} Clear &amp; retest</button>` : '<span class="tiny">Answers save automatically</span>'}</div>`; };
  // allok: a past question where every option is correct · ka: the TNPSC key where it differs from our working ('*' = marks for all, 'AB' = A or B)
  const right = (q, i) => q.allok || q.ka === '*' ? true : q.ka ? q.ka.includes(LET[i]) : i === q.ok;
  // shared click handling: answer a question, reveal, read aloud
  main.addEventListener('click', e => {
    const sb = e.target.closest('[data-say]'); if (sb) { const el = $('#' + sb.dataset.say); if (el) say(sb, spoken(el)); return; }
    const sq = e.target.closest('[data-sayq]'); if (sq) return sayCard(sq);
    const cb = e.target.closest('.clr'); if (cb) { const ids = cb.closest('.sbar').dataset.ids.split(','); if (confirm(`Clear your ${ids.filter(q => P.a[q]).length} answer(s) here and test again?`)) { ids.forEach(q => delete P.a[q]); save(); route(); } return; }
    const card = e.target.closest('.q'); if (!card || !card.dataset.q) return;
    const ob = e.target.closest('.opt'), rv = e.target.closest('.rv');
    if (ob && !ob.disabled) { const i = +ob.dataset.i, q = UD[card.dataset.u].Q[card.dataset.q]; P.a[card.dataset.q] = [right(q, i) ? 1 : 0, i, Date.now()]; save(); reveal(card, i); const sb = $('.sbar'); if (sb) sb.outerHTML = scoreBar(sb.dataset.ids.split(',')); }
    else if (rv) reveal(card, null);
  });

  // tap a picture question or a figure to read it large: a figure fits the screen, a whole question picture may scroll sideways on a phone
  const ZD = document.createElement('dialog'); ZD.className = 'zoom'; document.body.append(ZD);
  ZD.onclick = () => ZD.close();
  main.addEventListener('click', e => { const im = e.target.closest('.qimg img, .qfig img'); if (im) { ZD.innerHTML = `<button class="ib" aria-label="Close">${ic('x')}</button><div><img src="${im.getAttribute('src')}" alt="${esc(im.alt)}" style="width:${im.closest('.qfig') ? `min(100%,${im.getAttribute('width') * 2}px);max-height:94dvh;object-fit:contain` : `max(min(100%,1100px),${Math.round(Math.min(900, im.getAttribute('width') * 1.05))}px)`}"></div>`; ZD.showModal(); } });

  /* ---------- question sources and the theory / numerical filter ---------- */
  const SRCS = [['tn', 'TNPSC', 'Real TNPSC past questions, each with the reason.'], ['tneb', 'TNEB', 'TNEB / TANGEDCO past questions and TNEB book MCQs.'],
    ['gate', 'GATE 1-mark', 'GATE 1-mark MCQs – theory, or a one/two-step sum.'], ['ese', 'ESE · APGENCO', 'ESE and APGENCO theory MCQs.']];
  const KIND = () => localStorage.getItem('tn-kind') || 'all';
  const byKind = (U, L) => { const k = KIND(); return k === 'all' ? L : L.filter(id => (k === 'th') !== !!U.Q[id].num); };
  const kindBar = () => `<div class="seg kind" style="margin:8px 0">${[['all', 'All'], ['th', 'Theory only'], ['nu', 'Numerical only']].map(([k, l]) => `<label><input type="radio" name="kind" value="${k}" ${KIND() === k ? 'checked' : ''}><span>${l}</span></label>`).join('')}</div>`;
  main.addEventListener('change', e => { if (e.target.name === 'kind') { localStorage.setItem('tn-kind', e.target.value); route(); } });
  // one list of questions: description, filter, score bar, cards
  const qList = (U, src, L, empty) => { const d = SRCS.find(x => x[0] === src)[2], F = byKind(U, L);
    return L.length ? `<p class="muted small">${d} Tap an option to answer; answers save automatically.</p>${kindBar()}${F.length ? scoreBar(F) + F.map(q => qCard(U, q)).join('') : '<div class="card">No questions of this kind here – choose “All”.</div>'}` : `<div class="card">${empty}</div>`; };

  /* ---------- views ---------- */
  const setNav = v => $$('nav.bot [data-nav]').forEach(a => a.dataset.nav === v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const crumbs = (...c) => `<div class="tiny" style="margin:2px 0 6px">${c.map(([h, t]) => h ? `<a href="${h}">${esc(t)}</a>` : esc(t)).join(' › ')}</div>`;

  /* ---------- discussion key points: one-page sheets made after a study discussion (tools/tnpsc/key_points.py) ---------- */
  const NOTES = [
    { id: '2026-12-11-ci', date: '11 Dec 2026', title: 'Capacitors and inductors: key points', unit: 1, file: 'TNPSC-AE-Key-Points-2026-12-11-Capacitors-Inductors',
      say: ['Why the half in stored energy: while charging, the voltage rises from 0 to V gradually, so the average is V by 2. Energy is half C V squared, or half L I squared. Same shape as half m v squared.',
        'Capacitors in series: product over sum. Same charge, so the smaller capacitor takes the bigger voltage. 100 and 25 microfarad on 100 volt give 20 volt and 80 volt. In parallel, add them; same voltage, and Q equals C V for each.',
        'Inductors follow the resistor rules: add in series, product over sum in parallel.',
        'Time constant: R th times C, or L over R th, where R th is the resistance the C or L sees. Also tau equals 2 W over P. Critical damping: R equals 2 root L by C.',
        'Size formulas: C equals epsilon nought epsilon r A by d. L equals mu nought mu r N squared A by l. Reluctance equals l by mu nought A. An air-core inductance does not depend on current.',
        'Unit traps: centimetre squared is 10 to the minus 4 metre squared; millimetre is 10 to the minus 3 metre. Change to metres first.',
        'Supernode: a voltage source between two nodes. Supermesh: a current source shared by two meshes.',
        'Common slips: series capacitor voltages swapped, the half forgotten, and arithmetic slips.',
        'TNPSC asks only one-formula questions here: never a DC steady-state or t equals 0 plus sum, an air-gap circuit, or a two-layer dielectric.'] },
    { id: '2026-12-11', date: '11 Dec 2026', title: 'Network theorems: key points', unit: 1, file: 'TNPSC-AE-Key-Points-2026-12-11-Network-Theorems',
      say: ['Millman: 50 volt with 10 ohm and 25 volt with 5 ohm in parallel give 33.3 volt, not the simple average 37.5. The answer leans to the source with the smaller resistance.',
        'Current divider: 12 volt, 2 ohm in series with 6 ohm parallel 3 ohm. Total 4 ohm, 3 ampere. The 6 ohm gets 1 ampere and the 3 ohm gets 2 ampere. Do not drop the series 2 ohm.',
        'Maximum power transfer: load R equals Thevenin R. 10 volt with 2 ohm gives 12.5 watt. 25 watt is the trap. The load gets half the voltage, so efficiency is only 50 percent.',
        'Ideal voltage source: internal R is zero, short it. Ideal current source: internal R is infinite, open it.',
        'Thevenin: remove the load, find R th, then V th as the open-circuit voltage. 4 ampere with 6 ohm and 3 ohm in series: R th 9 ohm, V th 24 volt, P max 16 watt.',
        'Load voltage: V L equals V th times R L over R th plus R L. A resistor across the terminals is part of the circuit, not the load.',
        'When R L equals R th is not the answer: if R L is fixed, source R zero gives max power. A C: conjugate load. Pure resistive A C load: R L equals mod Z th. TNPSC asks D C level only.',
        'Norton: current source I N in parallel with R N, which equals R th. 20 volt, 4 ohm series, 4 ohm across: R N 2 ohm, I N 5 ampere, check 10 volt.',
        'TNPSC past questions: 09 2025 Q57, Q62, PG paper Q85, and definition questions. Practise in Unit 1, Thevenin and Norton.'] }
  ];
  function vNotes() {
    setNav('menu');
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Discussion key points'])}<h1>Discussion key points</h1><p class="muted">One page for each study discussion: the sums we worked, the traps and short Tamil hints. Open the PDF to print or save it.</p>` +
      NOTES.map(n => `<div class="card"><div class="tiny">${esc(n.date)} · Unit ${n.unit}</div><h2>${esc(n.title)}</h2>
        <div class="row">${sayBtn('kp-' + n.id)}<a class="btn sm go" href="../tnpsc/${n.file}.pdf" target="_blank" rel="noopener">${ic('file-text')} Open PDF</a><a class="btn sm" href="#u${n.unit}">${ic('book-open')} Unit ${n.unit}</a></div>
        <a href="img/notes/${n.file}.webp" target="_blank" rel="noopener"><img src="img/notes/${n.file}.webp" alt="${esc(n.title)}, one-page sheet" loading="lazy" style="width:100%;height:auto;display:block;border-radius:12px;border:1px solid var(--line);margin-top:10px;background:#fff"></a>
        <h3 style="margin-top:14px">Key points in short</h3><ol class="small" id="kp-${n.id}">${n.say.map(x => `<li>${esc(x)}</li>`).join('')}</ol></div>`).join('');
  }

  /* ---------- past-paper weightage map: data/weightage.json (made by tools/tnpsc/weightage.py) ---------- */
  let WT = null; const wt = async () => WT ||= await get('data/weightage.json');
  const DEP = { 'Never asked': ['#94a3b8', 'Never asked'], 'Conceptual (theory / facts)': ['#0891b2', 'Theory only'],
    'Mostly conceptual + one-formula sums': ['#16a34a', 'Theory + one-formula sums'], 'Mostly conceptual + a few two-step sums': ['#65a30d', 'Theory + a few two-step sums'],
    'Formula-only sums': ['#d97706', 'One-formula sums'], 'Mostly formula-only, some two-step': ['#ea580c', 'Mostly one-formula, some two-step'], 'Two-step sums': ['#dc2626', 'Two-step sums'] };
  const depTag = d => { const [c, t] = DEP[d] || ['#94a3b8', d]; return `<span class="chip" style="background:transparent;border:1.5px solid ${c};color:${c}">${esc(t)}</span>`; };
  const depthBody = (t, id) => { const a = t.ta; return `<div id="${id}"><p class="small"><b>${esc(a.h)}</b>${a.k ? ` ${esc(a.k)}.` : ''}</p>${a.sb.length ? `<div class="tiny">அடிக்கடி வரும் sub-topics</div><ul class="small">${a.sb.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}${a.cur ? `<p class="small">${esc(a.cur)}</p>` : ''}${a.g ? `<p class="small">${esc(a.g)}</p>` : ''}<p class="small" style="border-left:4px solid var(--brand);padding:4px 0 4px 10px;margin:8px 0"><b>இந்த அளவு போதும்:</b> ${esc(a.ok)}</p></div>`; };
  async function depthCard(n, id, col, open) {
    if (n > 10) return '';
    try { const W = await wt(), t = W.topics.find(x => x.unit === n && x.id === id); if (!t || !t.ta) return '';
      return `<details class="card" style="border-left:5px solid ${col}"${open ? ' open' : ''}><summary><b>${ic('chart-column')} எந்த அளவு படிக்கணும்</b> ${depTag(t.depth)}</summary>${depthBody(t, 'dp')}<div class="row">${sayBtn('dp')}<a class="btn sm" href="#weight-${n}">${ic('chart-column')} Unit ${n} weightage</a></div></details>`;
    } catch (e) { return ''; }
  }
  async function vWeight(open) {
    setNav('menu'); const W = await wt(), I = await units();
    const col = n => (I.units.find(u => u.n === n) || {}).col || 'var(--brand)';
    const mx = Math.max(...W.units.map(u => u.wb_share));
    const top4 = W.units.slice(0, 4), t4 = top4.reduce((a, u) => a + u.official, 0);
    const rows = W.units.map(u => `<tr><td>${u.rank}</td><td><a href="#weight-${u.unit}" data-wt="${u.unit}"><b>U${u.unit}</b> ${esc(u.name)}</a></td><td><b>${u.official}</b></td><td>${Math.min(...u.wb)}–${Math.max(...u.wb)}</td>
      <td style="min-width:110px"><div style="background:var(--chip);border-radius:6px;height:16px;position:relative"><i style="display:block;height:100%;border-radius:6px;width:${(u.wb_share / mx * 100).toFixed(0)}%;background:${col(u.unit)}"></i><span class="tiny" style="position:absolute;right:6px;top:0;line-height:16px;color:var(--ink)">${u.wb_share}%</span></div></td><td>${u.num_pct}%</td></tr>`).join('');
    const secs = W.units.slice().sort((a, b) => a.unit - b.unit).map(u => {
      const T = W.topics.filter(t => t.unit === u.unit).sort((a, b) => b.total - a.total);
      const tr = T.map(t => `<tr${t.total ? '' : ' style="opacity:.7"'}><td><a href="#u${t.unit}-${t.id}">${esc(t.topic)}</a>${t.top_subtopics ? `<div class="tiny">${esc(t.top_subtopics)}</div>` : ''}</td><td>${t.p0925}</td><td>${t.p0426}</td><td>${t.ppg}</td><td><b>${t.total}</b></td>
        <td>${depTag(t.depth)}<div class="tiny">${esc(t.note)}</div>${t.extra ? `<div class="small"><b>${esc(t.extra)}</b></div>` : ''}${t.ta ? `<details><summary class="tiny"><b>எந்த அளவு படிக்கணும்</b></summary>${depthBody(t, 'wd-' + t.unit + t.id)}${sayBtn('wd-' + t.unit + t.id)}</details>` : ''}</td></tr>`).join('');
      return `<details class="card" id="wt-${u.unit}" style="border-top:5px solid ${col(u.unit)}"${open == u.unit ? ' open' : ''}><summary><b>Unit ${u.unit} · ${esc(u.name)}</b> <span class="tiny">· rank ${u.rank} · official ${u.official} · asked ${Math.min(...u.wb)}–${Math.max(...u.wb)} a paper · ${u.num_pct}% sums</span></summary>
        <div class="tw"><table><tr><th>Topic <span class="tiny">(top sub-topics)</span></th><th>Aug 25</th><th>Aug 26</th><th>Oct 24</th><th>Total</th><th>How deep</th></tr>${tr}</table></div><a class="btn sm" href="#u${u.unit}">${ic('book-open')} Open Unit ${u.unit}</a></details>`; }).join('');
    const li = (L, f) => `<ul class="small">${L.map(f).join('')}</ul>`;
    const m1 = W.units[0];
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Weightage map'])}<h1>Past-paper weightage map</h1>
      <div class="card hero"><p>Use it to choose what to study first, and how far to go in each topic.</p>
      <div class="tiles"><div><b>${t4}</b>of 200 from 4 units</div><div><b>${Math.round((W.total - W.sums) / W.total * 100)}%</b>theory</div><div><b>${Math.round(W.one_step / W.sums * 100)}%</b>of sums one-step</div><div><b>${W.three_plus}</b>of ${W.total} need 3+ steps</div></div></div>
      <div class="card"><h3>In short</h3><ol class="small" id="wt-sum">
        <li>${top4.map(u => esc(u.name)).join(', ')} give about half the paper: ${t4} of 200 in the official split.</li>
        <li>${esc(m1.name)} comes more than its share: ${Math.min(...m1.wb)} to ${Math.max(...m1.wb)} questions a paper, against ${m1.official}. Power Systems comes less: 15 to 27, against 30.</li>
        <li>7 in 10 questions are theory. Of the sums, about 3 in 4 need just one formula.</li>
        <li>The depth limit is two steps. Only ${W.three_plus} of ${W.total} questions needed three or more steps, so skip long GATE-style sums.</li>
        <li>Most-asked theory: solar radiation, 8085 basics, errors in measurement and wind turbines.</li>
        <li>சுருக்கமாக: இயந்திரங்கள், மின் அமைப்பு, சர்க்யூட், புதுப்பிக்கத்தக்க ஆற்றல் – பாதி கேள்விகள். கணக்குகள் இரண்டு படிக்கு மேல் போவதில்லை.</li></ol>
        <div class="row">${sayBtn('wt-sum')}<a class="btn sm" href="../tnpsc/weightage/TNPSC-AE-PYQ-Weightage-Map.html" target="_blank" rel="noopener">${ic('file-text')} Full page</a><a class="btn sm" href="../tnpsc/weightage/unit_counts.csv" download>${ic('download')} Unit CSV</a><a class="btn sm" href="../tnpsc/weightage/topic_counts.csv" download>${ic('download')} Topic CSV</a></div></div>
      <div class="card"><h3>${ic('chart-column')} Units ranked</h3><p class="tiny">Official = TNPSC syllabus split. Asked = range in the last 4 papers (${W.papers.unit.join(', ')}). Share = of all 800 questions. Sums = share of numerical questions.</p>
        <div class="tw"><table><tr><th>#</th><th>Unit</th><th>Official</th><th>Asked</th><th>Share</th><th>Sums</th></tr>${rows}</table></div></div>
      <h2>Topic by topic</h2><p class="small muted">Questions per topic in the ${W.papers.topic.join(', ')} papers, and how deep they went. Tap a unit to open it, and a topic to study it.</p>${secs}
      <div class="card"><h3>${ic('flame')} Most-asked sub-topics</h3>${li(W.hot, ([n, s, c]) => `<li><b>${esc(s)}</b> <span class="tiny">U${n}</span> · ${c}</li>`)}</div>
      <div class="card"><h3>Never asked in these 3 papers</h3><p class="tiny">In the syllabus but no question yet. Read the basics once, do not go deep.</p>${li(W.never, ([n, id, t, g]) => `<li><a href="#u${n}-${id}"><b>U${n}</b> ${esc(t)}</a>${g ? ` <span class="tiny">(GATE asked ${g})</span>` : ''}</li>`)}</div>
      <div class="card"><h3>GATE asks a lot, TNPSC very little</h3><p class="tiny">Stop at the basics here.</p>${li(W.gheavy, ([n, id, t, g, k]) => `<li><a href="#u${n}-${id}"><b>U${n}</b> ${esc(t)}</a> <span class="tiny">GATE ${g} · TNPSC ${k}</span></li>`)}</div>
      <div class="card"><h3>How the counts were made</h3><ul class="small"><li>Topic counts: the 600 TNPSC questions in this app, from the ${W.papers.topic.join(', ')} papers. The strategy page has topic counts for all six papers since Jan 2024.</li><li>Older papers (2017–2024 AE, CES, CTS) are not in these counts.</li><li>Some questions fit two units, so each unit can be off by 1–3 questions a paper.</li><li>Depth is from the worked solution: one formula, two steps, or three or more.</li></ul></div>`;
    $$('[data-wt]').forEach(a => a.onclick = e => { e.preventDefault(); const d = $('#wt-' + a.dataset.wt); if (d) { d.open = true; d.scrollIntoView({ behavior: 'smooth' }); } });
    if (open) { const d = $('#wt-' + open); if (d) setTimeout(() => d.scrollIntoView(), 50); }
  }

  /* ---------- 11-week study plan (Dec 13 2026 to Feb 27 2027, for an exam expected at the end of Feb; the date is not announced yet).
     Ticks stay on this device (localStorage 'tn-plan'), apart from the answers, so "Reset my progress" does not clear them. ---------- */
  const PSTART = new Date(2026, 11, 13);   // Sunday 13 Dec 2026, local time
  const PL = (() => { try { return JSON.parse(localStorage.getItem('tn-plan')) || {}; } catch (e) { return {}; } })();
  PL.w ||= {};
  const savePl = () => { try { localStorage.setItem('tn-plan', JSON.stringify(PL)); } catch (e) {} };
  // l: [label, hash] links; u: unit for the weightage chip
  const PLAN = [
    { p2: 'Machines: DC machines and transformers', u: [5], l2: [['DC machines', '#u5-d1'], ['Transformers', '#u5-t1']],
      p1: 'TN history and culture', l1: [['TN history & culture', '#u12-c1']], apt: ['Percentage', '#u11-a2'], ta: ['பிழை நீக்குதல் (grammar)', '#u13-a1'] },
    { p2: 'Machines: induction and synchronous machines', u: [5], l2: [['Induction machines', '#u5-i1'], ['Synchronous machines', '#u5-s1']],
      p1: 'TN history and culture, Thirukkural', l1: [['TN history & culture', '#u12-c1'], ['Thirukkural', '#u12-c2']], apt: ['Ratio & proportion', '#u11-b1'], ta: ['வேர்ச்சொல், எச்சம் (grammar)', '#u13-a2'] },
    { p2: 'Circuits and Fields (you have started these)', u: [1, 2], l2: [['Circuits', '#u1'], ['Fields', '#u2']],
      p1: 'Thirukkural and TN culture', l1: [['Thirukkural', '#u12-c2'], ['TN culture', '#u12-c1']], apt: ['Simple & compound interest', '#u11-b2'], ta: ['புணர்ச்சி (grammar)', '#u13-a3'] },
    { p2: 'Power Systems: generation and transmission', u: [6], l2: [['Generation', '#u6-p1'], ['Transmission', '#u6-t1']], apply: 1,
      p1: 'Indian economy', l1: [['Indian economy', '#u12-b5']], apt: ['Time & work', '#u11-b4'], ta: ['வாக்கிய வகை (grammar)', '#u13-a4'] },
    { p2: 'Power Systems: protection and distribution', u: [6], l2: [['Protection', '#u6-r1'], ['Cables & distribution', '#u6-t3'], ['Faults & stability', '#u6-a3']],
      p1: 'Indian economy and TN development admin', l1: [['Indian economy', '#u12-b5'], ['TN development admin', '#u12-c3']], apt: ['HCF, LCM & simplification', '#u11-a3'], ta: ['சொல்லின் பொருள் (vocabulary)', '#u13-b1'] },
    { p2: 'Renewables and storage', u: [10], l2: [['Solar', '#u10-s1'], ['Wind', '#u10-w1'], ['Batteries & fuel cells', '#u10-b1']],
      p1: 'TN development admin', l1: [['TN development admin', '#u12-c3']], apt: ['Area & volume', '#u11-c1'], ta: ['பழமொழி, மரபுத்தொடர்', '#u13-b2'] },
    { p2: 'Measurements', u: [3], l2: [['Instruments', '#u3-m1'], ['Transducers', '#u3-t1']],
      p1: 'Polity', l1: [['Indian polity', '#u12-b4']], apt: ['Number series', '#u11-d1'], ta: ['திருக்குறள்', '#u13-c1'] },
    { p2: 'Electronics and Control, theory only', u: [7, 4], l2: [['Electronics', '#u7'], ['Control', '#u4']], theory: 1,
      p1: 'Polity', l1: [['Indian polity', '#u12-b4']], apt: ['Coding & reasoning', '#u11-d2'], ta: ['தமிழ் இலக்கியம்', '#u13-c2'] },
    { p2: 'Power Electronics and Digital/Comms, theory only', u: [8, 9], l2: [['Power Electronics', '#u8'], ['Processors & Comms', '#u9']], theory: 1,
      p1: 'India history, geography and general science (light)', l1: [['India history', '#u12-b2'], ['Geography', '#u12-b1'], ['Science', '#u12-a1']], apt: ['Puzzles & dice', '#u11-d3'], ta: ['தமிழறிஞர்கள்', '#u13-c3'] },
    { p2: 'Two full past papers, then your mistake list', l2: [['Full mock', '#mock'], ['Past questions', '#tnq'], ['My weak topics', '#me']],
      p1: 'Old Paper I papers, timed', l1: [['GS questions', '#u12'], ['Aptitude questions', '#u11']], apt: ['Mixed timed set', '#u11'], ta: ['பத்தி படித்தல் (reading)', '#u13-d1'] },
    { p2: 'Light revision, one mock, rest before the exam', l2: [['One mock', '#mock'], ['Key points', '#notes'], ['Weightage map', '#weight']],
      p1: 'One old Paper I, timed, then quick Tamil revision', l1: [['Tamil', '#u13'], ['GS', '#u12']], apt: ['Quick revision', '#u11'], ta: ['Quick revision', '#u13'] }
  ];
  const DAYMS = 864e5, fmt = d => d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
  const wkDates = i => { const a = new Date(PSTART.getTime() + i * 7 * DAYMS), b = new Date(a.getTime() + 6 * DAYMS); return [a, b]; };
  const curWeek = () => { const t = new Date(); t.setHours(0, 0, 0, 0); return Math.floor((t - PSTART) / (7 * DAYMS)); };   // <0 before, >10 after
  const plDone = () => PLAN.filter((_, i) => PL.w[i]).length;
  const APPLY_BY = new Date(2027, 0, 6, 23, 59);
  function planCard() {
    const c = curWeek(), d = plDone(), pct = Math.round(d / PLAN.length * 100), w = PLAN[Math.min(Math.max(c, 0), PLAN.length - 1)];
    const lead = c < 0 ? 'Starts Sun 13 Dec' : c >= PLAN.length ? 'All 11 weeks are over' : `Week ${c + 1} of 11 · ${esc(w.p2)}`;
    const ap = !PL.applied && Date.now() <= APPLY_BY ? ` · <b style="color:var(--bad)">Apply online by 6 Jan, 11:59 PM</b>` : '';
    return `<a class="unit" href="#plan" style="--c:#db2777;display:block;margin:12px 0"><div class="k">${ic('calendar-check')} 11-week study plan · ${d}/11 weeks done</div><h3>${lead}</h3><div class="small muted">Paper II + Paper I for an end-of-Feb exam${ap}</div><div class="bar" style="margin-top:8px"><i style="width:${pct}%"></i></div></a>`;
  }
  async function vPlan() {
    setNav('menu'); const U = (await units()).units, c = curWeek(), d = plDone(), pct = Math.round(d / PLAN.length * 100);
    const col = n => (U.find(u => u.n === n) || {}).col || 'var(--brand)';
    const lk = L => L.map(([t, h]) => `<a class="chip" href="${h}">${esc(t)}</a>`).join('');
    const weeks = PLAN.map((w, i) => {
      const [a, b] = wkDates(i), now = i === c || (c < 0 && i === 0), on = !!PL.w[i], cl = w.u ? col(w.u[0]) : 'var(--brand)';
      return `<div class="card pw${on ? ' pdone' : ''}${now ? ' pnow' : ''}" id="pw-${i}" style="--c:${cl}">
        <div class="phead"><label class="ptick"><input type="checkbox" data-pw="${i}"${on ? ' checked' : ''}><span>${on ? '✓' : ''}</span></label>
        <div style="flex:1;min-width:0"><div class="tiny">Week ${i + 1} · ${fmt(a)} to ${fmt(b)}${now ? ` · <b style="color:var(--c)">${c < 0 ? 'Starts Sunday' : 'This week'}</b>` : ''}</div><h3 style="margin:2px 0">${esc(w.p2)}</h3></div></div>
        <div class="pgrid"><div><div class="plab">Paper II · weekdays + 3 h weekend</div><div>${lk(w.l2)}${(w.u || []).map(n => `<a class="chip" href="#weight-${n}" style="border:1.5px solid var(--brand);background:transparent;color:var(--brand)">${ic('chart-column')} U${n} weightage</a>`).join('')}</div>${w.theory ? '<div class="tiny">Theory only: these units rarely need long sums.</div>' : ''}</div>
        <div><div class="plab" style="color:#b45309">Paper I · weekend 2 h</div><div class="small"><b>Sat 1 h GS:</b> ${esc(w.p1)}</div><div>${lk(w.l1)}</div>
        <div class="small"><b>Sun 30 min Aptitude:</b> <a href="${w.apt[1]}">${esc(w.apt[0])}</a> · <b>Sun 30 min Tamil:</b> <a href="${w.ta[1]}">${esc(w.ta[0])}</a></div></div></div>
        ${w.apply ? `<div class="hook">${ic('triangle-alert')} Apply online by Wed 6 Jan, 11:59 PM.</div>` : ''}${i === 4 ? `<div class="tiny">Correction window 10 to 12 Jan, if you need to fix the form.</div>` : ''}</div>`; }).join('');
    const nowW = PLAN[c] ? `Now: week ${c + 1}. Paper 2: ${PLAN[c].p2}. Paper 1: ${PLAN[c].p1}, then ${PLAN[c].apt[0]} and Tamil.` : c < 0 ? 'The plan starts on Sunday 13 December.' : 'The 11 weeks are over.';
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Study plan'])}<h1>11-week study plan</h1>
      <div class="card hero"><p>13 Dec to 27 Feb, for an exam we expect at the end of Feb. Biggest units first, past papers in the last two weeks.</p>
        <div class="tiles"><div><b>${d}/11</b>weeks done</div><div><b>${pct}%</b>of the plan</div><div><b>${c >= 0 && c < 11 ? c + 1 : '–'}</b>this week</div><div><b>~220 h</b>in all</div></div>
        <div class="bar" style="margin-top:10px;background:rgba(255,255,255,.25)"><i style="width:${pct}%;background:#fff"></i></div></div>
      <div class="card"><h3>${ic('calendar-check')} In short</h3><ol class="small" id="pl-sum"><li>${esc(nowW)}</li>
        <li>Each weekday, 2 hours: 1 and a half hours on the topic, then 30 minutes of its past questions.</li>
        <li>Each weekend, 5 hours: 3 hours Paper 2. Saturday 1 hour General Studies. Sunday 30 minutes aptitude and 30 minutes Tamil.</li>
        <li>Apply online by 6 January, 11 59 PM. The exam date is not announced yet, so these dates may move.</li>
        <li>If you can spare 2 and a half hours at weekends, give the extra half hour to General Studies.</li>
        <li>இந்த வாரம் ஒரு பாடம் முடித்ததும் டிக் போடுங்கள். ஜனவரி 6-க்குள் விண்ணப்பிக்க மறக்காதீர்கள்.</li></ol>
        <div class="row">${sayBtn('pl-sum')}${c >= 0 && c < 11 ? `<a class="btn sm go" href="#pw-${c}" data-jump="${c}">${ic('play')} Go to this week</a>` : ''}</div></div>
      <div class="card" style="border-left:5px solid var(--bad)"><h3>${ic('triangle-alert')} Key dates · Notification 14/2026</h3>
        <div class="tw"><table><tr><th>Apply online</th><td>8 Dec 2026 to <b>6 Jan 2027, 11:59 PM</b></td></tr><tr><th>Correction window</th><td>10 to 12 Jan 2027</td></tr>
        <tr><th>Exam date</th><td>Not announced yet. Watch tnpsc.gov.in. This plan assumes the end of Feb.</td></tr><tr><th>Your papers</th><td>Paper I (code 503) + Paper II EEE (code 400)</td></tr>
        <tr><th>Fee</th><td>Rs 100 exam fee, plus Rs 150 one-time registration if not done</td></tr></table></div>
        <label class="row small" style="margin-top:10px;cursor:pointer"><input type="checkbox" id="pl-app"${PL.applied ? ' checked' : ''}> <b>I have applied online</b></label></div>
      <div class="card"><h3>Posts you can pick with the EEE paper</h3><ul class="small"><li><b>AE Electrical, TNPDCL (3266):</b> 539 posts, Rs 39,800 to 1,26,500</li><li><b>AE Electrical, Greater Chennai Corporation (3861):</b> 15 posts, Rs 56,300 to 1,78,000</li><li><b>AE Electrical, TNSIDCO (3855):</b> 1 post</li></ul><p class="tiny">Vacancy numbers are tentative.</p></div>
      <div class="card"><h3>Marks that decide your rank</h3><ul class="small"><li><b>Paper I:</b> Tamil test is pass only (60 of 150). General Studies 75 + Aptitude 25 = 150 marks that count.</li><li><b>Paper II:</b> 200 questions, 300 marks.</li><li><b>Minimum to be ranked:</b> Paper I B+C plus Paper II together 180 (general) or 135 (reserved).</li><li>55 of the 75 GS questions come from three units: TN history and culture, Economy and TN admin, Polity.</li></ul></div>
      <h2>Week by week</h2><p class="small muted">Tick a week when it is done. Ticks stay on this device.</p>${weeks}
      <div class="card"><h3>If the exam date moves</h3><p class="small">TNPSC has not announced the date. When it does, the weeks will be shifted to fit. If your GATE attempt falls in week 8 or 9, keep that week light and push the theory units by a few days.</p></div>`;
    $$('[data-pw]').forEach(x => x.onchange = () => { const i = +x.dataset.pw; if (x.checked) PL.w[i] = Date.now(); else delete PL.w[i]; savePl(); vPlan().then(() => { const e = $('#pw-' + i); if (e) e.scrollIntoView({ block: 'center' }); }); toast(x.checked ? `Week ${i + 1} done. நல்லது!` : `Week ${i + 1} un-ticked`); });
    $('#pl-app').onchange = e => { PL.applied = e.target.checked ? Date.now() : 0; savePl(); toast(e.target.checked ? 'Marked as applied' : 'Not applied yet'); };
    $$('[data-jump]').forEach(a => a.onclick = e => { e.preventDefault(); const x = $('#pw-' + a.dataset.jump); if (x) x.scrollIntoView({ behavior: 'smooth' }); });
  }

  async function vHome() {
    setNav('home'); const I = await units(), R = ready();
    const U = R.length ? await unit(R[0].n) : null;
    let warm = '';
    if (U) { const day = Math.floor(Date.now() / 864e5), it = U.items[day % U.items.length];
      warm = `<div class="card warm" style="--u:${U.col}"><div class="tiny">Today's warm-up · Unit ${U.n}</div><h3>${esc(it.title)}</h3><p id="wd">${esc(it.warm.what)}</p><div class="hook">${ic('lightbulb')} ${esc(it.warm.hook)}</div>
        <div class="row">${sayBtn('wd')}<a class="btn sm go" href="#u${U.n}-${it.id}-read">Read it</a><a class="btn sm" href="#u${U.n}-${it.id}-tn">TNPSC questions</a></div></div>`; }
    const tot = Object.keys(P.a).length, right = Object.values(P.a).filter(x => x[0]).length, R0 = TV.results(), big = R0.filter(r => r.n === 200);
    const tile = (a, b) => `<div><b>${a}</b>${b}</div>`;
    main.innerHTML = `<div class="card hero"><h1>TNPSC AE · Electrical</h1><p id="hh">Every question has the same marks, and about 7 in 10 are theory. So miss no theory point, do short sums only, and practise with real papers.</p>${sayBtn('hh')}
      <a class="tiles" href="${R0.length ? '#marks' : '#facts'}">${R0.length ? tile(TV.mk(R0[0].r), `marks in the last exam, of ${R0[0].n * 1.5}`) + tile(big.length ? TV.mk(Math.max(...big.map(r => r.r))) : '–', 'best, of 300') : tile(200, 'questions, 3 hours') + tile(300, 'marks, 1½ each')}${tile(tot, 'questions answered')}${tile(tot ? Math.round(right / tot * 100) + '%' : '54 s', tot ? 'right' : 'for each question')}</a></div>
      ${TV.resumeCard()}${TV.modeTiles()}${P.last ? `<a class="btn go" href="${P.last}">${ic('play')} Continue the topic you were reading</a>` : ''}
      ${planCard()}${warm}
      <h2>Syllabus units</h2><div class="units">${I.units.map(unitCard).join('')}</div>`;
  }
  function unitCard(u) {
    return u.ready ? `<a class="unit" href="#u${u.n}" style="--c:${u.col}"><div class="k">Unit ${u.n} · ${u.q} official Qs</div><h3>${esc(u.name)}</h3><div class="small muted">${u.tn} TNPSC Qs · ${u.nq} questions in all · ${100 - u.num}% theory</div><div class="bar" style="margin-top:8px"><i style="width:${pctUnit(u)}%"></i></div></a>`
      : `<div class="unit soon" style="--c:${u.col}"><div class="k">Unit ${u.n} · ${u.q} official Qs</div><h3>${esc(u.name)}</h3><div class="small muted">Coming next – after you review Unit 5</div></div>`;
  }
  const pctUnit = u => { const U = UD[u.n]; if (!U) return 0; const L = Object.keys(U.Q); return Math.round(L.filter(q => P.a[q]).length / L.length * 100); };

  async function vUnits() { setNav('units'); const I = await units(); for (const u of ready()) await unit(u.n);
    main.innerHTML = `<h1>Syllabus</h1><p class="muted">The official TNPSC Code 400 syllabus in 10 units, plus Paper I (Aptitude, General Studies, Tamil). Open a unit to study it item by item.</p><div class="units">${I.units.map(unitCard).join('')}</div>`; }

  async function vUnit(n) {
    setNav('units'); const U = await unit(n);
    const parts = U.parts.map(p => `<div class="part" style="--u:${U.col}"><h2>${esc(p.name)}</h2>${U.items.filter(i => i.part === p.k).map((it, k) => {
      const d = Math.round(done(U, it) * 100);
      return `<a class="item" href="#u${n}-${it.id}" style="--u:${U.col}"><span class="n">${it.id.toUpperCase()}</span><span class="t"><b>${esc(it.title)}</b><span class="tiny">${it.tn.length} TNPSC · ${it.tneb.length + it.gate.length + it.ese.length} practice${d ? ` · <span class="done">${d}% done</span>` : ''}</span></span><span>›</span></a>`; }).join('')}</div>`).join('');
    main.innerHTML = `${crumbs(['#units', 'Syllabus'], [0, 'Unit ' + n])}<div class="card" style="border-top:5px solid ${U.col}"><div class="tiny">Unit ${n}</div><h1>${esc(U.name)}</h1>
      <div class="row small"><span class="chip">${U.q} official questions</span><span class="chip">${Math.min(...U.act)}–${Math.max(...U.act)} asked in the last 4 papers</span>${n <= 10 ? `<a class="chip" href="#weight-${n}">${ic('chart-column')} Topic weightage</a>` : ''}</div>
      <h3>How to approach this unit</h3><ul id="how">${U.how.map(x => `<li>${esc(x)}</li>`).join('')}</ul><div class="row">${sayBtn('how')}<button class="btn sm" id="off">${ic('download')} Save this unit for offline</button><a class="btn sm" href="../tnpsc/${unitPdf(n)}" target="_blank" rel="noopener">${ic('file-text')} Unit PDF</a><a class="btn sm" href="#mock-${n}">${ic('timer')} Test on this unit</a>${n <= 10 ? `<a class="btn sm" href="#strat-${n}">${ic('target')} Strategy</a>` : ''}</div>
      <details><summary class="small"><b>Official syllabus text</b></summary><p class="small muted">${esc(U.syl)}</p></details></div>${coverage(U)}${parts}`;
    $('#off').onclick = () => saveOffline(U);
  }
  // Paper I: syllabus topic -> past Qs -> % in school books -> lesson to read first, and the school-book PDFs
  function coverage(U) {
    const B = U.B; if (!B) return '';
    const tag = { 11: 'U11-Aptitude', 12: 'U12-GS', 13: 'U13-Tamil' }[U.n];
    const rows = U.items.map(it => {
      const n = it.tn.length;
      if (B.skip.includes(it.id)) return `<tr><td>${esc(it.title)}</td><td>${n}</td><td>–</td><td class="tiny">Not in school books – use the past questions</td></tr>`;
      const hit = it.tn.map(q => B.map[q]).filter(Boolean), c = {};
      hit.forEach(m => { const k = bkName(m) + (m.unit ? ' · ' + m.unit : ''); c[k] = (c[k] || 0) + 1; });
      const top = Object.entries(c).sort((a, b) => b[1] - a[1])[0];
      return `<tr><td>${esc(it.title)}</td><td>${n}</td><td>${n ? Math.round(hit.length / n * 100) : 0}%</td><td class="tiny">${top ? esc(top[0]) + ` (${top[1]})` : '–'}</td></tr>`; }).join('');
    const pdf = k => `../tnpsc/school-books/TNPSC-AE-Paper1-${tag}-School-Books-part${k}.pdf`;
    return `<div class="card"><h3>${ic('book-marked')} Syllabus → past questions → school book</h3><p class="small muted">For each topic: how many TNPSC questions, how many are in the Samacheer school books, and the lesson to read first. Open any question and press "Show answer" to see its book, class, term, lesson and page.</p>
      <div class="tw"><table class="cov"><tr><th>Topic</th><th>Qs</th><th>In books</th><th>Read first</th></tr>${rows}</table></div>
      <div class="row"><a class="btn sm" href="${pdf(1)}" target="_blank" rel="noopener">${ic('book-marked')} School-book PDF · part 1</a><a class="btn sm" href="${pdf(2)}" target="_blank" rel="noopener">${ic('book-marked')} Part 2</a></div></div>`;
  }
  async function saveOffline(U) {
    const L = [...new Set([...Object.values(U.Q).map(q => (q.img || q.fig || [])[0]), ...U.items.flatMap(i => (i.read.fig || []).map(f => f.img[0]))].filter(Boolean))];
    toast(`Saving ${L.length} pictures…`); let k = 0;
    for (let i = 0; i < L.length; i += 8) await Promise.all(L.slice(i, i + 8).map(u => fetch(u).then(() => k++).catch(() => {})));
    toast(`Saved ${k} of ${L.length} – Unit ${U.n} now works offline.`);
  }

  async function vItem(n, id, tab) {
    setNav('units'); const U = await unit(n), it = itemOf(U, id); if (!it) return vUnit(n);
    tab ||= 'warm'; P.last = location.hash; P.seen[n + id] = Date.now(); save();
    const k = U.items.indexOf(it), prev = U.items[k - 1], next = U.items[k + 1];
    if (tab === 'prac') tab = ['tneb', 'gate', 'ese'].find(k => it[k].length) || 'tn';   // old links
    const tabs = [['warm', ic('flame') + ' Warm-up'], ['read', ic('book-open-text') + ' Read'], ['tn', `${ic('circle-help')} TNPSC (${it.tn.length})`],
      ...[['tneb', 'notebook-pen', 'TNEB'], ['gate', 'notebook-pen', 'GATE 1-mark'], ['ese', 'notebook-pen', 'ESE']].filter(([k]) => it[k].length).map(([k, i, l]) => [k, `${ic(i)} ${l} (${it[k].length})`])];
    let body = '';
    const dp = await depthCard(n, id, U.col, tab === 'warm' || tab === 'read') + (tab === 'warm' || tab === 'read' ? await TV.classLinks(n, id) : '');
    if (tab === 'warm') body = `<div class="card warm" style="--u:${U.col}"><div id="wm"><p>${esc(it.warm.what)}</p><div class="hook">${ic('lightbulb')} Memory hook: ${esc(it.warm.hook)}</div>
        <h3>How TNPSC asks it</h3><ul>${it.warm.asks.map(a => `<li>${esc(a)}</li>`).join('')}</ul><h3>Study idea</h3><p>${esc(it.warm.idea)}</p></div>${sayBtn('wm')}</div>
        <div class="card"><div class="tiny">Syllabus words</div><p class="small">${esc(it.syl)}</p><div class="row"><a class="btn go" href="#u${n}-${id}-read">${ic('book-open-text')} Read the theory</a><a class="btn" href="#u${n}-${id}-tn">${ic('circle-help')} See how TNPSC asks</a></div></div>`;
    if (tab === 'read') body = readHtml(U, it);
    if (tab === 'tn') body = qList(U, 'tn', it.tn, 'No TNPSC question has been asked on this item in the papers we have – it can still come. Read it and try the TNEB / GATE tabs.');
    if (['tneb', 'gate', 'ese'].includes(tab)) body = qList(U, tab, it[tab], 'No questions of this type for this item yet.');
    main.innerHTML = `${crumbs(['#units', 'Syllabus'], ['#u' + n, 'Unit ' + n], [0, it.id.toUpperCase()])}<h1 style="--u:${U.col}">${esc(it.title)}</h1>
      <div class="tabs" style="--u:${U.col}">${tabs.map(([t, l]) => `<a href="#u${n}-${id}-${t}" ${t === tab ? 'aria-current="page"' : ''}>${l}</a>`).join('')}</div>${dp}${body}
      <div class="row" style="justify-content:space-between;margin-top:18px">${prev ? `<a class="btn sm" href="#u${n}-${prev.id}-${tab}">‹ ${esc(prev.title.slice(0, 26))}</a>` : '<span></span>'}${next ? `<a class="btn sm go" href="#u${n}-${next.id}-${tab}">${esc(next.title.slice(0, 26))} ›</a>` : ''}</div>`;
    restore(); scrollTo(0, 0);
  }
  function readHtml(U, it) {
    const r = it.read, o = [];
    if (it.concepts.length) o.push(`<div class="card"><h3>Key points <span class="tiny">from TNPSC, TNEB and GATE 1-mark questions</span></h3><div id="kp">${it.concepts.map(c => `<div class="concept"><p>${sub(esc(c.t))}</p><span>${c.s.map(s => `<span class="chip ${EXN[s.split(' ')[0]] ? EXN[s.split(' ')[0]][0] : 'tneb'}">${esc(s)}</span>`).join('')}</span></div>`).join('')}</div>${sayBtn('kp')}</div>`);
    if (r.notes) o.push(`<div class="card"><h3>Notes</h3><ul id="nt">${r.notes.map(x => `<li>${esc(x)}</li>`).join('')}</ul>${sayBtn('nt')}</div>`);
    const info = f => `<figure class="info"><div class="iban">${f.title}</div><img loading="lazy" src="${f.img[0]}" width="${f.img[1]}" height="${f.img[2]}" alt="">`
      + `<div class="fxboxes">${f.boxes.map(([h, t, c]) => `<div class="fxb fx-${c}"><b>${h}</b>${t}</div>`).join('')}</div><div class="ibot">${f.bottom}</div>`
      + `${f.qq ? `<div class="qq">Quick check: ${f.qq} <b>→ ${f.qa}</b></div>` : ''}</figure>`;
    if (r.fig) o.push(`<h2>Diagrams</h2>` + r.fig.map((f, k) => f.boxes ? info(f) : `<figure><img loading="lazy" src="${f.img[0]}" width="${f.img[1]}" height="${f.img[2]}" alt="${esc(f.title)}"><figcaption><b>Fig ${k + 1}. ${esc(f.title)}</b> – ${f.cap}${f.qq ? `<div class="qq">Quick check: ${f.qq} <b>→ ${f.qa}</b></div>` : ''}</figcaption></figure>`).join(''));
    if (r.f) o.push(`<h2>Formulas</h2>` + r.f.map(f => `<div class="fbox"><div class="fn">${f.name}</div>${f.f.map(z => `<div class="ff">${z}</div>`).join('')}${f.notes.map(z => `<div class="fno">${z}</div>`).join('')}</div>`).join(''));
    if (r.tab) o.push(`<h2>Compare</h2>` + r.tab.map(t => `<div class="tw"><b class="small">${t.title || ''}</b><table><tr>${(t.head || []).map(h => `<th>${h}</th>`).join('')}</tr>${t.rows.map(row => `<tr>${row.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</table></div>`).join(''));
    if (r.terms) o.push(`<div class="card"><h3>Words to know</h3><div id="tm">${r.terms.map(([a, b]) => `<div class="concept"><p><b>${a}</b> – ${b}</p></div>`).join('')}</div>${sayBtn('tm')}</div>`);
    if (r.why) o.push(`<div class="card"><h3>Why it happens</h3>${r.why.map(([a, b]) => `<div class="pair"><span>${a} →</span><span class="muted">${b}</span></div>`).join('')}</div>`);
    if (r.mis) o.push(`<div class="card"><h3>Traps</h3>${r.mis.map(([a, b]) => `<div class="pair"><span class="x">✗ ${a}</span><span class="o">✓ ${b}</span></div>`).join('')}</div>`);
    if (r.sums) o.push(`<h2>TNEB solved sums</h2>` + r.sums.map(s => `<div class="sum"><div class="st">${s.title}</div>${s.steps.map(([a, b]) => `<div class="ln"><span>${a}</span><div>${b.join('<br>')}</div></div>`).join('')}${s.trap ? `<div class="ln"><span>Trap</span><div>${s.trap}</div></div>` : ''}</div>`).join(''));
    return o.join('') || '<div class="card">Reading material for this item is in the Warm-up and the unit PDF.</div>';
  }

  async function vTnq(n, src) {
    setNav('tnq'); await units(); src ||= 'tn';
    const stabs = (base, cnt) => `<div class="tabs">${SRCS.filter(([k]) => cnt(k)).map(([k, l]) => `<a href="${base}-${k}" ${k === src ? 'aria-current="page"' : ''}>${esc(l)} (${cnt(k)})</a>`).join('')}</div>`;
    if (!n) { for (const u of ready()) await unit(u.n);
      const c = (u, k) => UD[u.n].items.reduce((a, i) => a + i[k].length, 0), tot = k => ready().reduce((a, u) => a + c(u, k), 0);
      main.innerHTML = `<h1>Questions, topic-wise</h1>${TV.qTabs('#tnq')}<p class="muted">${SRCS.find(x => x[0] === src)[2]} Pick a unit.</p>${stabs('#tnq', tot).replace('class="tabs"', 'class="tabs flat"')}
        <div class="units">${ready().filter(u => c(u, src)).map(u => `<a class="unit" href="#tnq-${u.n}-${src}" style="--c:${u.col}"><div class="k">Unit ${u.n}</div><h3>${esc(u.name)}</h3><div class="small muted">${c(u, src)} ${esc(SRCS.find(x => x[0] === src)[1])} questions</div></a>`).join('')}</div>`; return; }
    const U = await unit(n), c = k => U.items.reduce((a, i) => a + i[k].length, 0);
    if (!c(src)) src = 'tn';
    const all = byKind(U, U.items.flatMap(i => i[src]));
    main.innerHTML = `${crumbs(['#tnq-' + src, 'Questions'], [0, 'Unit ' + n])}<h1>${esc(U.name)}</h1>${stabs('#tnq-' + n, c)}<p class="muted small">${SRCS.find(x => x[0] === src)[2]} Answers save automatically.</p>${kindBar()}${scoreBar(all)}` +
      U.parts.map(p => { const its = U.items.filter(i => i.part === p.k).map(it => [it, byKind(U, it[src])]).filter(([, L]) => L.length);
        return its.length ? `<div class="part" style="--u:${U.col}"><h2>${esc(p.name)}</h2>${its.map(([it, L]) => `<h3>${esc(it.title)} <span class="tiny">${L.length}</span></h3>${L.map(q => qCard(U, q)).join('')}`).join('')}</div>` : ''; }).join('');
    restore();
  }

  /* ---------- make my own test (runs in the exam screen of exams.js) ---------- */
  async function vMock(n) {
    const weak = n === 'w'; if (weak) n = 0;
    setNav('exam'); await units(); const R = ready(); await Promise.all([...R.map(u => unit(u.n)), unit('me')]);
    const MQ = ['me', 'mm', 'mh'].flatMap(k => Object.keys(UD[k].Q).map(id => [k, id])), bad = id => P.a[id] && !P.a[id][0];   // practice papers count for “my wrong answers” too
    const wrong = R.reduce((a, u) => a + Object.keys(UD[u.n].Q).filter(bad).length, 0) + MQ.filter(x => bad(x[1])).length;
    main.innerHTML = `${crumbs(['#exam', 'Exams'], [0, 'Make my own test'])}<h1>Make my own test</h1><div class="card"><p class="small muted" id="mki">Choose what you want to test. It opens in the same screen as the real computer test, with 54 seconds for each question.</p>${sayBtn('mki')}
      <h3>Units</h3><div class="seg" id="mu">${R.map(u => `<label><input type="checkbox" value="${u.n}" ${!n || +n === u.n ? 'checked' : ''}><span>${u.n <= 10 ? u.n + ' · ' : ''}${esc(u.name)}</span></label>`).join('')}</div>${n ? '' : '<button class="btn sm" id="mnone" style="margin-top:8px">Clear all units</button>'}
      <h3>Questions</h3>${TV.seg('mn', [[10, '10'], [25, '25'], [50, '50'], [100, '100']], 25)}
      <h3>From</h3>${TV.seg('ms', [['all', 'All sources'], ['tn', 'TNPSC only'], ['weak', `My wrong answers (${wrong})`], ['new', 'Not tried yet']], weak ? 'weak' : 'all')}
      <h3>Type</h3>${TV.seg('mt', [['all', 'All'], ['th', 'Theory only'], ['nu', 'Sums only']], 'all')}
      <h3>Choose your exam hall</h3>${TV.modePick()}
      <div class="row" style="margin-top:16px"><button class="btn go big" id="start">${ic('play')} Start</button></div></div>`;
    if ($('#mnone')) $('#mnone').onclick = () => $$('#mu input').forEach(i => { i.checked = false; });
    $('#start').onclick = () => {
      const us = $$('#mu input:checked').map(i => +i.value), cnt = +TV.pick('mn'), src = TV.pick('ms'), ty = TV.pick('mt');
      if (!us.length) return toast('Choose at least one unit.');
      let L = us.flatMap(u => Object.keys(UD[u].Q).map(id => [u, id]));
      if (src === 'tn') L = L.filter(([u, id]) => UD[u].Q[id].ex === 'TNPSC');
      if (src === 'weak') L = L.concat(MQ.filter(([k, id]) => us.includes(UD[k].Q[id].u))).filter(([, id]) => bad(id));
      if (src === 'new') L = L.filter(([, id]) => !P.a[id]);
      if (ty !== 'all') L = L.filter(([u, id]) => (ty === 'nu') === !!UD[u].Q[id].num);
      if (!L.length) return toast(src === 'weak' ? 'No wrong answers here yet. நல்லது!' : 'No question matches these choices.');
      for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; }
      L = L.slice(0, cnt); if (TV.running() && !confirm(`Your unfinished exam (${TV.running().name}) will be removed. Start this test?`)) return;
      const nm = us.length === 1 ? UD[us[0]].name : us.length === R.length ? 'All units' : us.length + ' units';
      TV.begin({ id: 'own', name: (src === 'weak' ? 'My wrong answers' : 'My test') + ' · ' + nm, q: L, min: L.length * 0.9, md: TV.pick('xm') });
    };
  }

  async function vMe() {
    setNav('menu'); await units(); for (const u of ready()) await unit(u.n);
    const rows = ready().map(u => { const U = UD[u.n]; return U.items.map(it => { const L = qsOf(U, it).filter(q => P.a[q]), r = L.filter(q => P.a[q][0]).length; return [U, it, L.length, r, qsOf(U, it).length]; }); }).flat();
    const tried = rows.filter(x => x[2]), weak = tried.filter(x => x[3] / x[2] < 0.7).sort((a, b) => a[3] / a[2] - b[3] / b[2]);
    const all = ready().flatMap(u => Object.keys(UD[u.n].Q).filter(id => P.a[id]).map(id => [u.n, id, P.a[id][0]]));
    const ut = ready().map(u => { const A = all.filter(x => x[0] === u.n), r = A.filter(x => x[2]).length; return [UD[u.n], A.length, r]; }).filter(x => x[1]);
    const wrong = all.filter(x => !x[2]).length;
    main.innerHTML = `<h1>My progress</h1><p class="small muted">Saved on this phone only.</p>
      ${TV.results().length ? `<h2>My marks</h2>${TV.results().slice(0, 3).map(TV.resRow).join('')}<a class="btn sm" href="#marks">${ic('trophy')} All my marks</a>` : ''}
      ${ut.length ? `<div class="card"><h3>${ic('chart-column')} Unit-wise result</h3>${ut.sort((a, b) => a[2] / a[1] - b[2] / b[1]).map(([U, a, r]) => { const p = Math.round(r / a * 100), c = p < 50 ? 'var(--bad)' : p < 70 ? 'var(--acc)' : 'var(--ok)'; return `<a class="item" href="#u${U.n}" style="--u:${U.col}"><span class="n">${U.n}</span><span class="t"><b>${esc(U.name)}</b><span class="tiny"><b style="color:${c}">${r}/${a} right (${p}%)</b>${p < 50 ? ' · ' + ic('triangle-alert') + ' weak' : ''}</span><div class="bar"><i style="width:${p}%;background:${c}"></i></div></span>›</a>`; }).join('')}</div>` : '<div class="card"><p>Answer some questions or take an exam – your weak topics will show here.</p></div>'}
      ${weak.length ? `<div class="card"><h3>${ic('triangle-alert')} Where I am weak – revise these first</h3><p class="tiny">Topics below 70% right, weakest first. Tap to read again.</p>${weakHtml(all.filter(([u, id]) => weak.some(([U, it]) => U.n === u && itemOfQ(U, id) === it)))}
        ${wrong ? `<div class="row" style="margin-top:8px"><a class="btn go" href="#mock-w">${ic('timer')} Test my ${wrong} wrong answers</a><a class="btn" href="#wrong">${ic('circle-x')} See them</a></div>` : ''}</div>` : ''}
      <div class="card"><h3>Every syllabus item</h3>${rows.map(([U, it, a, r, t]) => `<a class="item" href="#u${U.n}-${it.id}" style="--u:${U.col}"><span class="n">${it.id.toUpperCase()}</span><span class="t"><b>${esc(it.title)}</b><span class="tiny">${a}/${t} tried${a ? ` · ${Math.round(r / a * 100)}% right` : ''}</span><div class="bar"><i style="width:${t ? a / t * 100 : 0}%;background:${U.col}"></i></div></span></a>`).join('')}</div>`;
  }

  /* ---------- memory mind maps (#tricks, #tricks-5): one light image per formula family; data/maps.json + img/maps/*.svg from tools/tnpsc/mind_maps.py ---------- */
  let MT = null; const mtGet = async () => MT ||= await get('data/maps.json');
  const MCK = JSON.parse(localStorage.getItem('tn-mm') || '{}'); const mcSave = () => localStorage.setItem('tn-mm', JSON.stringify(MCK));
  function sayTa(btn, text) {
    const S = window.speechSynthesis; if (!S) return toast('Read-aloud is not available in this browser.');
    const on = btn.dataset.on; S.cancel(); $$('.say').forEach(idle);
    if (on) return;
    const u = new SpeechSynthesisUtterance(text.replace(/\s+/g, ' ').replace(/[✓✗→⇒⚠💡🎬↳•]/g, ' '));
    const v = S.getVoices().find(v => /^ta/i.test(v.lang)); u.lang = v ? v.lang : 'ta-IN'; if (v) u.voice = v;
    u.rate = +(localStorage.getItem('tn-rate') || 0.95);
    u.onend = u.onerror = () => idle(btn);
    btn.dataset.on = 1; btn.textContent = '⏹ Stop'; S.speak(u);
    if (!v && !MT_WARNED) { MT_WARNED = 1; toast('No Tamil voice on this device, so it may read in English. Add Tamil in your phone’s text-to-speech settings.'); }
  }
  let MT_WARNED = 0;
  function mapCard(c, U) {
    const done = MCK[c.id], src = `img/maps/${c.id}.svg?v=${MT.v}`;
    return `<div class="card mc" style="--u:${U.col}" id="${c.id}">
      <div class="mc-h"><span class="tiny">Unit ${c.u} · ${esc(U.name)} · ${c.n} formulas</span><button class="mk${done ? ' on' : ''}" data-mk="${c.id}" aria-pressed="${!!done}">${done ? '✓ தெரியும்' : 'தெரியுமா?'}</button></div>
      <h3>${esc(c.t)}</h3>
      <div class="small muted">ஒரே பொருள்: ${esc(c.obj)}</div>
      <a class="mm" href="${src}" target="_blank" rel="noopener" title="Open full size"><img src="${src}" alt="Mind map: ${esc(c.t)}" loading="lazy" decoding="async"></a>
      <div class="tiny muted" style="margin-top:4px">Tap the picture to open it full size (zoom or save).</div>
      <div id="${c.id}-r" hidden>${esc(c.say)}</div>
      <details class="mc-q"><summary><b>Quick check:</b> ${esc(c.q)} <span class="tiny">(tap for answer)</span></summary><div class="mc-a">${esc(c.a)} <span class="tiny">· checked by calculation</span></div></details>
      <div class="row"><button class="say" data-ta="1" data-sayta="${c.id}-r">${ic('volume-2')} தமிழில் கேள்</button><a class="btn sm" href="#u${c.u}-${c.it}-read">${ic('book-open')} Read the topic</a></div></div>`;
  }
  async function vTricks(n) {
    setNav('menu'); const D = await mtGet(); n = n && D.units.some(u => u.n === n) ? n : D.units[0].n;
    const U = D.units.find(u => u.n === n), C = D.maps.filter(c => c.u === n), k = C.filter(c => MCK[c.id]).length;
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Formula mind maps'])}
      <div class="card hero"><h2 style="margin:0 0 4px">${ic('lightbulb')} Formula mind maps</h2><div class="small" style="opacity:.92">ஒரு family-க்கு ஒரு படம்: மேலே parent formula, கீழே எல்லா derived formula-வும், ஒவ்வொரு அம்புக்குறியிலும் step. ஒரு map முழுக்க ஒரே பொருள் (energy = தண்ணீர் தொட்டி). கடைசியில் cross question box. ${D.maps.length} maps.</div></div>
      <div class="tabs">${D.units.map(u => `<a href="#tricks-${u.n}" style="--u:${u.col}"${u.n === n ? ' aria-current="page"' : ''}>${u.n > 10 ? (u.n === 11 ? 'Aptitude' : 'GS') : 'U' + u.n} · ${u.k}</a>`).join('')}</div>
      <div class="card" style="--u:${U.col}"><b style="color:${U.col}">Unit ${n} · ${esc(U.name)}</b><div class="small muted">${C.length} maps · ${k} marked தெரியும்</div><div class="bar" style="margin-top:6px;--c:${U.col}"><i style="width:${Math.round(k / C.length * 100)}%"></i></div></div>
      ${C.map(c => mapCard(c, U)).join('')}
      <div class="row" style="margin:14px 0">${(() => { const i = D.units.findIndex(u => u.n === n), nx = D.units[i + 1]; return nx ? `<a class="btn go" href="#tricks-${nx.n}">Next: ${esc(nx.name)} ›</a>` : ''; })()}</div>`;
    window.scrollTo(0, 0);
  }
  main.addEventListener('click', e => {
    const t = e.target.closest('[data-sayta]'); if (t) { const el = $('#' + t.dataset.sayta); if (el) sayTa(t, el.innerText); return; }
    const m = e.target.closest('[data-mk]'); if (m) { const id = m.dataset.mk; MCK[id] ? delete MCK[id] : (MCK[id] = Date.now()); mcSave(); m.classList.toggle('on', !!MCK[id]); m.setAttribute('aria-pressed', !!MCK[id]); m.textContent = MCK[id] ? '✓ தெரியும்' : 'தெரியுமா?'; }
  });

  /* ---------- Pyramid coaching classes: data/pyramid-classes.json (read from the course site in Chrome, 19 Dec 2026) ---------- */
  let PY = null; const py = async () => PY ||= await get('data/pyramid-classes.json');
  const PYR = JSON.parse(localStorage.getItem('tn-pyr') || '{}'); const pySave = () => localStorage.setItem('tn-pyr', JSON.stringify(PYR));
  const pyDate = s => new Date(s + 'T00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'short' });
  async function vClasses() {
    setNav('menu'); const D = await py();
    const row = (c, k) => { const on = !!PYR[k];
      return `<div class="phead" style="padding:8px 0;border-top:1px solid var(--line)"><label class="ptick" title="Tick when you have revised this class"><input type="checkbox" data-py="${esc(k)}"${on ? ' checked' : ''}><span>${on ? '✓' : ''}</span></label>
        <div style="flex:1;min-width:0"><b>${esc(c.t)}</b> <span class="tiny">· added ${pyDate(c.added)} · ${esc(c.dur)}</span>
        <div><a class="chip" href="${esc(c.url)}" target="_blank" rel="noopener">${ic('play')} Watch on Pyramid</a>${c.note ? `<a class="chip T" href="${esc(c.note.url)}" target="_blank" rel="noopener">${ic('file-text')} ${esc(c.note.t)}</a>` : ''}</div></div></div>`; };
    const eee = D.eee.map(c => { const done = c.classes.filter((_, i) => PYR[c.id + ':' + i]).length;
      return `<div class="card" style="--c:#ea580c"><div class="tiny">${c.classes.length} classes · ${done} revised${c.unit ? ` · <a href="#u${c.unit}">Unit ${c.unit}</a>` : ''}</div><h2 style="margin:2px 0 6px"><a href="${esc(c.url)}" target="_blank" rel="noopener">${esc(c.name)}</a></h2>
        ${c.classes.map((x, i) => row(x, c.id + ':' + i)).reverse().join('')}</div>`; }).join('');
    const gs = D.gs.map(g => `<div class="phead" style="padding:8px 0;border-top:1px solid var(--line)"><div style="flex:1;min-width:0"><a href="${esc(g.url)}" target="_blank" rel="noopener"><b>${esc(g.name)}</b></a> <span class="tiny">· ${g.count} classes · ${esc(g.hours)}</span>
      ${g.pdfs.length ? `<div>${g.pdfs.map(p => `<a class="chip T" href="${esc(g.url)}" target="_blank" rel="noopener">${ic('file-text')} ${esc(p)} (PDF on site)</a>`).join('')}</div>` : ''}</div></div>`).join('');
    main.innerHTML = `${crumbs(['#home', 'Home'], [0, 'Pyramid classes'])}<h1>Pyramid coaching classes</h1>
      <p class="muted small">2026 TNEB CC EEE course on the Pyramid site, newest class first. "Watch on Pyramid" opens the class on the site (sign in there first). Tick a class once you have revised it. List checked on ${pyDate(D.checked)}; classes added after that are on the site.</p>
      <div class="row"><a class="btn sm go" href="${esc(D.site)}" target="_blank" rel="noopener">${ic('play')} All courses on Pyramid</a><a class="btn sm" href="${esc(D.notesFolder)}" target="_blank" rel="noopener">${ic('file-text')} Class notes folder (Drive)</a></div>
      <h2 style="margin-top:16px">EEE classes</h2><p class="tiny">The site has no notes or PDFs attached to these classes. The green chips are the notes made from your recordings.</p>${eee}
      <div class="card"><h3>Other class notes</h3>${D.otherNotes.map(n => `<a class="chip T" href="${esc(n.url)}" target="_blank" rel="noopener">${ic('file-text')} ${esc(n.t)}</a>`).join('')}</div>
      <h2 style="margin-top:16px">Paper I (GS) courses</h2><div class="card">${gs}</div>`;
    $$('[data-py]').forEach(x => x.onchange = () => { const k = x.dataset.py; if (x.checked) PYR[k] = Date.now(); else delete PYR[k]; pySave(); x.nextElementSibling.textContent = x.checked ? '✓' : ''; toast(x.checked ? 'Revised. நல்லது!' : 'Un-ticked'); });
  }

  /* ---------- router ---------- */
  // exams.js gets the helpers it needs from here
  const TV = window.TN_VIEWS({ $, $$, main, esc, get, toast, ic, sayBtn, units, unit, UD, itemOf, itemOfQ, qCard, qBody, optHtml, reveal, restore, right, scoreBar, setNav, crumbs, P, save });
  const TM = window.TN_MENU({ $, $$, main, esc, get, toast, ic, sayBtn, units, unit, UD, qCard, setNav, crumbs, P, TV, route, theme });
  async function route() {
    TV.leave(); TM.close(); main.classList.toggle('mid', /^#?(home|units|exam|pyq|marks|tnq|strat|me|facts|class(-\w+)?)?$/.test(location.hash));
    speechSynthesis && speechSynthesis.cancel();
    const h = location.hash.slice(1) || 'home';
    try {
      let m;
      if (h === 'home') return await vHome();
      if (h === 'units') return await vUnits();
      if ((m = h.match(/^u(\d+)$/))) return await vUnit(+m[1]);
      if ((m = h.match(/^u(\d+)-([a-z]\d)(?:-(warm|read|tn|prac))?$/))) return await vItem(+m[1], m[2], m[3]);
      if ((m = h.match(/^tnq(?:-(\d+))?(?:-(tn|tneb|gate|ese))?$/))) return await vTnq(m[1], m[2]);
      if ((m = h.match(/^mock(?:-(\d+|w))?$/))) return await vMock(m[1]);
      if ((m = h.match(/^exam(?:-(\w+))?$/))) return await (m[1] ? TV.vStart(m[1]) : TV.vExam());
      if (h === 'run') return await TV.vRun();
      if ((m = h.match(/^result-(\d+)$/))) return await TV.vResult(+m[1]);
      if ((m = h.match(/^pyq(?:-(\w+?)(?:-(\d+))?)?$/))) return await TV.vPyq(m[1], m[2] && +m[2]);
      if ((m = h.match(/^ask(?:-(\d+))?$/))) return await (m[1] ? TV.vIdea(+m[1]) : TV.vAsk());
      if ((m = h.match(/^strat(?:-(\d+))?$/))) return await (m[1] ? TV.vStratUnit(+m[1]) : TV.vStrat());
      if (h === 'marks') return await TM.vMarks();
      if (h === 'wrong') return await TM.vWrong();
      if (h === 'facts') return TM.vFacts();
      if (h === 'set') return TM.vSet();
      if (h === 'help') return TM.vHelp();
      if (h === 'notes') return vNotes();
      if (h === 'classes') return await vClasses();
      if ((m = h.match(/^class(?:-(\w+))?$/))) return await TV.vClass(m[1]);
      if (h === 'plan') return await vPlan();
      if ((m = h.match(/^tricks(?:-(\d+))?$/))) return await vTricks(m[1] && +m[1]);
      if ((m = h.match(/^weight(?:-(\d+))?$/))) return await vWeight(m[1] && +m[1]);
      if (h === 'me') return await vMe();
      return await vHome();
    } catch (e) { main.innerHTML = `<div class="card">Could not load this page (${esc(e.message)}). Check your connection and try again.</div>`; }
  }
  addEventListener('hashchange', route); route();
  // offline: once per version the exam files (all ten units and their circuit pictures, about 1 MB) are saved quietly, so a test also starts with no internet
  async function keepAll() {
    const v = (document.querySelector('script[src*="app.js"]').src.split('v=')[1] || '0'), net = navigator.connection || {};
    if (localStorage.getItem('tn-off') === v || !navigator.onLine || net.saveData || !navigator.serviceWorker.controller) return;
    const F = []; for (let n = 1; n < 11; n++) for (const k of 'ux') { const r = await fetch(`data/${k}${String(n).padStart(2, '0')}.json`); if (!r.ok) return; if (k === 'x') { const X = await r.json(); Object.values(X.Q).concat(Object.values(X.A)).forEach(q => q.fig && F.push(q.fig[0])); } }
    for (const f of F) if (!(await fetch(f)).ok) return;
    localStorage.setItem('tn-off', v);
  }
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then(() => setTimeout(() => keepAll().catch(() => {}), 5000)).catch(() => {});
})();
