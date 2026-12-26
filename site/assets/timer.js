/* Mock-exam timer: 3 hours, runs in your browser only. Nothing is stored or sent anywhere. */
(function () {
  var total = 3 * 60 * 60, left = total, id = null;
  var out = document.getElementById('timer-out'), st = document.getElementById('timer-status');
  if (!out) return;
  function fmt(s) { var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return [h, m, x].map(function (n) { return String(n).padStart(2, '0'); }).join(':'); }
  function draw() { out.textContent = fmt(left); }
  function tick() { left -= 1; draw(); if (left === 30 * 60 || left === 10 * 60) st.textContent = Math.round(left / 60) + ' minutes left'; if (left <= 0) { stop(); st.textContent = 'Time is up. Stop writing.'; } }
  function start() { if (id || left <= 0) return; id = setInterval(tick, 1000); st.textContent = 'Running'; }
  function stop() { clearInterval(id); id = null; }
  document.getElementById('t-start').addEventListener('click', start);
  document.getElementById('t-pause').addEventListener('click', function () { stop(); st.textContent = 'Paused (the real exam cannot be paused)'; });
  document.getElementById('t-reset').addEventListener('click', function () { stop(); left = total; draw(); st.textContent = 'Ready'; });
  draw();
})();
