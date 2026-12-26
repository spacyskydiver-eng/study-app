/* Jan exam progress tracker.
   One job: get every topic of the three January papers from "not started" to "done", and say what
   to do next. Topic list and exam structure come from data/prep.json (built by tools/make_prep.py).

   State is a flat map of ticks: `done['<topicId>.<step>'] = timestamp`, negative once un-ticked, so
   the newest change always wins when two devices merge. Minutes done on a day are derived from
   those timestamps, so there is no separate log to keep in step.

   The plan is a queue, not a timetable. It works out how many minutes a day are left to do, caps
   that at the daily cap, and hands over the next things to do in that order. Miss a day and the
   number per day goes up on its own; the header says by how much and what it would take to get back. */
(function () {
const B = window.BV, store = B.store, esc = B.esc, $ = B.$, $$ = B.$$;
const KEY = 'prep:v2';
const DAY = 86400000;

let P = null;                     // data/prep.json
let topicById = new Map();
let examOf = new Map();           // topic id -> exam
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
const save = () => { store.set(KEY, S); document.dispatchEvent(new Event('bv:prep-changed')); };

const isDone = k => (S.done[k] || 0) > 0;
function setDone(k, on) {
  const now = Date.now();
  S.done[k] = on ? now : -now;
  save();
}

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
const daysLeft = () => Math.max(1, Math.ceil((readyMs() - dayStart(Date.now())) / DAY));
const daysToExam = () => Math.max(0, Math.ceil((firstExamMs() - dayStart(Date.now())) / DAY));

/* ------------------------------------------------------------------ work items
   Every unit of work, whether a step of a topic or a practice paper, is one item: an id, an
   estimate in minutes, which exam it belongs to and how to open it. */
function paperScore(id) {
  const h = (store.get('exam:history', {}) || {})[id] || [];
  if (!h.length) return null;
  let best = 0, max = 0;
  for (const r of h) { if (r.max && r.score / r.max >= best / (max || 1)) { best = r.score; max = r.max; } }
  return max ? { got: best, max, pct: Math.round(100 * best / max) } : null;
}
const PAPER_PASS = 80;            // a paper counts done at 80% or better
function paperDone(id) { const s = paperScore(id); return !!(s && s.pct >= PAPER_PASS); }

/* The estimates in prep.json are one person's guess at how long a step takes. Pace is how much
   faster he actually works, so 1.3 means a 30-minute step really takes him about 23. Scaling here,
   at the source, keeps the queue, the day's target and the minutes on every row in step. */
const pace = () => (typeof S.pace === 'number' && S.pace > 0 ? S.pace : 1);
const mins = m => Math.max(1, Math.round(m / pace()));

function items(ex) {
  const out = [];
  for (const t of ex.topics) {
    for (const st of t.steps) {
      const k = t.id + '.' + st.k;
      out.push({ k, kind: 'step', est: mins(st.est), done: isDone(k), topic: t, step: st, ex });
    }
  }
  for (const pid of ex.papers) {
    const p = P.papers[pid]; if (!p) continue;
    out.push({ k: 'paper.' + pid, kind: 'paper', est: mins(Math.max(20, Math.round((p.marks || 20) * 1.4))),
      done: paperDone(pid), paper: p, ex });
  }
  return out;
}
const allItems = () => P.exams.flatMap(items);

const sum = (a, f) => a.reduce((n, x) => n + f(x), 0);
const remainingMins = () => sum(allItems().filter(i => !i.done), i => i.est);

function minutesOn(dateStr) {
  const from = parseISO(dateStr), to = from + DAY;
  let n = 0;
  for (const i of allItems()) {
    if (i.kind !== 'step') continue;
    const ts = S.done[i.k] || 0;
    if (ts > 0 && ts >= from && ts < to) n += i.est;
  }
  return n;
}

/* ------------------------------------------------------------------ the plan */
function plan() {
  const left = remainingMins(), days = daysLeft(), cap = P.dailyCapMins;
  const need = Math.ceil(left / days);                 // minutes a day to be ready on time
  const target = Math.min(need, cap);
  const did = minutesOn(today());
  const togo = Math.max(0, target - did);
  // if nothing happens today, tomorrow's number
  const tomorrow = days > 1 ? Math.ceil((left - did) / (days - 1)) : left - did;
  // three honest ways out of being over the cap
  const fits = Math.max(0, cap * days - left);         // spare minutes at the cap
  const overBy = Math.max(0, left - cap * days);       // minutes that do not fit
  const bufferThatFits = Math.max(0, daysToExam() - Math.ceil(left / cap));
  // working the cap every day from today, the day the last item is done
  const atCapDays = Math.ceil(left / cap);
  const atCap = iso(dayStart(Date.now()) + atCapDays * DAY);
  const capClear = Math.round((firstExamMs() - dayStart(Date.now())) / DAY) - atCapDays;
  return { left, days, need, target, did, togo, cap, over: need > cap, tomorrow,
    fits, overBy, buffer: buffer(), bufferThatFits, toExam: daysToExam(),
    atCap, atCapDays, capClear, pace: pace() };
}

/* The running order of every item, done ones included.

   Each exam is a lane, and an item's key is its position in that lane divided by what that paper
   is worth, so a 50% paper comes round twice as often as a 25% one. The lanes are staggered by a
   fraction of a step so the same subject does not win every tie and lead the list forever.

   The key depends only on an item's own position in a fixed list, never on what has been ticked,
   so ticking something removes it and moves nothing else. The earlier version rebuilt the lanes
   from the unfinished items and took from the front of each on every redraw, so the moment a
   chemistry item was ticked the next chemistry item jumped to the top of the whole list. */
function order() {
  const lanes = P.exams.length;
  const out = [];
  P.exams.forEach((ex, lane) => {
    const w = Math.max(1, ex.weight / 25);
    // a topic with no notes can't be started from here, so it sinks to the end of its own lane
    const list = items(ex).sort((a, b) =>
      (a.topic && a.topic.gap ? 1 : 0) - (b.topic && b.topic.gap ? 1 : 0));
    list.forEach((it, n) => { it.key = (n + lane / lanes) / w; it.lane = lane; out.push(it); });
  });
  return out.sort((a, b) => a.key - b.key || a.lane - b.lane);
}

/* Today's list. Fixed for the day: it holds what was still outstanding when the day started, so
   working down it does not reshuffle it. Items ticked today stay on it, struck through. */
function queue(limit) {
  const startOfDay = parseISO(today());
  const live = order().filter(i => !i.done || (S.done[i.k] || 0) >= startOfDay);
  const out = []; let mins = 0;
  for (const it of live) {
    out.push(it); mins += it.est;
    if (limit && mins >= limit) break;
  }
  return out;
}

/* ------------------------------------------------------------------ drawing */
const pct = (a, b) => (b ? Math.round(100 * a / b) : 0);
function bar(a, b, cls) {
  return `<div class="prep-bar ${cls || ''}"><i style="width:${pct(a, b)}%"></i></div>`;
}
function ring(p) {
  const r = 26, c = 2 * Math.PI * r;
  return `<svg class="prep-ring" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="${r}"/>
    <circle cx="32" cy="32" r="${r}" class="prep-ring-v" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - p / 100)}"/>
    </svg><span class="prep-ring-n">${p}<em>%</em></span>`;
}
const noteLink = hub => hub ? B.hashFor(hub) : null;
const paperLink = id => B.hashFor('exam/' + id);
const studyLink = deck => B.hashFor('study/' + deck);

/* Where a step actually goes, and what to call that place. Anything with no real destination
   returns null, so it renders as plain text rather than a link that lands somewhere wrong. */
function target(i) {
  if (i.kind === 'paper') return { href: paperLink(i.paper.id), where: 'paper' };
  const t = i.topic;
  switch (i.step.k) {
    case 'read':
      return t.hub ? { href: noteLink(t.hub), where: 'notes' } : null;
    case 'recall':
      return t.deck && t.cards ? { href: studyLink(t.deck), where: `${t.cards} cards` } : null;
    case 'drill':
      if (t.papers.length) return { href: paperLink(t.papers[0]), where: 'paper' };
      if (t.questions) return { href: noteLink(t.questions), where: 'question set' };
      return t.hub ? { href: noteLink(t.hub), where: 'questions in the notes' } : null;
    case 'fix':
      if (t.papers.length) return { href: paperLink(t.papers[0]), where: 'paper review' };
      if (t.questions) return { href: noteLink(t.questions), where: 'question set' };
      return t.hub ? { href: noteLink(t.hub), where: 'notes' } : null;
    default:
      return null;
  }
}
const itemName = i => i.kind === 'paper'
  ? `${esc(i.paper.title)}`
  : `${esc(i.topic.title)} <em>· ${esc(i.step.label.toLowerCase())}</em>`;

function header() {
  const pl = plan();
  const all = allItems(), doneN = all.filter(i => i.done).length;
  const w = P.window;
  const dates = P.exams.every(dateOf);
  const when = dates
    ? P.exams.map(e => `${esc(e.short)} ${esc(dateOf(e))}`).join(' · ')
    : `Assessment window ${esc(w.from)} to ${esc(w.to)} · individual dates not published yet`;
  const ready = iso(readyMs());
  return `<div class="prep-top">
    <div class="prep-top-main">
      <h1>Jan exam progress tracker</h1>
      <p class="prep-when">${when} <button class="prep-mini" data-act="dates">Set exam dates</button></p>
    </div>
    <div class="prep-ringwrap">${ring(pct(doneN, all.length))}<span class="prep-ringlab">${doneN} of ${all.length} done</span></div>
  </div>
  <div class="prep-plan${pl.over ? ' is-over' : ''}">
    <p class="prep-aim">Everything done by <b>${esc(ready)}</b>, which is
      <button class="prep-mini" data-act="buffer">${pl.buffer} day${pl.buffer === 1 ? '' : 's'}</button>
      clear before the first paper. The last ${pl.buffer} day${pl.buffer === 1 ? '' : 's'} are for going back over what you scored worst on, not for first passes.
      Timings assume you work at <button class="prep-mini" data-act="pace">${pl.pace === 1 ? 'the listed pace' : pl.pace.toFixed(2) + '\u00d7 the listed pace'}</button>.</p>
    <div class="prep-plan-row">
      <div class="prep-stat"><dt>Today</dt><dd>${Math.round(pl.did / 60 * 10) / 10}<em>h done</em></dd></div>
      <div class="prep-stat"><dt>Left today</dt><dd>${Math.round(pl.togo / 60 * 10) / 10}<em>h</em></dd></div>
      <div class="prep-stat"><dt>Days to ready</dt><dd>${pl.days}</dd></div>
      <div class="prep-stat"><dt>Work left</dt><dd>${Math.round(pl.left / 60)}<em>h</em></dd></div>
    </div>
    ${bar(pl.did, Math.max(pl.target, pl.did) || 1, 'prep-bar-day')}
    <p class="prep-capline">Working your ${pl.cap / 60} h cap every day from today, the last item is done on
      <b>${esc(pl.atCap)}</b>${pl.capClear >= 0
        ? `, ${pl.capClear} day${pl.capClear === 1 ? '' : 's'} before the first paper.`
        : `, ${-pl.capClear} day${pl.capClear === -1 ? '' : 's'} <b>after</b> it.`}</p>
    <p class="prep-plan-note">${pl.over
      ? `Being done by ${esc(ready)} needs <b>${(pl.need / 60).toFixed(1)} h a day</b>, over your ${pl.cap / 60} h cap by ${((pl.need - pl.cap) / 60).toFixed(1)} h.
         At ${pl.cap / 60} h a day that is <b>${Math.round(pl.overBy / 60)} h</b> of work that will not fit.
         Three ways out, and you pick: raise the cap on some days; drop the buffer to
         <b>${pl.bufferThatFits} day${pl.bufferThatFits === 1 ? '' : 's'}</b>, which is the most that fits at ${pl.cap / 60} h a day;
         or cut ${Math.round(pl.overBy / 60)} h from the tail of the queue, which is ordered worst-value last for exactly this.`
      : `<b>${(pl.need / 60).toFixed(1)} h a day</b> gets you there, with <b>${Math.round(pl.fits / 60)} h</b> spare at your ${pl.cap / 60} h cap.
         Do nothing today and tomorrow becomes <b>${(pl.tomorrow / 60).toFixed(1)} h a day</b>.`}</p>
  </div>`;
}

function todayPanel() {
  const pl = plan();
  const q = queue(Math.max(pl.target, 30));
  if (!q.length) return `<section class="prep-today is-clear"><h2>Nothing left</h2><p>Every topic and every paper is done. Go back over the papers you scored worst on.</p></section>`;
  const rows = q.map(i => {
    const t = target(i);
    const name = t ? `<a href="${t.href}" class="prep-q-link">${itemName(i)}</a>`
                   : `<span class="prep-q-link is-dead">${itemName(i)}</span>`;
    const where = t ? `· opens the ${esc(t.where)}` : '· nothing to open yet, this one is a gap';
    return `<li class="${i.done ? 'is-ticked' : ''}">
      <label class="prep-q"><input type="checkbox" data-k="${esc(i.k)}"${i.done ? ' checked' : ''}><span>
        ${name}
        <em class="prep-q-meta">${esc(i.ex.short)} · ${i.est} min ${where}</em></span></label></li>`;
  }).join('');
  return `<section class="prep-today">
    <h2>Next up ${pl.togo ? `<span class="prep-chip">${Math.round(pl.togo / 60 * 10) / 10} h to hit today's number</span>` : '<span class="prep-chip is-good">today&rsquo;s number is hit</span>'}</h2>
    <p class="prep-today-sub">Not a timetable. Work down it in whatever order suits you, stop when you have had enough, and the rest rolls forward. The list is fixed for the day, so ticking something will not reshuffle the rest.</p>
    <ul class="prep-qlist">${rows}</ul>
  </section>`;
}

function topicRow(t, ex) {
  const steps = t.steps.map(st => {
    const k = t.id + '.' + st.k;
    const tg = target({ kind: 'step', topic: t, step: st });
    const go = tg ? `<a class="prep-step-go" href="${tg.href}" title="Open the ${esc(tg.where)}">${esc(tg.where)}</a>` : '<em class="prep-step-no">gap</em>';
    return `<div class="prep-step${isDone(k) ? ' is-done' : ''}">
      <label><input type="checkbox" data-k="${esc(k)}"${isDone(k) ? ' checked' : ''}><span>${esc(st.label)}</span></label>
      ${go}<em class="prep-step-min">${mins(st.est)}m</em></div>`;
  }).join('');
  const doneN = t.steps.filter(st => isDone(t.id + '.' + st.k)).length;
  const links = [];
  if (t.hub) links.push(`<a href="${noteLink(t.hub)}">Notes</a>`);
  if (t.deck && t.cards) links.push(`<a href="${studyLink(t.deck)}">${t.cards} cards</a>`);
  if (t.questions) links.push(`<a href="${noteLink(t.questions)}">Question set</a>`);
  for (const p of t.papers) if (P.papers[p]) links.push(`<a href="${paperLink(p)}">${esc(P.papers[p].title)}</a>`);
  return `<li class="prep-topic${doneN === t.steps.length ? ' is-complete' : ''}" data-topic="${esc(t.id)}">
    <div class="prep-topic-head">
      <div class="prep-topic-id"><b>${esc(t.title)}</b><em>${esc(t.lecture)}</em></div>
      <div class="prep-topic-prog">${doneN}/${t.steps.length}${bar(doneN, t.steps.length)}</div>
    </div>
    ${t.focus ? `<p class="prep-focus">${esc(t.focus)}</p>` : ''}
    ${t.gap ? `<p class="prep-gap"><b>Gap:</b> ${esc(t.gap)}</p>` : ''}
    <div class="prep-steps">${steps}</div>
    ${links.length ? `<p class="prep-links">${links.join('')}</p>` : ''}
  </li>`;
}

function paperRow(pid, ex) {
  const p = P.papers[pid]; if (!p) return '';
  const s = paperScore(pid), done = paperDone(pid);
  const state = s ? `<b class="${done ? 'is-good' : 'is-mid'}">${s.pct}%</b> <em>${s.got}/${s.max}</em>` : '<em>not attempted</em>';
  return `<li class="prep-paper${done ? ' is-complete' : ''}">
    <a href="${paperLink(pid)}">${esc(p.title)}</a>
    <span class="prep-paper-score">${state}</span></li>`;
}

function examPane(ex) {
  const its = items(ex), doneN = its.filter(i => i.done).length;
  const secs = ex.sections.map(s => `<div class="prep-sec"><b>${esc(s.name)}</b><span class="prep-sec-m">${s.marks} marks</span><p>${esc(s.what)}</p></div>`).join('');
  const papers = ex.papers.length
    ? `<h3>Exam practice <em>${ex.papers.filter(paperDone).length} of ${ex.papers.length} at ${PAPER_PASS}%+</em></h3>
       <ul class="prep-papers">${ex.papers.map(p => paperRow(p, ex)).join('')}</ul>`
    : `<h3>Exam practice</h3><p class="prep-gap"><b>Gap:</b> there are no practice papers for this exam in the app yet. Section B of this paper is the one you can least afford to meet cold.</p>`;
  const tr = ex.transfer ? `<p class="prep-transfer">${esc(ex.transfer.why)} ${ex.transfer.papers.map(p => P.papers[p] ? `<a href="${paperLink(p)}">${esc(P.papers[p].title)}</a>` : '').join(' ')}</p>` : '';
  return `<div class="prep-pane" data-pane="${esc(ex.id)}">
    <div class="prep-exam-head">
      <div><p class="prep-code">${esc(ex.code)}</p><h2>${esc(ex.title)}</h2>
        <p class="prep-mode">${esc(ex.mode)} · ${ex.minutes / 60} hours · ${ex.weight}% of the module</p></div>
      <div class="prep-exam-prog">${doneN}/${its.length}${bar(doneN, its.length)}</div>
    </div>
    <div class="prep-secs">${secs}</div>
    <p class="prep-provided">${esc(ex.provided)}</p>
    ${papers}${tr}
    <h3>Topics <em>${ex.topics.length}</em></h3>
    <ul class="prep-topics">${ex.topics.map(t => topicRow(t, ex)).join('')}</ul>
  </div>`;
}

let activeTab = store.get('prep:tab', null);
function render() {
  if (!root || !root.isConnected) return;
  if (!activeTab || !P.exams.some(e => e.id === activeTab)) activeTab = P.exams[0].id;
  const tabs = P.exams.map(e => {
    const its = items(e), d = its.filter(i => i.done).length;
    return `<button class="prep-tab${e.id === activeTab ? ' is-active' : ''}" data-tab="${esc(e.id)}">
      <b>${esc(e.short)}</b><em>${pct(d, its.length)}%</em></button>`;
  }).join('');
  root.innerHTML = `<div class="prep-wrap">
    ${header()}
    ${todayPanel()}
    <div class="prep-tabs" role="tablist">${tabs}</div>
    ${examPane(P.exams.find(e => e.id === activeTab))}
    <p class="prep-foot">Ticks save on this device and sync with your flashcard sign-in. Started ${esc(S.start || today())}.
      <button class="prep-mini" data-act="reset">Reset every tick</button></p>
  </div>`;
}

function onClick(e) {
  const tab = e.target.closest('[data-tab]');
  if (tab) { activeTab = tab.dataset.tab; store.set('prep:tab', activeTab); render(); return; }
  const act = e.target.closest('[data-act]');
  if (!act) return;
  if (act.dataset.act === 'reset') {
    if (act.dataset.sure !== '1') { act.dataset.sure = '1'; act.textContent = 'Tap again to wipe every tick'; return; }
    S = blank(); S.start = today(); save(); render(); B.toast('Tracker reset');
  }
  if (act.dataset.act === 'dates') datesDialog();
  if (act.dataset.act === 'buffer') bufferDialog();
  if (act.dataset.act === 'pace') paceDialog();
}
function onChange(e) {
  const box = e.target.closest('input[type=checkbox][data-k]');
  if (!box) return;
  const k = box.dataset.k;
  if (k.startsWith('paper.')) { box.checked = !box.checked; B.toast('A paper is ticked by sitting it, on the Exam practice page'); return; }
  setDone(k, box.checked);
  render();
}
function paceDialog() {
  const pl = plan(), raw = pl.left * pl.pace;   // back to the listed estimates
  const opts = [1, 1.2, 1.35, 1.5, 1.75, 2].map(f => {
    const perDay = raw / f / 60 / pl.days;
    return `<button class="prep-buf${Math.abs(f - pl.pace) < 0.01 ? ' is-on' : ''}" data-pace="${f}">
      <b>${f === 1 ? 'As listed' : f + '\u00d7 faster'}</b>
      <em>${perDay.toFixed(1)} h a day${perDay > pl.cap / 60 ? ' \u00b7 over cap' : ''}</em></button>`;
  }).join('');
  const box = document.createElement('div');
  box.className = 'prep-modal';
  box.innerHTML = `<div class="prep-modal-in"><h2>Your real pace</h2>
    <p>The minutes on each step are an estimate. If you reliably finish them faster, set it here and
    every number on the page follows. This only helps if it is true: setting it high makes the page
    say you are fine while the work is still there.</p>
    <div class="prep-bufs">${opts}</div>
    <div class="prep-modal-act"><button data-close>Done</button></div></div>`;
  document.body.appendChild(box);
  box.addEventListener('click', ev => {
    const b = ev.target.closest('[data-pace]');
    if (b) { S.pace = Number(b.dataset.pace); save(); box.remove(); render(); return; }
    if (ev.target.closest('[data-close]') || ev.target === box) { box.remove(); render(); }
  });
}
function bufferDialog() {
  const pl = plan();
  const opts = [0, 3, 5, 7, 10].map(n => {
    const d = Math.max(1, Math.ceil((firstExamMs() - n * DAY - dayStart(Date.now())) / DAY));
    const h = pl.left / 60 / d;
    return `<button class="prep-buf${n === pl.buffer ? ' is-on' : ''}" data-buf="${n}">
      <b>${n === 0 ? 'None' : n + ' days'}</b><em>${h.toFixed(1)} h a day${h > pl.cap / 60 ? ' · over cap' : ''}</em></button>`;
  }).join('');
  const box = document.createElement('div');
  box.className = 'prep-modal';
  box.innerHTML = `<div class="prep-modal-in"><h2>Finish this far ahead</h2>
    <p>How clear of the first paper you want every first pass finished. Those days are for re-doing what you got wrong, not for new material.</p>
    <div class="prep-bufs">${opts}</div>
    <div class="prep-modal-act"><button data-close>Done</button></div></div>`;
  document.body.appendChild(box);
  box.addEventListener('click', ev => {
    const b = ev.target.closest('[data-buf]');
    if (b) { S.buffer = Number(b.dataset.buf); save(); box.remove(); render(); return; }
    if (ev.target.closest('[data-close]') || ev.target === box) { box.remove(); render(); }
  });
}
function datesDialog() {
  const rows = P.exams.map(e => `<label class="prep-date"><span>${esc(e.title)}</span>
    <input type="date" data-ex="${esc(e.id)}" value="${esc(dateOf(e) || '')}" min="${esc(P.window.from)}" max="${esc(P.window.to)}"></label>`).join('');
  const box = document.createElement('div');
  box.className = 'prep-modal';
  box.innerHTML = `<div class="prep-modal-in"><h2>Exam dates</h2>
    <p>From your eVision timetable once it is published. Until then everything counts down to ${esc(P.window.from)}.</p>
    ${rows}<div class="prep-modal-act"><button data-close>Done</button></div></div>`;
  document.body.appendChild(box);
  box.addEventListener('change', ev => {
    const i = ev.target.closest('input[data-ex]'); if (!i) return;
    if (i.value) S.dates[i.dataset.ex] = i.value; else delete S.dates[i.dataset.ex];
    save();
  });
  box.addEventListener('click', ev => { if (ev.target.closest('[data-close]') || ev.target === box) { box.remove(); render(); } });
}

/* ------------------------------------------------------------------ sync
   flashcards.js carries this in the signed-in progress blob, the same way it carries exam practice.
   Each tick is a time, negative once cleared, so the newest change wins whichever device made it. */
function snapshot() { return { v: 2, start: S.start, done: S.done, dates: S.dates }; }
function merge(a, b) {
  a = a || {}; b = b || {};
  const out = { v: 2, start: a.start || b.start, done: {}, dates: Object.assign({}, b.dates, a.dates) };
  const da = a.done || {}, db = b.done || {};
  for (const k of new Set([...Object.keys(da), ...Object.keys(db)])) {
    out.done[k] = Math.abs(db[k] || 0) > Math.abs(da[k] || 0) ? db[k] : da[k];
  }
  return out;
}
function apply(m) {
  if (!m || m.v !== 2) return;
  const before = JSON.stringify(S);
  S = merge(m, S); store.set(KEY, S);
  if (JSON.stringify(S) !== before) render();
}
B.prepSync = { snapshot, merge, apply };

/* ------------------------------------------------------------------ view */
let loading = null;
function data() {
  if (loading) return loading;
  loading = fetch('data/prep.json').then(r => r.json()).then(j => {
    P = j;
    topicById = new Map(); examOf = new Map();
    for (const ex of P.exams) for (const t of ex.topics) { topicById.set(t.id, t); examOf.set(t.id, ex); }
    if (!S.start) { S.start = today(); save(); }
    return P;
  });
  return loading;
}

B.registerView('prep', {
  title: () => 'Jan exam progress tracker', icon: 'clipboard-list', cls: 'prep-host',
  show(view) {
    root = view;
    view.innerHTML = '<div class="fc-loading"><span class="books-spinner"></span> Loading the tracker…</div>';
    data().then(() => { render(); }).catch(() => { view.innerHTML = '<div class="pane-empty">Could not load the tracker.</div>'; });
    view.addEventListener('click', onClick);
    view.addEventListener('change', onChange);
    return () => { root = null; };
  },
});
document.addEventListener('bv:exam-changed', () => render());
document.dispatchEvent(new Event('bv:prep-ready'));
})();
