/* Jan exam progress tracker.
   Everything on it comes from what UEA's January papers have asked (data/prep.json, built by
   tools/make_prep.py): the papers themselves, the Section B question types with a method for each,
   and the Section A topics in order of how many questions they get.

   State is a flat map of ticks: `done['<id>.<step>'] = timestamp`, negative once un-ticked, so the
   newest change wins when two devices merge. Minutes done today are the ticks since he started the day.

   Two phases. "learn" is all the learning plus the older papers, finished by the ready date.
   "final" is the newest papers, kept back for the days between the ready date and the first exam.
   It is a queue, not a timetable: miss a day and the hours per day go up, nothing else moves. */
(function () {
const B = window.BV, store = B.store, esc = B.esc, $ = B.$, $$ = B.$$;
const KEY = 'prep:v2';            // same key as the first tracker, so its ticks carry over
const DAY = 86400000;

let P = null;                     // data/prep.json
let root = null;                  // the live view element, for redraws

/* ------------------------------------------------------------------ dates */
const dayStart = t => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
function iso(t) { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
const today = () => iso(Date.now());
const parseISO = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d).getTime(); };

/* ------------------------------------------------------------------ state */
const blank = () => ({ v: 2, start: null, done: {}, dates: {}, buffer: 7, pace: 1 });
function load() {
  const s = store.get(KEY, null);
  if (!s || s.v !== 2) { const f = blank(); f.start = today(); store.set(KEY, f); return f; }
  return s;
}
let S = load();
/* settings carry the time they were changed, so the newest device wins when two merge */
function setOpt(name, value) { S[name] = value; S.optAt = Date.now(); save(); }
const save = () => { store.set(KEY, S); document.dispatchEvent(new Event('bv:prep-changed')); };

const isDone = k => (S.done[k] || 0) > 0;
function setDone(k, on) {
  const now = Date.now();
  S.done[k] = on ? now : -now;
  save();
}

/* ------------------------------------------------------------------ his day
   A day on the tracker starts when he presses "Start next day", never because the clock passed
   midnight: S.day = { at, by }, by 'me' once pressed. Everything ticked since `at` is today's.
   The first one is made from what is already there: the day of the last tick if that was within 12
   hours, so an evening already under way is kept. */
function day() {
  if (!S.day || !S.day.at) {
    const now = Date.now(), last = Math.max(0, ...Object.values(S.done).filter(t => t > 0 && t <= now));
    S.day = { at: dayStart(now - last < DAY / 2 ? last : now), by: 'auto' };
    store.set(KEY, S);
  }
  return S.day;
}
function nextDay() { S.day = { at: Date.now(), by: 'me' }; save(); }
/* The date the countdown uses. It stays put past midnight. A whole day missed does count, because
   the exam has come closer: from then on it follows one day behind the calendar. */
const planDay = () => { const d = new Date(dayStart(Date.now())); d.setDate(d.getDate() - 1); return Math.max(dayStart(day().at), d.getTime()); };

/* ------------------------------------------------------------------ exam dates
   Individual dates are not published yet, so everything counts down to the first day of the
   assessment window until he types a real date in. */
const dateOf = ex => S.dates[ex.id] || null;
function firstExamMs() {
  const set = P.exams.map(dateOf).filter(Boolean).map(parseISO);
  if (set.length === P.exams.length) return Math.min(...set);
  const known = set.length ? Math.min(...set) : Infinity;
  return Math.min(known, parseISO(P.window.from));
}
const buffer = () => (typeof S.buffer === 'number' ? S.buffer : 7);
const readyMs = () => firstExamMs() - buffer() * DAY;
/* days up to the ready date, which is the first exam less the buffer he wants to be finished by */
const daysLeft = () => Math.max(1, Math.ceil((readyMs() - planDay()) / DAY));
const daysToExam = () => Math.max(0, Math.ceil((firstExamMs() - planDay()) / DAY));

/* ------------------------------------------------------------------ work items */
/* Pace is how much faster he works than the listed minutes. */
const pace = () => (typeof S.pace === 'number' && S.pace > 0 ? S.pace : 1);
const mins = m => Math.max(1, Math.round(m / pace()));
const stepMins = st => st.k === 'sit' ? st.est : mins(st.est);   // a timed paper takes its full time
const sum = (a, f) => a.reduce((n, x) => n + f(x), 0);
const hrs = m => (Math.round(m / 6) / 10).toString();

function items(ex) {
  const out = [];
  const add = (kind, src, phase) => src.steps.forEach(st => {
    const k = src.id + '.' + st.k;
    out.push({ k, kind, src, step: st, ex, phase, est: stepMins(st), done: isDone(k) });
  });
  // Section B first: half the marks. One of its question types, then two topics, and so on, so the
  // calculations and the facts behind them move together. The older papers close the learning.
  const sb = ex.sectionB.slice(), tp = ex.topics.slice();
  while (sb.length || tp.length) {
    if (sb.length) add('b', sb.shift(), 'learn');
    for (let i = 0; i < 2 && tp.length; i++) add('topic', tp.shift(), 'learn');
  }
  ex.past.filter(p => p.phase === 'learn').forEach(p => add('past', p, 'learn'));
  ex.past.filter(p => p.phase === 'final').forEach(p => add('past', p, 'final'));
  return out;
}
const allItems = () => P.exams.flatMap(items);

const minutesToday = () => sum(allItems().filter(i => (S.done[i.k] || 0) >= day().at), i => i.est);

/* ------------------------------------------------------------------ the plan */
function plan() {
  const all = allItems(), cap = P.dailyCapMins;
  const left = ph => sum(all.filter(i => !i.done && i.phase === ph), i => i.est);
  const learn = left('learn'), final = left('final'), did = minutesToday();
  const inFinal = !learn || planDay() >= readyMs();
  const days = inFinal ? Math.max(1, daysToExam()) : daysLeft();
  // the day's number is set by what was left this morning, so ticking things does not lower it
  const morning = (inFinal ? learn + final : learn) + did;
  const need = Math.ceil(morning / days);
  const ifSkipped = days > 1 ? Math.ceil((morning - did) / (days - 1)) : morning - did;
  return { learn, final, did, days, need, cap, inFinal, over: need > cap, ifSkipped, togo: Math.max(0, need - did) };
}

/* The running order. Each exam is a lane; an item's place is its position in the lane over what the
   exam is worth, so a 50% paper comes round twice as often as a 25% one. Places depend only on the
   fixed list, never on ticks, so ticking something moves nothing else. */
function order() {
  const lanes = P.exams.length, out = [];
  P.exams.forEach((ex, lane) => {
    const w = ex.weight / 25;
    items(ex).forEach((it, n) => { it.key = (it.phase === 'final' ? 1e4 : 0) + (n + lane / lanes) / w; out.push(it); });
  });
  return out.sort((a, b) => a.key - b.key);
}
/* Fixed until he starts the next day: what was outstanding when this one began. Ticked items stay on it, struck through. */
function queue(limit) {
  const start = day().at, out = [];
  let m = 0;
  for (const it of order()) {
    if (it.done && (S.done[it.k] || 0) < start) continue;
    out.push(it); m += it.est;
    if (m >= limit) break;
  }
  return out;
}

/* ------------------------------------------------------------------ drawing */
const pct = (a, b) => (b ? Math.round(100 * a / b) : 0);
const bar = (a, b, cls) => `<div class="prep-bar ${cls || ''}"><i style="width:${pct(a, b)}%"></i></div>`;
function ring(p) {
  const r = 26, c = 2 * Math.PI * r;
  return `<svg class="prep-ring" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="${r}"/>
    <circle cx="32" cy="32" r="${r}" class="prep-ring-v" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - p / 100)}"/>
    </svg><span class="prep-ring-n">${p}<em>%</em></span>`;
}
const niceDate = ms => new Date(ms).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' });

/* Where a queue item goes: a paper to UEA's PDF, cards to their deck, anything else to its own card
   on this page, which holds the exact note pages. */
function target(i) {
  if (i.kind === 'past') return i.step.k === 'sit' ? { href: i.src.url, ext: true } : { jump: i.src.id };
  if (i.kind === 'b' || i.step.k === 'quiz') return { href: drillLink(i.src.id) };
  if (i.step.k === 'recall') return { href: B.hashFor('study/' + i.src.deck) };
  return { jump: i.src.id };
}
B.prepWords = w => w && w.length ? `<details class="prep-words"><summary>What the words mean</summary><dl>${w.map(([a, b]) => `<dt>${esc(a)}</dt><dd>${esc(b)}</dd>`).join('')}</dl></details>` : '';
const drillLink = (id, key) => B.hashFor('drill/' + id + (key ? '/' + key : ''));
function drillCount(id, key, n) {
  let got = 0;
  for (let i = 1; i <= n; i++) if (isDone(`q.${id}.${key}.${i}`)) got++;
  return `<em class="prep-dn${got === n ? ' is-full' : ''}">${got} of ${n}</em>`;
}
const methodRow = (t, title, how, key) => `<li><a href="${drillLink(t.id, key)}"><span><b>${esc(title)}</b>${how ? `<i>${esc(how)}</i>` : ''}</span>${drillCount(t.id, key, t.drill[key])}</a></li>`;
function tick(k, label, m) {
  return `<label class="prep-tick${isDone(k) ? ' is-done' : ''}"><input type="checkbox" data-k="${esc(k)}"${isDone(k) ? ' checked' : ''}>
    <span>${label}</span><em>${m} min</em></label>`;
}

function header() {
  const pl = plan(), all = allItems(), n = all.filter(i => i.done).length;
  const known = P.exams.filter(dateOf);
  const when = known.length
    ? P.exams.map(e => `${esc(e.short)} ${dateOf(e) ? niceDate(parseISO(dateOf(e))) : 'date not set'}`).join(' · ')
    : `Exams are between ${niceDate(parseISO(P.window.from))} and ${niceDate(parseISO(P.window.to))}. eVision has no dates yet.`;
  const ready = niceDate(readyMs());
  let line;
  if (!pl.learn && !pl.final) line = 'Everything is done.';
  else if (pl.inFinal) line = `<b>${hrs(pl.learn + pl.final)} h</b> left, ${pl.days} day${pl.days === 1 ? '' : 's'} to the first exam: <b>${hrs(pl.need)} h a day</b>.`;
  else line = `<b>${hrs(pl.learn)} h</b> to finish by <b>${ready}</b>: <b>${hrs(pl.need)} h a day</b>. Then ${hrs(pl.final)} h of the newest papers in the last ${buffer()} days.`;
  if (pl.over) line += ` That is over your ${pl.cap / 60} h.`;
  if (pl.togo && pl.days > 1) line += ` Skip the rest of today and it becomes ${hrs(pl.ifSkipped)} h a day.`;
  return `<div class="prep-top">
    <div class="prep-top-main"><h1>Jan exam progress tracker</h1><p class="prep-when">${when}</p></div>
    <div class="prep-ringwrap">${ring(pct(n, all.length))}<span class="prep-ringlab">${n} of ${all.length}</span></div>
  </div>
  <div class="prep-plan${pl.over ? ' is-over' : ''}">
    <p class="prep-aim">${line}</p>
    ${bar(pl.did, Math.max(pl.need, pl.did) || 1, 'prep-bar-day')}
    <p class="prep-daynums">${iso(day().at) === today() ? 'Today' : `Day started ${niceDate(day().at)}`}: ${hrs(pl.did)} of ${hrs(pl.need)} h
      <span><button class="prep-mini prep-next" data-act="next">Start next day</button><button class="prep-mini" data-act="dates">Exam dates</button><button class="prep-mini" data-act="buffer">Finish ${buffer()} days early</button><button class="prep-mini" data-act="pace">Pace ${pace() === 1 ? 'as listed' : pace() + '\u00d7'}</button></span></p>
  </div>`;
}

function todayPanel() {
  const q = queue(Math.max(plan().need, 30));
  if (!q.length) return '';
  const rows = q.map(i => {
    const t = target(i), name = esc(i.kind === 'past' ? `${i.ex.short} paper, ${i.src.label}` : i.src.title);
    const link = t.jump ? `<a href="#" data-jump="${esc(t.jump)}" data-ex="${esc(i.ex.id)}" class="prep-q-link">${name}</a>`
      : `<a href="${esc(t.href)}"${t.ext ? ' target="_blank" rel="noopener"' : ''} class="prep-q-link">${name}</a>`;
    return `<li class="${i.done ? 'is-ticked' : ''}"><div class="prep-q">
      <input type="checkbox" data-k="${esc(i.k)}" aria-label="${name}: ${esc(i.step.label)}"${i.done ? ' checked' : ''}>
      <span>${link}<em class="prep-q-meta">${esc(i.ex.short)} · ${i.kind === 'b' ? 'Section B · ' : ''}${esc(i.step.label)} · ${i.est} min</em></span></div></li>`;
  }).join('');
  return `<section class="prep-today"><h2>Next up</h2><ul class="prep-qlist">${rows}</ul></section>`;
}

const pagesRow = pages => `<p class="prep-pages">${pages.map(n => `<a href="${B.hashFor(n.id)}">${esc(n.title)}</a>`).join('')}</p>`;
const gapRow = m => m ? `<p class="prep-gap">${esc(m)}</p>` : '';
const allDone = o => o.steps.every(s => isDone(o.id + '.' + s.k));
const ticks = o => `<div class="prep-ticks">${o.steps.map(s => tick(o.id + '.' + s.k, esc(s.label), stepMins(s))).join('')}</div>`;

function yearsRow(ex, nums, unit) {
  return `<span class="prep-years">${nums.map((n, i) =>
    `<i class="${n ? 'is-in' : ''}" title="${esc(ex.years[i])}: ${n ? n + ' ' + unit : 'not asked'}">${esc(ex.years[i])}<b>${n || '–'}</b></i>`).join('')}</span>`;
}

function examPane(ex) {
  const its = items(ex), n = its.filter(i => i.done).length;
  const past = ex.past.map(p => `<li class="prep-topic${allDone(p) ? ' is-complete' : ''}" id="prep-${esc(p.id)}">
      <div class="prep-topic-head"><div class="prep-topic-id"><b>${esc(p.label)}</b><em>${p.phase === 'final' ? 'keep for the last week' : 'sit once the topics are done'}</em></div></div>
      ${p.note ? `<p class="prep-focus">${esc(p.note)}</p>` : ''}<p class="prep-pages"><a href="${esc(p.url)}" target="_blank" rel="noopener">Open the PDF</a></p>${ticks(p)}</li>`).join('');
  const sb = ex.sectionB.map(t => `<li class="prep-topic${allDone(t) ? ' is-complete' : ''}" id="prep-${esc(t.id)}">
      <div class="prep-topic-head"><div class="prep-topic-id"><b>${esc(t.title)}</b></div>${yearsRow(ex, t.marks, 'marks')}</div>
      <p class="prep-focus">${esc(t.asks)}</p>${B.prepWords(t.words)}
      <ol class="prep-method">${t.method.map((m, i) => methodRow(t, m.t, m.how, String(i + 1))).join('')}${methodRow(t, 'Full question', 'All the steps on one question, the way the exam asks it.', 'full')}</ol>
      ${t.try ? `<p class="prep-try"><b>Then the real one:</b> <a href="${esc(t.try.url)}" target="_blank" rel="noopener">${esc(t.try.text)}</a></p>` : ''}
      ${gapRow(t.missing)}${pagesRow(t.pages)}${ticks(t)}</li>`).join('');
  const tp = ex.topics.map(t => `<li class="prep-topic${allDone(t) ? ' is-complete' : ''}" id="prep-${esc(t.id)}">
      <div class="prep-topic-head"><div class="prep-topic-id"><b>${esc(t.title)}</b></div>${yearsRow(ex, t.asked, 'questions')}</div>
      <ul class="prep-points">${t.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul>
      ${gapRow(t.missing)}${pagesRow(t.pages)}
      <p class="prep-links"><a href="${drillLink(t.id)}">Questions ${drillCount(t.id, '1', t.drill['1'])}</a>${t.cards ? `<a href="${B.hashFor('study/' + t.deck)}">Flashcards</a>` : ''}${t.practice.map(p => `<a href="${B.hashFor('exam/' + p.id)}">Practice: ${esc(p.title)}</a>`).join('')}</p>
      ${ticks(t)}</li>`).join('');
  return `<div class="prep-pane" data-pane="${esc(ex.id)}">
    <div class="prep-exam-head"><div><p class="prep-code">${esc(ex.code)} · ${ex.weight}% of the module</p><h2>${esc(ex.title)}</h2></div>
      <div class="prep-exam-prog">${n} of ${its.length}${bar(n, its.length)}</div></div>
    <p class="prep-provided">${esc(ex.format)}</p>
    <h3>UEA's past papers</h3>
    <ul class="prep-topics">${past}</ul>
    <p class="prep-provided">UEA publishes no mark schemes with these. ${esc(ex.toget)}</p>
    <h3>Section B: what comes up <em>marks in each paper</em></h3>
    <p class="prep-provided">Tap a step for a worked example and questions on it. Then the full question, then the real one from a past paper.</p>
    <ul class="prep-topics">${sb}</ul>
    <h3>Section A: most asked first <em>questions in each paper</em></h3>
    <p class="prep-provided">Read the pages, do the cards, then the questions.</p>
    <ul class="prep-topics">${tp}</ul>
    <h3>Never asked in these papers</h3>
    <p class="prep-provided">${ex.unseen.map(esc).join(' · ')}.</p>
    <p class="prep-provided">Not counted above. They were taught, so one could still turn up: only look once the rest is done.</p>
    ${ex.extra.length ? `<h3>Extra practice <em>written for this site, not by UEA</em></h3><p class="prep-links">${ex.extra.map(p => `<a href="${B.hashFor('exam/' + p.id)}">${esc(p.title)}</a>`).join('')}</p>` : ''}
  </div>`;
}

let activeTab = store.get('prep:tab', null);
function render() {
  if (!root || !root.isConnected || !P) return;
  const top = root.scrollTop;
  if (!P.exams.some(e => e.id === activeTab)) activeTab = P.exams[0].id;
  const tabs = P.exams.map(e => {
    const its = items(e), on = e.id === activeTab;
    return `<button class="prep-tab${on ? ' is-active' : ''}" role="tab" aria-selected="${on}" data-tab="${esc(e.id)}"><b>${esc(e.short)}</b><em>${pct(its.filter(i => i.done).length, its.length)}%</em></button>`;
  }).join('');
  root.innerHTML = `<div class="prep-wrap">${header()}${todayPanel()}
    <div class="prep-tabs" role="tablist">${tabs}</div>
    ${examPane(P.exams.find(e => e.id === activeTab))}
    <p class="prep-foot"><button class="prep-mini" data-act="reset">Reset every tick</button></p></div>`;
  root.scrollTop = top;
}

function goCard(id) {
  const ex = P.exams.find(x => [...x.past, ...x.sectionB, ...x.topics].some(t => t.id === id));
  if (!ex) return;
  activeTab = ex.id; store.set('prep:tab', activeTab); render();
  const el = document.getElementById('prep-' + id);
  if (el) { el.scrollIntoView({ block: 'start' }); el.classList.add('is-hit'); setTimeout(() => el.classList.remove('is-hit'), 1600); }
}
function onClick(e) {
  const jump = e.target.closest('[data-jump]');
  if (jump) { e.preventDefault(); goCard(jump.dataset.jump); return; }
  const tab = e.target.closest('[data-tab]');
  if (tab) { activeTab = tab.dataset.tab; store.set('prep:tab', activeTab); render(); return; }
  const act = e.target.closest('[data-act]');
  if (!act) return;
  if (act.dataset.act === 'reset') {
    if (act.dataset.sure !== '1') { act.dataset.sure = '1'; act.textContent = 'Tap again to wipe every tick'; return; }
    const now = Date.now();                       // negative, so the wipe wins on the other devices too
    for (const k of Object.keys(S.done)) S.done[k] = -now;
    save(); render(); B.toast('Tracker reset');
  }
  if (act.dataset.act === 'next') {
    if (act.dataset.sure !== '1') { act.dataset.sure = '1'; act.textContent = 'Tap again to start it'; return; }
    nextDay(); render(); B.toast('New day started. Anything unticked has moved over');
  }
  if (act.dataset.act === 'dates') datesDialog();
  if (act.dataset.act === 'buffer') pick('Finish the learning this early', 'buffer', buffer(), [3, 5, 7, 10], n => `${n} days`);
  if (act.dataset.act === 'pace') pick('How fast you really work', 'pace', pace(), [1, 1.2, 1.35, 1.5, 1.75, 2], n => n === 1 ? 'As listed' : n + '\u00d7 faster');
}
function onChange(e) {
  const box = e.target.closest('input[type=checkbox][data-k]');
  if (!box) return;
  setDone(box.dataset.k, box.checked);
  render();
}
function dialog(html, onEvent) {
  const box = document.createElement('div');
  box.className = 'prep-modal';
  box.innerHTML = `<div class="prep-modal-in" role="dialog" aria-modal="true">${html}<div class="prep-modal-act"><button data-close>Done</button></div></div>`;
  document.body.appendChild(box);
  const close = () => { box.remove(); render(); };
  box.addEventListener('click', ev => { if (onEvent(ev) || ev.target.closest('[data-close]') || ev.target === box) close(); });
  return box;
}
/* one setting, each choice shown with the hours a day it leads to */
function pick(title, name, now, opts, label) {
  const was = S[name];
  const rows = opts.map(n => {
    S[name] = n; const pl = plan();
    return `<button class="prep-buf${n === now ? ' is-on' : ''}" data-v="${n}"><b>${label(n)}</b><em>${hrs(pl.need)} h a day${pl.over ? ' · over' : ''}</em></button>`;
  }).join('');
  S[name] = was;
  dialog(`<h2>${title}</h2><div class="prep-bufs">${rows}</div>`, ev => {
    const b = ev.target.closest('[data-v]');
    if (b) setOpt(name, Number(b.dataset.v));
    return !!b;
  });
}
function datesDialog() {
  const rows = P.exams.map(e => `<label class="prep-date"><span>${esc(e.title)}</span>
    <input type="date" data-ex="${esc(e.id)}" value="${esc(dateOf(e) || '')}" min="${esc(P.window.from)}" max="${esc(P.window.to)}"></label>`).join('');
  dialog(`<h2>Exam dates</h2>${rows}`, () => false).addEventListener('change', ev => {
    const i = ev.target.closest('input[data-ex]'); if (!i) return;
    const d = Object.assign({}, S.dates);
    if (i.value) d[i.dataset.ex] = i.value; else delete d[i.dataset.ex];
    setOpt('dates', d);
  });
}

/* ------------------------------------------------------------------ sync
   flashcards.js carries this in the signed-in progress blob. Ticks merge one by one, newest change
   wins; the settings (dates, days early, pace) go together, from whichever device set them last. */
function snapshot() { return { v: 2, start: S.start, done: S.done, dates: S.dates || {}, buffer: S.buffer, pace: S.pace, optAt: S.optAt || 0, day: S.day }; }
/* a day he started himself beats one made automatically; then the latest press wins */
function mergeDay(x, y) {
  if (!x || !x.at) return y;
  if (!y || !y.at) return x;
  if (x.by !== y.by) return x.by === 'me' ? x : y;
  return (x.by === 'me') === (x.at >= y.at) ? x : y;
}
function merge(a, b) {
  a = a || {}; b = b || {};
  const s = (b.optAt || 0) > (a.optAt || 0) ? b : a, o = s === a ? b : a;
  const out = { v: 2, start: a.start || b.start, done: {}, dates: s.optAt ? (s.dates || {}) : Object.assign({}, b.dates, a.dates), optAt: s.optAt || 0 };
  for (const n of ['buffer', 'pace']) out[n] = typeof s[n] === 'number' ? s[n] : o[n];
  out.day = mergeDay(a.day, b.day);
  const da = a.done || {}, db = b.done || {};
  for (const k of new Set([...Object.keys(da), ...Object.keys(db)])) {
    out.done[k] = Math.abs(db[k] || 0) > Math.abs(da[k] || 0) ? db[k] : da[k];
  }
  return out;
}
function apply(m) {
  if (!m || m.v !== 2) return;
  const before = JSON.stringify(S);
  S = merge(S, m); store.set(KEY, S);
  if (JSON.stringify(S) !== before) render();
}
B.prepSync = { snapshot, merge, apply };
/* drill.js keeps each question answered right as a tick here, and comes back to the card it left */
let openAt = null;
B.prepTicks = { is: isDone, set: setDone, open: id => { openAt = id; } };

/* A tab left open keeps running the version it loaded. When the tracker or a practice page is opened,
   look at what the site serves now and reload once if it is newer. At most every 20 seconds, and
   never twice for the same version, so it cannot loop. */
const MINE = (document.querySelector('script[src*="assets/prep.js"]') || {}).src || '';
let looked = 0;
B.prepFresh = () => {
  if (Date.now() - looked < 20000 || !MINE) return;
  looked = Date.now();
  fetch('./?fresh=' + looked, { cache: 'no-store' }).then(r => r.ok ? r.text() : '').then(t => {
    const now = (t.match(/assets\/prep\.js\?v=(\w+)/) || [])[1], mine = (MINE.match(/v=(\w+)/) || [])[1];
    if (!now || now === mine) return;
    try { if (sessionStorage.getItem('bv:fresh') === now) return; sessionStorage.setItem('bv:fresh', now); } catch (e) { return; }
    location.reload();
  }).catch(() => {});
};

/* ------------------------------------------------------------------ view */
let loading = null;
function data() {
  if (!loading) loading = fetch('data/prep.json?v=20261227g').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(j => { P = j; })
    .catch(e => { loading = null; throw e; });
  return loading;
}
B.registerView('prep', {
  title: () => 'Jan exam progress tracker', icon: 'target', cls: 'prep-host',
  show(view) {
    root = view; B.prepFresh();
    view.innerHTML = '<div class="fc-loading"><span class="books-spinner"></span> Loading the tracker…</div>';
    data().then(() => { render(); if (openAt) { goCard(openAt); openAt = null; } }).catch(() => { view.innerHTML = '<div class="pane-empty">Could not load the tracker.</div>'; });
    view.addEventListener('click', onClick);
    view.addEventListener('change', onChange);
    return () => { root = null; view.removeEventListener('click', onClick); view.removeEventListener('change', onChange); };
  },
});
document.dispatchEvent(new Event('bv:prep-ready'));
})();
