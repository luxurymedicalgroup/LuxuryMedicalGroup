/*
 * Luxury Medical Group: New Year's Special ($100 off your first month).
 *
 * 1. Sign-up pop-up, about 5 seconds after a page opens, once per visit. A visit ends after
 *    30 minutes without opening a page. People who signed up are not asked again.
 *    The offer is for memberships only, not a la carte (Chandler, 2026-12-25).
 * 2. The same offer line above the closing "Book a consultation" button of each page.
 *
 * Sign-ups go to the site's Formspree form, labelled "New Year's Special pop-up".
 * Nothing is sent outside luxurymedicalgroup.com (preview, local), and no page or health
 * details go with the sign-up. To end the promotion, set ACTIVE to false.
 */
(function () {
  var ACTIVE = true;
  var OFFER = "New Year's Special";
  var DEAL = '$100 off your first month';
  var DELAY = 5000, VISIT = 30 * 60 * 1000;
  var ENDPOINT = 'https://formspree.io/f/mzddpykw';
  if (!ACTIVE || window.__lmgNewYear) return;
  window.__lmgNewYear = true;

  var d = document;
  var LIVE = /(^|\.)luxurymedicalgroup\.com$/.test(location.hostname.toLowerCase());
  var root = new URL('../../', d.currentScript.src).href;
  var GOLD = 'linear-gradient(120deg,#8B6B2F,#C9A45C 38%,#F3DFA6 52%,#C9A45C 66%,#8B6B2F)';

  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  /* The page's own closing booking link, so partner and ad pages keep their tracking. */
  function closingLink() {
    var all = [].filter.call(d.querySelectorAll('a[href*="booking.html"]'), function (a) {
      return !a.closest('header,footer,nav,.mbar,.mbar4,[data-lmg-ny]');
    });
    return all[all.length - 1] || null;
  }

  function offerLine() {
    /* Pages with their own offer line (the /start/ ad pages) mark it data-lmg-ny-line: no second copy. */
    if (d.querySelector('[data-lmg-ny-line]')) return;
    var a = closingLink(); if (!a) return;
    var row = a.parentElement, line = d.createElement('p');
    var centered = getComputedStyle(row).justifyContent === 'center' || getComputedStyle(row).textAlign === 'center';
    line.setAttribute('data-lmg-ny', '');
    /* In a column (a price card) the basis is a height: 100% would push the button out of view. */
    var column = getComputedStyle(row).flexDirection.indexOf('column') === 0;
    line.style.cssText = 'margin:18px 0;max-width:none;width:100%;text-wrap:balance;flex:0 0 ' + (column ? 'auto' : '100%') + ';font-size:19px;line-height:1.4;font-weight:500;color:inherit;text-align:' + (centered ? 'center' : 'left');
    line.textContent = OFFER + ': ' + DEAL + '. Memberships only.';
    /* A row of buttons gets the line above it; a link sitting among text gets it just before. */
    var onlyLinks = [].every.call(row.children, function (c) { return /^(A|BUTTON)$/.test(c.tagName); });
    if (onlyLinks && row.children.length) row.parentElement.insertBefore(line, row);
    else row.insertBefore(line, a);
  }

  var CSS = ':host{all:initial}*{box-sizing:border-box}' +
    'dialog{width:min(440px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;margin:auto;padding:34px 32px 26px;border:1px solid rgba(201,164,92,.4);border-radius:26px;background:radial-gradient(ellipse 90% 45% at 50% 0,rgba(201,164,92,.2),transparent),#0B0B0C;color:#cfcac0;font:300 16px/1.5 Jost,system-ui,sans-serif;box-shadow:0 30px 90px rgba(0,0,0,.7)}' +
    'dialog::backdrop{background:rgba(5,5,6,.74)}' +
    'dialog[open]{animation:in .45s cubic-bezier(.2,.8,.2,1)}@keyframes in{from{opacity:0;transform:translateY(24px)}}' +
    '.x{position:absolute;top:12px;right:12px;width:44px;height:44px;border:0;border-radius:50%;background:none;color:#cfcac0;font:300 28px/1 Jost,system-ui,sans-serif;cursor:pointer}' +
    '.top{text-align:center}img{display:block;height:46px;margin:0 auto 12px}' +
    'h2{margin:0;outline:0;font:400 20px/1.3 Jost,system-ui,sans-serif;color:#F5F3EE}' +
    '.deal{display:block;margin-top:4px;font-size:clamp(34px,9.6vw,42px);line-height:1.08;text-wrap:balance;font-weight:300;letter-spacing:-.02em;background:' + GOLD + ';-webkit-background-clip:text;background-clip:text;color:transparent;padding-bottom:4px}' +
    '.sub{margin:10px 0 4px}.terms{margin:0 0 18px;font-size:14px;color:#A8A399}' +
    'form{display:grid;gap:13px}label{display:grid;gap:5px;font-size:14px;font-weight:400;color:#cfcac0}' +
    '.f{width:100%;padding:12px 14px;border:1px solid rgba(255,255,255,.2);border-radius:12px;background:#050506;color:#F5F3EE;font:400 16px/1.3 Jost,system-ui,sans-serif}' +
    '.ok{grid-template-columns:22px 1fr;gap:11px;align-items:start;font-size:13px;line-height:1.45;cursor:pointer}.ok input{width:20px;height:20px;margin:0;accent-color:#C9A45C}' +
    '.ok a{color:#F3DFA6}.go{display:block;width:100%;margin-top:3px;padding:16px;border:0;border-radius:999px;background:' + GOLD + ';color:#140F04;font:500 14px/1 Jost,system-ui,sans-serif;letter-spacing:.06em;text-align:center;text-transform:uppercase;text-decoration:none;cursor:pointer}' +
    '.no{justify-self:center;padding:10px;border:0;background:none;color:#9A968E;font:400 14px/1 Jost,system-ui,sans-serif;text-decoration:underline;cursor:pointer}' +
    '.hp{position:absolute;left:-9999px}.err{margin:0;color:#E8A0A0;font-size:14px}' +
    ':focus-visible{outline:2px solid #F3DFA6;outline-offset:2px}h2:focus-visible{outline:0}@media(max-width:480px){dialog{padding:26px 20px 16px}}' +
    '@media(prefers-reduced-motion:reduce){dialog[open]{animation:none}}';

  var CONSENT = 'I agree to receive marketing emails, calls and texts from Luxury Medical Group. Consent is not a condition of purchase. Message and data rates may apply. Reply STOP to opt out.';

  function show() {
    var host = d.createElement('div'); host.setAttribute('data-lmg-ny', '');
    var s = host.attachShadow({ mode: 'open' });
    s.innerHTML = '<style>' + CSS + '</style><dialog aria-labelledby="t"><button class="x" type="button" data-close aria-label="Close">&times;</button>' +
      '<div class="top"><img src="' + root + 'assets/lmg-mark.png" alt=""><h2 id="t" tabindex="-1" autofocus>' + OFFER + ' <span class="deal">' + DEAL + '</span></h2><p class="sub">Sign up and start 2027 with a care team behind you.</p><p class="terms">Memberships only. &Agrave; la carte options are not included.</p></div>' +
      '<form><input type="hidden" name="form" value="New Year\'s Special pop-up"><input type="hidden" name="_subject" value="New Year\'s Special sign-up">' +
      '<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<label>Name<input class="f" type="text" name="name" autocomplete="name" required></label>' +
      '<label>Email<input class="f" type="email" name="email" autocomplete="email" required></label>' +
      '<label>Phone (optional)<input class="f" type="tel" name="phone" autocomplete="tel"></label>' +
      '<label class="ok"><input type="checkbox" name="agreed"><span>' + CONSENT + ' <a href="' + root + 'privacy-policy/" target="_blank" rel="noopener">Privacy policy</a></span></label>' +
      '<button class="go" type="submit">Claim my $100 off</button><button class="no" type="button" data-close>No thanks</button></form></dialog>';
    d.body.appendChild(host);
    var dlg = s.querySelector('dialog'), form = s.querySelector('form'), go = s.querySelector('.go');
    var link = closingLink(), book = link ? link.href : root + 'booking.html';
    var onBooking = /\/(booking|Authentic)(\.html)?$/.test(location.pathname);

    [].forEach.call(s.querySelectorAll('[data-close]'), function (b) { b.addEventListener('click', function () { dlg.close(); }); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) { var r = dlg.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dlg.close(); } });
    dlg.addEventListener('close', function () { host.remove(); });

    form.addEventListener('submit', function (e) {
      e.preventDefault(); if (go.disabled) return;
      var old = s.querySelector('.err'); if (old) old.remove();
      var data = new FormData(form), agreed = data.has('agreed'); data.delete('agreed');
      data.append('marketing_consent', agreed ? 'YES: ' + CONSENT : 'NO');
      go.disabled = true; go.textContent = 'Sending...';
      (LIVE ? fetch(ENDPOINT, { method: 'POST', body: data, headers: { Accept: 'application/json' } }) : Promise.resolve({ ok: true })).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        set('lmg_ny_joined', '1');
        if (LIVE && window.gtag) window.gtag('event', 'new_year_signup');
        s.querySelector('.sub').textContent = 'Thank you, you are signed up. Mention the ' + OFFER + ' at your free consultation.';
        var next = d.createElement(onBooking ? 'button' : 'a'); next.className = 'go';
        next.textContent = onBooking ? 'Continue booking' : 'Book consult now';
        if (onBooking) next.addEventListener('click', function () { dlg.close(); }); else next.href = book;
        form.replaceWith(next); next.focus();
      }).catch(function () {
        go.disabled = false; go.textContent = 'Claim my $100 off';
        var m = d.createElement('p'); m.className = 'err'; m.setAttribute('role', 'alert');
        m.textContent = 'Something went wrong. Please call or text (720) 615-8162 and our team will help right away.';
        form.insertBefore(m, go);
      });
    });
    dlg.showModal();
  }

  function busy() { var a = d.activeElement; return d.hidden || d.fullscreenElement || (a && /^(INPUT|SELECT|TEXTAREA|IFRAME)$/.test(a.tagName)); }

  function start() {
    offerLine();
    var last = +get('lmg_ny_visit') || 0, sameVisit = Date.now() - last < VISIT, seen = sameVisit && get('lmg_ny_seen');
    if (!sameVisit) set('lmg_ny_seen', '');
    set('lmg_ny_visit', Date.now());
    if (seen || get('lmg_ny_joined')) return;
    /* Never interrupt someone who is typing in a form: wait until they are done. */
    setTimeout(function tryShow() {
      if (get('lmg_ny_seen')) return;
      if (busy()) { setTimeout(tryShow, 2000); return; }
      set('lmg_ny_seen', '1'); show();
    }, DELAY);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
