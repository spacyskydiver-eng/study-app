/* Step practice for the January exam tracker: #/drill/<card>/<step>.
   One step of a method at a time, with its own questions, each checked on the spot. Questions come
   from data/drills.json (tools/make_drills.py). A question answered right is a tick in the tracker's
   own state (prep.js), so it syncs the same way. */
(() => {
'use strict';
const B = window.BV, { esc } = B;
let D = null;
const load = () => D ? Promise.resolve(D) : fetch('data/drills.json?v=20261227g').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(j => (D = j));

const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
/* Reads 0.13, −7.97, 9/16, ¾, 5,120, 3.2e-8, 3.2 × 10^-8, 10⁻⁵ */
function num(s) {
  let t = String(s || '').trim().replace(/[−–]/g, '-').replace(/¾/g, '3/4').replace(/½/g, '1/2').replace(/¼/g, '1/4')
    .replace(/⁻?[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, m => '^' + [...m].map(c => SUP[c]).join('')).replace(/(\d),(?=\d{3}\b)/g, '$1');
  let m = t.match(/^([+-]?\d*\.?\d+)\s*(?:x|×|\*)\s*10\s*\^?\s*\(?\s*([+-]?\d+)/i);
  if (m) return parseFloat(m[1]) * Math.pow(10, +m[2]);
  m = t.match(/^10\s*\^\s*\(?\s*([+-]?\d+)/);
  if (m) return Math.pow(10, +m[1]);
  m = t.match(/^([+-]?\d*\.?\d+)\s*\/\s*(\d*\.?\d+)/);
  if (m) return m[1] / m[2];
  m = t.match(/^[+-]?\d*\.?\d+(?:e[+-]?\d+)?/i);
  if (!m) return NaN;
  const v = parseFloat(m[0]);
  return /^[^%]*%/.test(t) ? v / 100 : v;
}
const T = () => B.prepTicks;
const right = q => T().is('q.' + q.id);
const count = g => g.qs.filter(right).length;
const link = (card, key) => B.hashFor('drill/' + card + '/' + key);

/* opening a card with no step goes to the first one not finished */
function pickGroup(c, key) { return c.groups.find(g => g.key === key) || c.groups.find(g => count(g) < g.qs.length) || c.groups[0]; }

function question(q, n) {
  let body;
  if (q.t === 'mcq') body = `<div class="dr-opts">${q.options.map((o, i) => `<button class="dr-opt" data-dropt="${i}">${esc(o)}</button>`).join('')}</div>`;
  else if (q.t === 'num') body = `<div class="dr-num"><input type="text" autocomplete="off" aria-label="Answer to question ${n}"><span>${esc(q.unit || '')}</span><button class="dr-btn" data-drcheck>Check</button></div>`;
  else body = `<textarea rows="3" aria-label="Answer to question ${n}" placeholder="Write it here or on paper"></textarea><button class="dr-btn" data-drshow>Compare with the answer</button>`;
  return `<li class="dr-q${right(q) ? ' is-right' : ''}" data-q="${esc(q.id)}">
    <p class="dr-stem"><b>${n}</b><span>${esc(q.q)}</span><em class="dr-was">${right(q) ? 'got it before' : ''}</em></p>
    ${q.ctx ? `<div class="dr-ctx">${q.ctx}</div>` : ''}${body}<div class="dr-out" aria-live="polite"></div></li>`;
}

function draw(view, id, key) {
  const c = D[id];
  if (!c) { view.innerHTML = '<div class="pane-empty">No practice for that yet.</div>'; return; }
  const g = pickGroup(c, key), at = c.groups.indexOf(g), next = c.groups[at + 1];
  const chips = c.steps ? `<nav class="dr-steps">${c.groups.map(x => `<a href="${link(id, x.key)}" class="${x === g ? 'is-on' : ''}${count(x) === x.qs.length ? ' is-full' : ''}"${x === g ? ' aria-current="step"' : ''}>${x.key === 'full' ? 'Full question' : 'Step ' + x.key}</a>`).join('')}</nav>` : '';
  view.innerHTML = `<div class="prep-wrap dr-wrap">
    <p class="dr-back"><a href="${B.hashFor('prep')}" data-back="${esc(id)}">Back to the tracker</a></p>
    <h1>${esc(c.title)}</h1>${chips}
${B.prepWords(c.words)}
    ${g.step ? `<div class="dr-step"><b>${g.key === 'full' ? 'Full question' : 'Step ' + g.key}</b><h2>${esc(g.step.t)}</h2><p>${esc(g.step.how)}</p>
      ${g.step.eg ? `<div class="dr-eg dr-ctx"><b>Example</b>${g.step.eg}</div>` : ''}</div>` : ''}
    ${g.points ? `<div class="dr-step"><b>What to know</b><ul class="prep-points">${g.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul></div>` : ''}
    ${g.intro ? `<div class="dr-ctx dr-intro">${g.intro}</div>` : ''}
    <ol class="dr-list">${g.qs.map((q, i) => question(q, i + 1)).join('')}</ol>
    <p class="dr-next">${next ? `<a class="dr-btn" href="${link(id, next.key)}">${next.key === 'full' ? 'Full question' : 'Step ' + next.key}</a>`
      : `<a class="dr-btn" href="${B.hashFor('prep')}" data-back="${esc(id)}">Back to the tracker</a>`}
      ${!next && c.try ? `<a href="${esc(c.try.url)}" target="_blank" rel="noopener">Then the real one: ${esc(c.try.text)}</a>` : ''}</p>
    <p class="dr-note">Written for this site, not by UEA.</p></div>`;
  view.scrollTop = 0;
}

function done(li, q, ok, c, id) {
  li.classList.toggle('is-right', ok); li.classList.toggle('is-wrong', !ok);
  li.querySelector('.dr-was').textContent = '';
  if (!ok) return;
  T().set('q.' + q.id, true);
  // the tracker's own tick follows once the full question (or the whole topic) is right
  const last = c.groups[c.groups.length - 1], tick = id + (c.steps ? '.cold' : '.quiz');
  if (count(last) === last.qs.length && !T().is(tick)) { T().set(tick, true); B.toast('Ticked off on the tracker'); }
  const chip = li.closest('.dr-wrap').querySelector('.dr-steps .is-on'), g = c.groups.find(x => x.qs.includes(q));
  if (chip) chip.classList.toggle('is-full', count(g) === g.qs.length);
}
const why = q => q.why ? `<p class="dr-why">${q.why}</p>` : '';

B.registerView('drill', {
  prefix: 'drill/', icon: 'target', cls: 'prep-host',
  title: id => { const c = D && D[id.split('/')[1]]; return c ? 'Practise: ' + c.title : 'Practise'; },
  show(view, id) {
    const [, card, key] = id.split('/');
    let c = null;
    B.prepFresh();
    view.innerHTML = '<div class="fc-loading"><span class="books-spinner"></span> Loading questions…</div>';
    load().then(() => { c = D[card]; draw(view, card, key); B.refreshTabs(); }).catch(() => { view.innerHTML = '<div class="pane-empty">Could not load the questions.</div>'; });
    const click = e => {
      const back = e.target.closest('[data-back]');
      if (back) { B.prepTicks.open(back.dataset.back); return; }
      const li = e.target.closest('[data-q]'); if (!li || !c) return;
      const q = c.groups.flatMap(g => g.qs).find(x => x.id === li.dataset.q), out = li.querySelector('.dr-out');
      const opt = e.target.closest('[data-dropt]');
      if (opt) {
        const ok = +opt.dataset.dropt === q.answer;
        opt.classList.add(ok ? 'is-yes' : 'is-no');
        if (ok) li.querySelectorAll('.dr-opt').forEach(b => { b.disabled = true; }); else opt.disabled = true;
        out.innerHTML = ok ? '<b class="dr-yes">Right.</b>' + why(q) : '<b class="dr-no">No.</b> Try another.';
        done(li, q, ok, c, card);
      } else if (e.target.closest('[data-drcheck]')) {
        const raw = li.querySelector('input').value, v = num(raw);
        if (!raw.trim()) return;
        if (isNaN(v)) { out.innerHTML = 'Type a number, for example 4.76, 9/16 or 3.2e-8.'; return; }
        const ok = Math.abs(v - q.value) <= q.tol + 1e-12 * Math.abs(q.value);
        const sign = !ok && q.value && Math.abs(v + q.value) <= q.tol;
        out.innerHTML = ok ? '<b class="dr-yes">Right.</b>' + why(q)
          : `<b class="dr-no">No.</b> ${sign ? 'Right size, wrong sign.' : 'Have another go.'} <button class="dr-link" data-drwork>Show the working</button>`;
        done(li, q, ok, c, card);
      } else if (e.target.closest('[data-drwork]')) {
        out.innerHTML = (q.why ? `<p class="dr-why">${q.why}</p>` : `<p class="dr-why"><b>${q.value}</b></p>`);
      } else if (e.target.closest('[data-drshow]')) {
        out.innerHTML = `<p class="dr-why">${q.why}</p><p class="dr-self">Did yours say the same? <button class="dr-btn" data-drgot="1">Yes</button> <button class="dr-btn is-quiet" data-drgot="0">Not yet</button></p>`;
      } else if (e.target.closest('[data-drgot]')) {
        const ok = e.target.closest('[data-drgot]').dataset.drgot === '1';
        out.querySelector('.dr-self').innerHTML = ok ? '<b class="dr-yes">Got it.</b>' : '<b class="dr-no">Come back to this one.</b>';
        done(li, q, ok, c, card);
      }
    };
    const keydown = e => { if (e.key === 'Enter' && e.target.matches('.dr-num input')) { e.preventDefault(); e.target.closest('.dr-num').querySelector('[data-drcheck]').click(); } };
    view.addEventListener('click', click); view.addEventListener('keydown', keydown);
    return () => { view.removeEventListener('click', click); view.removeEventListener('keydown', keydown); };
  },
});
})();
