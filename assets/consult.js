/* Logan Marine: "Book a Waterfront Consultation" popup.
   Every link to the consultation calendar opens this instead of leaving the site.
   Step 1: three taps (project, pier length, timing). Step 2: property + contact -> lead saved to GHL.
   Step 3: David's live calendar (GHL widget) prefilled, inside the popup. */
(function () {
  'use strict';
  var CAL_ID = '7F3sbUv4JO7P6gSHOf8q';
  var WIDGET = 'https://api.leadconnectorhq.com/widget/booking/' + CAL_ID;
  var ENDPOINT = (typeof LEAD_ENDPOINT !== 'undefined' && LEAD_ENDPOINT) || 'https://logan-lead-relay.spencer-80c.workers.dev/lead';
  var PHONE = (typeof TRACKED_PHONE !== 'undefined' && /^\d{10}$/.test(TRACKED_PHONE)) ? TRACKED_PHONE.replace(/(\d{3})(\d{3})(\d{4})/, '$1-$2-$3') : '910-319-7690';
  var Q = [
    { k: 'project', q: 'What are you planning?', o: ['New dock & pier', 'Boat lift', 'Bulkhead or seawall', 'Repair or rebuild', 'Gazebo or add-on', 'Commercial or marina'] },
    { k: 'pier', q: 'About how long is your pier, or will it be?', s: 'From the high ground to the end of the dock. A guess is fine.', o: ['Under 75 ft', '75 to 150 ft', '150 to 300 ft', 'Over 300 ft', 'Not sure yet'] },
    { k: 'timing', q: 'When would you like it built?', o: ['In the next 3 months', '3 to 6 months', '6 to 12 months', 'Just planning'] }
  ];
  var A = {}, step = 0, sent = false, partialSent = false, box, root;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function utm() { try { return JSON.parse(sessionStorage.getItem('lm_utm') || '{}'); } catch (e) { return {}; } }

  function build() {
    root = document.createElement('div');
    root.className = 'cz'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', 'Book a Waterfront Consultation');
    root.innerHTML = '<div class="cz-card"><button class="cz-x" aria-label="Close">&times;</button>' +
      '<div class="cz-head"><div class="cz-eye">Waterfront Consultation</div><div class="cz-bar"><span></span></div></div><div class="cz-body"></div></div>';
    document.body.appendChild(root);
    box = root.querySelector('.cz-body');
    root.querySelector('.cz-x').onclick = close;
    root.addEventListener('click', function (e) { if (e.target === root) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root.classList.contains('open')) close(); });
  }
  function bar(n) { root.querySelector('.cz-bar span').style.width = Math.round(n * 100) + '%'; }

  function render() {
    if (step < Q.length) {
      var q = Q[step];
      bar((step + 1) / (Q.length + 2));
      box.innerHTML = (step === 0 ? '<h2 class="cz-h">Book your Waterfront Consultation</h2><p class="cz-sub">Meet David at our Wilmington office or on your property. Tour docks we\'ve built, see your lot on the big screen, and leave with a real number.</p>' : '') +
        '<div class="cz-q">' + esc(q.q) + '</div>' + (q.s ? '<div class="cz-s">' + esc(q.s) + '</div>' : '') +
        '<div class="cz-chips">' + q.o.map(function (o) { return '<button type="button" class="cz-chip' + (A[q.k] === o ? ' on' : '') + '">' + esc(o) + '</button>'; }).join('') + '</div>' +
        (step > 0 ? '<button type="button" class="cz-back">&larr; Back</button>' : '');
      box.querySelectorAll('.cz-chip').forEach(function (b) {
        b.onclick = function () { A[q.k] = b.textContent; b.classList.add('on'); setTimeout(function () { step++; render(); }, 160); };
      });
      var bk = box.querySelector('.cz-back'); if (bk) bk.onclick = function () { step--; render(); };
    } else if (step === Q.length) {
      bar((Q.length + 1) / (Q.length + 2));
      box.innerHTML = '<div class="cz-q">Where\'s the property, and how do we reach you?</div>' +
        '<form class="cz-form" novalidate>' +
        '<label>Property address<input name="address" autocomplete="street-address" placeholder="Street and town" value="' + esc(A.address || '') + '"></label>' +
        '<div class="cz-row"><label>First name<input name="first" autocomplete="given-name" value="' + esc(A.first || '') + '"></label>' +
        '<label>Last name<input name="last" autocomplete="family-name" value="' + esc(A.last || '') + '"></label></div>' +
        '<label>Mobile phone<input name="phone" type="tel" inputmode="tel" autocomplete="tel" value="' + esc(A.phone || '') + '"></label>' +
        '<label>Email<input name="email" type="email" autocomplete="email" value="' + esc(A.email || '') + '"></label>' +
        '<input name="company" tabindex="-1" autocomplete="off" class="cz-hp" aria-hidden="true">' +
        '<p class="cz-err" hidden></p>' +
        '<button type="submit" class="cz-go">See Open Times &rarr;</button>' +
        '<p class="cz-fine">By continuing you agree David and Mary can call, text or email you about your project. No spam, ever.</p>' +
        '<button type="button" class="cz-back">&larr; Back</button></form>';
      var f = box.querySelector('form');
      f.oninput = function () { ['address', 'first', 'last', 'phone', 'email'].forEach(function (k) { A[k] = f.elements[k].value.trim(); }); };
      box.querySelector('.cz-back').onclick = function () { step--; render(); };
      f.onsubmit = function (e) {
        e.preventDefault(); f.oninput();
        var err = f.querySelector('.cz-err');
        if (f.elements.company.value) return;
        var bad = !A.first ? 'Please add your first name.' : A.phone.replace(/\D/g, '').length < 10 ? 'Please add a 10-digit phone number.' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(A.email) ? 'Please check your email.' : '';
        if (bad) { err.textContent = bad; err.hidden = false; return; }
        post('Consultation Popup'); sent = true; step++; render();
      };
    } else {
      bar(1);
      var p = new URLSearchParams({ first_name: A.first, last_name: A.last || '', email: A.email, phone: A.phone.replace(/\D/g, '') });
      box.innerHTML = '<div class="cz-q">Pick a time that works, ' + esc(A.first) + '.</div><div class="cz-s">Most consultations are at our Wilmington office. Need us at your property instead? Just say so when we confirm.</div>' +
        '<iframe class="cz-cal" src="' + WIDGET + '?' + p.toString() + '" title="Pick a consultation time" loading="lazy"></iframe>' +
        '<p class="cz-fine">Rather talk first? Call or text <a href="tel:+1' + PHONE.replace(/\D/g, '') + '">' + PHONE + '</a>.</p>';
      if (window.fbq) { try { window.fbq('track', 'Lead', { content_name: 'Consultation Popup' }); } catch (e) {} }
      if (window.dataLayer) window.dataLayer.push({ event: 'lead_submit', form_name: 'Consultation Popup' });
    }
  }

  function post(form) {
    var u = utm();
    var msg = ['Planning: ' + (A.project || '-'), 'Pier length: ' + (A.pier || '-'), 'Timing: ' + (A.timing || '-')];
    if (form !== 'Consultation Popup') msg.push('Left the booking popup before picking a time.');
    var body = { first_name: A.first || '', last_name: A.last || '', phone: A.phone || '', email: A.email || '', address: A.address || '',
      message: msg.join(' | '), form_name: form, page_url: location.href,
      landing_url: sessionStorage.getItem('lm_landing') || '', referrer: sessionStorage.getItem('lm_referrer') || document.referrer || '' };
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'].forEach(function (k) { body[k] = u[k] || ''; });
    try {
      fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(body).toString() });
    } catch (e) {}
  }
  // Someone typed name + phone but closed before finishing: save them once so David can follow up.
  function partial() {
    if (sent || partialSent || !A.first || (A.phone || '').replace(/\D/g, '').length < 10) return;
    partialSent = true; post('Consultation Popup (partial)');
  }

  function open(e) {
    if (e) e.preventDefault();
    if (!root) build();
    step = sent ? Q.length + 1 : 0;
    render(); root.classList.add('open'); document.body.style.overflow = 'hidden';
  }
  function close() { partial(); root.classList.remove('open'); document.body.style.overflow = ''; }
  window.addEventListener('pagehide', partial);

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="consultation-b"], [data-consult]');
    if (a) open(e);
  });
  if (/[?&]book=1\b/.test(location.search)) open();
})();
