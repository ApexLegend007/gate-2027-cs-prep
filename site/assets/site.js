/* Small enhancements. The site is fully readable without JavaScript.
   Everything here runs in your browser; nothing is sent anywhere. */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;
  var base = doc.body.getAttribute('data-base') || '';

  /* ---------- mobile menu ---------- */
  var menuBtn = doc.querySelector('button.menu'), nav = doc.getElementById('nav');
  if (menuBtn && nav) menuBtn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    doc.querySelector('header.top').classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* ---------- theme ---------- */
  var themeBtn = doc.getElementById('theme');
  function currentTheme() {
    var t = root.getAttribute('data-theme');
    if (t) return t;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = currentTheme() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('gate27-theme', next); } catch (e) {}
  });

  /* ---------- countdown to 6 Feb 2027 09:30 IST (first exam slot in the official brochure) ---------- */
  var cdD = doc.getElementById('cd-d');
  if (cdD) {
    var target = new Date('2027-02-06T09:30:00+05:30').getTime();
    var cdH = doc.getElementById('cd-h'), cdM = doc.getElementById('cd-m'), note = doc.getElementById('cd-note');
    var tick = function () {
      var ms = target - Date.now();
      if (ms <= 0) {
        cdD.textContent = '0'; cdH.textContent = '00'; cdM.textContent = '00';
        if (note) note.textContent = 'The exam window has started. Check your admit card for your date and session.';
        return;
      }
      var d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4);
      cdD.textContent = d; cdH.textContent = String(h).padStart(2, '0'); cdM.textContent = String(m).padStart(2, '0');
    };
    tick(); setInterval(tick, 30000);
  }

  /* ---------- checklists: "- [ ] item" becomes a saved checkbox ---------- */
  var path = location.pathname, key = 'gate27-progress:' + path, saved = {};
  try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
  var boxes = [];
  doc.querySelectorAll('.prose li').forEach(function (li, i) {
    var first = li.firstChild;
    var m = first && first.nodeType === 3 && first.textContent.match(/^\s*\[( |x)\]\s*/);
    if (!m) return;
    first.textContent = first.textContent.replace(/^\s*\[( |x)\]\s*/, '');
    var id = 't' + i, label = doc.createElement('label'), cb = doc.createElement('input'), span = doc.createElement('span');
    cb.type = 'checkbox'; cb.checked = !!saved[id]; cb.setAttribute('data-id', id);
    while (li.firstChild) span.appendChild(li.firstChild);
    label.appendChild(cb); label.appendChild(span); li.appendChild(label); li.classList.add('task');
    boxes.push(cb);
    cb.addEventListener('change', function () { saved[id] = cb.checked; save(); });
  });
  function save() {
    try {
      localStorage.setItem(key, JSON.stringify(saved));
      if (/plan\/six-weeks\.html$/.test(path)) {
        localStorage.setItem('gate27-plan', JSON.stringify({ done: boxes.filter(function (b) { return b.checked; }).length, total: boxes.length }));
      }
    } catch (e) {}
  }
  if (boxes.length) save();

  /* ---------- home: plan progress ---------- */
  var card = doc.getElementById('progress-card');
  if (card) {
    try {
      var p = JSON.parse(localStorage.getItem('gate27-plan') || 'null');
      if (p && p.total) {
        var pct = Math.round(100 * p.done / p.total);
        card.hidden = false;
        doc.getElementById('progress-bar').style.width = pct + '%';
        card.querySelector('[role=progressbar]').setAttribute('aria-valuenow', String(pct));
        doc.getElementById('progress-text').textContent = p.done + ' of ' + p.total + ' plan items done (' + pct + '%).';
      }
    } catch (e) {}
  }

  /* ---------- bar charts: <div data-chart="data/subjects.json"> ---------- */
  doc.querySelectorAll('[data-chart]').forEach(function (el) {
    fetch(base + el.getAttribute('data-chart')).then(function (r) { return r.json(); }).then(function (rows) {
      var max = Math.max.apply(null, rows.map(function (r) { return r.value; }));
      el.innerHTML = rows.map(function (r) {
        return '<div class="bar"><span>' + r.label + '</span><i style="width:' + (100 * r.value / max) + '%"></i><span>' + r.value + '</span></div>';
      }).join('');
    }).catch(function () { el.textContent = 'Chart data could not be loaded.'; });
  });


  /* ---------- tables that scroll sideways must be reachable by keyboard ---------- */
  function markScrollable() {
    doc.querySelectorAll('.tablewrap').forEach(function (w) {
      var over = w.scrollWidth > w.clientWidth + 1;
      if (over) { w.setAttribute('tabindex', '0'); w.setAttribute('role', 'region'); w.setAttribute('aria-label', 'Table, scrolls sideways'); }
      else { w.removeAttribute('tabindex'); w.removeAttribute('role'); w.removeAttribute('aria-label'); }
    });
  }
  markScrollable(); window.addEventListener('resize', markScrollable);

  /* ---------- open a chapter when a link points at it (or inside it) ---------- */
  function openHash() {
    var id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
    var el = doc.getElementById(id); if (!el) return;
    for (var n = el; n && n !== doc.body; n = n.parentElement) { if (n.tagName === 'DETAILS' && !n.open) n.open = true; }
    if (el.tagName === 'DETAILS') setTimeout(function () { el.scrollIntoView({ block: 'start' }); }, 0);
  }
  openHash(); window.addEventListener('hashchange', openHash);

  /* ---------- printing: open every chapter so the printout has the full text ---------- */
  var wasClosed = [];
  window.addEventListener('beforeprint', function () { wasClosed = [].slice.call(doc.querySelectorAll('details:not([open])')); wasClosed.forEach(function (d) { d.open = true; }); });
  window.addEventListener('afterprint', function () { wasClosed.forEach(function (d) { d.open = false; }); wasClosed = []; });

  /* ---------- offline: a small service worker keeps visited pages and the question bank ---------- */
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')) {
    window.addEventListener('load', function () { navigator.serviceWorker.register(base + 'sw.js').catch(function () { }); });
  }

  /* ---------- search ---------- */
  var q = doc.getElementById('q'), box = doc.getElementById('results'), index = null, ready = null, sel = -1;
  function load() {
    if (!ready) {
      ready = fetch(base + 'data/search.json').then(function (r) { return r.json(); }).then(function (d) { index = d; })
        .catch(function () { ready = null; box.hidden = false; box.innerHTML = '<div class="empty">Search is not available right now.</div>'; throw new Error('search index'); });
    }
    return ready;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function run() {
    var terms = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    sel = -1;
    if (!terms.length) { box.hidden = true; q.setAttribute('aria-expanded', 'false'); return; }
    var hits = [];
    index.forEach(function (p) {
      var t = p.t.toLowerCase(), x = p.x.toLowerCase(), score = 0, ok = true;
      terms.forEach(function (w) {
        var inT = t.indexOf(w) >= 0, inX = x.indexOf(w) >= 0;
        if (!inT && !inX) ok = false; else score += (inT ? 10 : 0) + (inX ? 1 : 0);
      });
      if (ok) hits.push({ p: p, score: score });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    box.hidden = false; q.setAttribute('aria-expanded', 'true');
    if (!hits.length) { box.innerHTML = '<div class="empty">No pages match “' + esc(q.value) + '”.</div>'; return; }
    box.innerHTML = hits.slice(0, 8).map(function (h, i) {
      var x = h.p.x, at = x.toLowerCase().indexOf(terms[0]), snip = at >= 0 ? x.substr(Math.max(0, at - 50), 130) : x.substr(0, 130);
      return '<a role="option" href="' + base + h.p.u + '" data-i="' + i + '"><strong>' + esc(h.p.t) + '</strong><small>' + esc(h.p.s) + ' · …' + esc(snip) + '…</small></a>';
    }).join('');
  }
  if (q && box) {
    q.addEventListener('focus', function () { load().catch(function () {}); });
    q.addEventListener('input', function () { load().then(run).catch(function () {}); });
    q.addEventListener('keydown', function (e) {
      var items = box.querySelectorAll('a');
      if (e.key === 'ArrowDown' && items.length) { e.preventDefault(); sel = (sel + 1) % items.length; }
      else if (e.key === 'ArrowUp' && items.length) { e.preventDefault(); sel = (sel - 1 + items.length) % items.length; }
      else if (e.key === 'Enter') { var t = items[sel >= 0 ? sel : 0]; if (t) { e.preventDefault(); location.href = t.href; } return; }
      else if (e.key === 'Escape') { box.hidden = true; q.blur(); return; }
      else return;
      items.forEach(function (a, i) { a.setAttribute('aria-selected', i === sel ? 'true' : 'false'); });
    });
    doc.addEventListener('keydown', function (e) {
      var tag = (doc.activeElement && doc.activeElement.tagName) || '';
      if (e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(tag)) { e.preventDefault(); q.focus(); }
    });
    doc.addEventListener('click', function (e) { if (!box.contains(e.target) && e.target !== q) box.hidden = true; });
  }
})();

/* notes contents panel: closed by default on small screens, highlights the section being read */
(function(){var t=document.querySelector('details.toc');if(!t)return;
if(!window.matchMedia('(min-width:1200px)').matches)t.removeAttribute('open');
var links=[].slice.call(t.querySelectorAll('a')),hs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
function mark(){var cur=-1;hs.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<window.innerHeight*0.3)cur=i});
links.forEach(function(a,i){var on=i===cur;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
var tick=false;window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(function(){mark();tick=false})}},{passive:true});mark()})();

/* topics menu: three levels (subject > topic > sub-topic) loaded on first open; filter box; Escape / outside click close */
(function(){var m=document.querySelector('details.mega');if(!m)return;
var cols=m.querySelector('.mega-cols'),filt=m.querySelector('.mega-filter'),loaded=false,data=null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function render(q){q=(q||'').toLowerCase();var b=cols.getAttribute('data-base'),h='';
data.forEach(function(s){var tops='';
s.topics.forEach(function(t){var subs=t.subs.filter(function(x){return !q||x.t.toLowerCase().indexOf(q)>-1});
var hit=!q||t.t.toLowerCase().indexOf(q)>-1||s.label.toLowerCase().indexOf(q)>-1;if(!hit&&!subs.length)return;
var u=b+'notes/'+s.slug+'.html#';
var list=(hit&&q&&!subs.length?t.subs:subs).map(function(x){return '<li><a href="'+u+x.id+'">'+esc(x.t)+'</a></li>'}).join('');
tops+='<details class="mt"'+(q?' open':'')+'><summary>'+esc(t.t)+'</summary><div class="lvl"><a class="open" href="'+u+t.id+'">Open topic</a><a class="st" href="'+u+t.id+'-start">Start here</a><a href="'+u+t.id+'-foundation">Foundation</a><a href="'+u+t.id+'-advancing">Advancing</a></div><ul>'+list+'</ul></details>'});
if(tops)h+='<section><h3><a href="'+b+'notes/'+s.slug+'.html">'+esc(s.label)+'</a></h3>'+tops+'</section>'});
cols.innerHTML=h||'<p>No topic matches that filter.</p>'}
m.addEventListener('toggle',function(){if(!m.open||loaded)return;loaded=true;
fetch(cols.getAttribute('data-src')).then(function(r){return r.json()}).then(function(d){data=d;render('')}).catch(function(){cols.innerHTML='Could not load the topic list. <a href="'+cols.getAttribute('data-base')+'notes/index.html">Open the notes index</a>.'});
if(filt)filt.focus()});
if(filt)filt.addEventListener('input',function(){if(data)render(filt.value)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus()}});
document.addEventListener('click',function(e){if(m.open&&!m.contains(e.target))m.open=false;if(e.target.closest&&e.target.closest('.mega-cols a'))m.open=false})})();

/* load the question-bank script only on pages that need it */
(function(){if(!document.getElementById('qbank')&&!document.getElementById('mock')&&!document.getElementById('daily')&&!document.getElementById('review'))return;var b=document.body.getAttribute('data-base')||'',s=document.createElement('script');s.src=b+'assets/bank.js';document.body.appendChild(s)})();

/* continue where you left off: remember the last notes or lesson page */
(function(){try{var p=location.pathname,m=/\/(notes|learn)\/([^/]+)\.html$/.exec(p);if(m&&m[2]!=='index'){var t=(document.querySelector('h1')||{}).textContent||document.title;localStorage.setItem('gate27-last',JSON.stringify({u:p+location.hash,t:t.replace(/^Notes: /,''),k:m[1]}))}
var card=document.getElementById('continue-card');if(card){var l=JSON.parse(localStorage.getItem('gate27-last')||'null');if(l){card.hidden=false;var a=document.getElementById('continue-link');a.href=(document.body.getAttribute('data-base')||'')+l.u.replace(/^\//,'');a.textContent=l.t;document.getElementById('continue-note').textContent=l.k==='notes'?'Your last notes page':'Your last lesson'}}}catch(e){}})();

/* lesson menu: close on outside click or Escape */
(function(){var m=document.querySelector('details.lessonmenu');if(!m)return;document.addEventListener('click',function(e){if(m.open&&!m.contains(e.target))m.open=false});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus()}})})();

/* home: how many question types are due for review */
(function(){var c=document.getElementById('review-card');if(!c)return;try{var p=JSON.parse(localStorage.getItem('gate27-prog')||'null');if(!p)return;var n=0,now=Date.now(),a=0;Object.keys(p.t).forEach(function(k){a+=p.t[k].a;if(p.t[k].due<=now)n++});if(!a)return;c.hidden=false;document.getElementById('review-n').textContent=n===0?'Nothing is due today.':n+' question type'+(n===1?' is':'s are')+' due for review today.'}catch(e){}})();
