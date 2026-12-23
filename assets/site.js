/* Logan Marine — shared site script. No dependencies. */

// Where every form on the site posts. Another agent fills this with the Cloudflare Worker URL.
// Empty = nothing is sent; the payload is logged to the console and the thank-you state shows.
const LEAD_ENDPOINT = 'https://logan-lead-relay.spencer-80c.workers.dev/lead';

// Optional website-only tracked number. When set (digits only, e.g. '9105551234'), every
// visible phone link marked data-phone is swapped to it. The NAP in the page schema keeps
// the main office number on purpose (consistent NAP for Google).
const TRACKED_PHONE = '9109944702';

(function () {
  'use strict';

  /* ---------- UTM capture (kept for the session so forms on later pages still carry them) ---------- */
  var UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'];
  var params = new URLSearchParams(location.search);
  var utm = {};
  try { utm = JSON.parse(sessionStorage.getItem('lm_utm') || '{}'); } catch (e) { utm = {}; }
  var fresh = false;
  UTM_KEYS.forEach(function (k) { if (params.get(k)) { utm[k] = params.get(k); fresh = true; } });
  if (fresh) { try { sessionStorage.setItem('lm_utm', JSON.stringify(utm)); } catch (e) {} }
  if (!sessionStorage.getItem('lm_landing')) {
    try { sessionStorage.setItem('lm_landing', location.href); sessionStorage.setItem('lm_referrer', document.referrer || ''); } catch (e) {}
  }

  /* ---------- tracked phone swap ---------- */
  if (TRACKED_PHONE && /^\d{10}$/.test(TRACKED_PHONE)) {
    var pretty = TRACKED_PHONE.replace(/(\d{3})(\d{3})(\d{4})/, '$1-$2-$3');
    document.querySelectorAll('[data-phone]').forEach(function (a) {
      var kind = a.getAttribute('data-phone');
      if (a.href) a.href = (kind === 'sms' ? 'sms:+1' : 'tel:+1') + TRACKED_PHONE;
      a.querySelectorAll('[data-phone-text]').forEach(function (s) { s.textContent = pretty; });
      if (a.hasAttribute('data-phone-text')) a.textContent = pretty;
    });
    document.querySelectorAll('span[data-phone-text]').forEach(function (s) { s.textContent = pretty; });
  }

  /* ---------- mobile menu ---------- */
  var mnav = document.getElementById('mnav');
  document.querySelectorAll('[data-menu-open]').forEach(function (b) {
    b.addEventListener('click', function () { mnav.classList.add('open'); document.body.style.overflow = 'hidden'; });
  });
  document.querySelectorAll('[data-menu-close]').forEach(function (b) {
    b.addEventListener('click', function () { mnav.classList.remove('open'); document.body.style.overflow = ''; });
  });

  /* ---------- forms ---------- */
  function val(form, name) { var el = form.elements[name]; return el ? String(el.value || '').trim() : ''; }
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var err = form.querySelector('.err');
      if (val(form, 'company')) return; // honeypot
      var name = val(form, 'name'), phone = val(form, 'phone'), email = val(form, 'email');
      var digits = phone.replace(/\D/g, '');
      if (!name || digits.length < 10 || (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))) {
        if (err) { err.textContent = 'Please add your name and a 10-digit phone number' + (email ? ' and check your email' : '') + '.'; err.style.display = 'block'; }
        return;
      }
      if (err) err.style.display = 'none';
      var payload = {
        name: name,
        phone: phone,
        email: email,
        address: val(form, 'address'),
        message: val(form, 'message'),
        page_url: location.href,
        form_name: form.getAttribute('data-form-name') || 'Website Form',
        landing_url: sessionStorage.getItem('lm_landing') || '',
        referrer: sessionStorage.getItem('lm_referrer') || document.referrer || ''
      };
      UTM_KEYS.forEach(function (k) { payload[k] = utm[k] || ''; });
      var btn = form.querySelector('button[type=submit]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending...'; }
      var done = function () {
        var box = form.closest('.form-box') || form.parentNode;
        box.classList.add('sent');
        if (window.fbq) { try { window.fbq('track', 'Lead', { content_name: payload.form_name }); } catch (e) {} }
        if (window.dataLayer) { window.dataLayer.push({ event: 'lead_submit', form_name: payload.form_name }); }
      };
      if (!LEAD_ENDPOINT) { console.log('[Logan Marine] LEAD_ENDPOINT is empty. Form payload:', payload); done(); return; }
      fetch(LEAD_ENDPOINT, {
        method: 'POST',
        mode: 'no-cors',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(payload).toString(),
        keepalive: true
      }).then(done).catch(function (e) { console.warn('[Logan Marine] form post failed', e); done(); });
    });
  });

  /* ---------- gallery: show more + lightbox ---------- */
  document.querySelectorAll('[data-more]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var g = document.getElementById(btn.getAttribute('data-more'));
      g.querySelectorAll('[hidden]').forEach(function (el) { el.hidden = false; });
      btn.parentNode.remove();
    });
  });
  var links = [], idx = 0, lb = null;
  function openLb(list, i) {
    links = list; idx = i;
    if (!lb) {
      lb = document.createElement('div');
      lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photo viewer');
      lb.innerHTML = '<img alt=""><button class="lb-x" aria-label="Close">&times;</button><button class="lb-p" aria-label="Previous">&#8249;</button><button class="lb-n" aria-label="Next">&#8250;</button><div class="lb-c"></div>';
      document.body.appendChild(lb);
      lb.querySelector('.lb-x').onclick = closeLb;
      lb.querySelector('.lb-p').onclick = function () { show(idx - 1); };
      lb.querySelector('.lb-n').onclick = function () { show(idx + 1); };
      lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
      document.addEventListener('keydown', function (e) {
        if (!lb.classList.contains('open')) return;
        if (e.key === 'Escape') closeLb(); if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1);
      });
      var x0 = null;
      lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
      lb.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(idx + (dx < 0 ? 1 : -1)); x0 = null; });
    }
    lb.classList.add('open'); document.body.style.overflow = 'hidden'; show(i);
  }
  function show(i) {
    idx = (i + links.length) % links.length;
    var a = links[idx], im = lb.querySelector('img');
    im.src = a.getAttribute('href'); im.alt = (a.querySelector('img') || {}).alt || '';
    lb.querySelector('.lb-c').textContent = (idx + 1) + ' / ' + links.length;
  }
  function closeLb() { lb.classList.remove('open'); document.body.style.overflow = ''; }
  document.querySelectorAll('.gallery').forEach(function (g) {
    var list = Array.prototype.slice.call(g.querySelectorAll('a'));
    list.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); openLb(list.filter(function (x) { return !x.hidden; }), list.filter(function (x) { return !x.hidden; }).indexOf(a)); }); });
  });

  /* ---------- footer year ---------- */
  var y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
})();
