/* Tiny enhancements. The site works without JavaScript; this only adds convenience. */
(function () {
  // mobile menu
  var btn = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', open);
  });

  // countdown to first GATE 2027 exam day (official IB: 6 Feb 2027, forenoon 9:30 IST)
  var cd = document.getElementById('countdown');
  if (cd) {
    var target = new Date('2027-02-06T09:30:00+05:30');
    var days = Math.ceil((target - new Date()) / 86400000);
    cd.textContent = days > 0 ? days + ' days until 6 Feb 2027 (first exam day; your own session is on your admit card)'
                              : 'The exam window has started. Check your admit card for your date.';
  }

  // checklists: any "- [ ] item" in markdown becomes a saved checkbox
  var key = 'gate27-progress:' + location.pathname;
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
  document.querySelectorAll('.prose li').forEach(function (li, i) {
    var m = li.firstChild && li.firstChild.nodeType === 3 && li.firstChild.textContent.match(/^\s*\[( |x)\]\s*/);
    if (!m) return;
    li.firstChild.textContent = li.firstChild.textContent.replace(/^\s*\[( |x)\]\s*/, '');
    var id = 't' + i, label = document.createElement('label'), cb = document.createElement('input'), span = document.createElement('span');
    cb.type = 'checkbox'; cb.checked = !!saved[id];
    while (li.firstChild) span.appendChild(li.firstChild);
    label.appendChild(cb); label.appendChild(span); li.appendChild(label); li.classList.add('task');
    cb.addEventListener('change', function () { saved[id] = cb.checked; localStorage.setItem(key, JSON.stringify(saved)); });
  });

  // bar charts: <div data-chart="/data/subjects.json"></div>
  document.querySelectorAll('[data-chart]').forEach(function (el) {
    fetch(el.getAttribute('data-chart')).then(function (r) { return r.json(); }).then(function (rows) {
      var max = Math.max.apply(null, rows.map(function (r) { return r.value; }));
      el.innerHTML = rows.map(function (r) {
        return '<div class="bar"><span>' + r.label + '</span><i style="width:' + (100 * r.value / max) + '%"></i><span>' + r.value + '</span></div>';
      }).join('');
    }).catch(function () { el.textContent = 'Chart data could not be loaded; see the table below.'; });
  });
})();
