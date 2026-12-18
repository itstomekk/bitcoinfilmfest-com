/* Bitcoin FilmFest — BFF'27 Lightning checkout
   Buying happens on this page: the visitor gets a Lightning invoice QR, pays, and the
   ticket QR appears here. Orders and tickets live in the bff-tickets Worker
   (projects/websites/bff-tickets/worker). Inactive unless a [data-bff27-buy] button
   carries data-api (set by site.bff27_tickets_api in _config.yml).
   All text from the API is written with textContent, never innerHTML.
*/

(function () {
  var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-bff27-buy][data-api]'));
  if (!buttons.length) return;
  var api = buttons[0].getAttribute('data-api').replace(/\/$/, '');
  var type = null;
  // The API still returns the ticket type's stored name (D1 row 'early-bird':
  // "BFF'27 Early Bird pass"). The visible name is set here; the id is untouched
  // because orders, codes and the Worker all key on it.
  var DISPLAY_NAMES = { 'early-bird': 'Pre-Release Pass' };
  function typeName(t) { return DISPLAY_NAMES[t.id] || t.name; }
  var dialog = null;
  var pollTimer = null;
  // ?code=PLEBS21 in the page link pre-fills the discount code. The server sets every price.
  var urlCode = '';
  try { urlCode = (new URLSearchParams(location.search).get('code') || '').trim().toUpperCase().slice(0, 32); } catch (e) {}

  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (key) {
      if (key === 'text') node.textContent = attrs[key];
      else node.setAttribute(key, attrs[key]);
    });
    (children || []).forEach(function (child) { if (child) node.appendChild(child); });
    return node;
  }
  function sats(n) { return Number(n).toLocaleString('en-US') + ' sats'; }
  function safeTicketUrl(value) {
    try {
      var u = new URL(value), base = new URL(api);
      if (u.protocol !== 'https:' || u.origin !== base.origin || u.username || u.password || u.search || u.hash || !/^\/t\/[a-f0-9]{32}$/.test(u.pathname)) return null;
      return u.href;
    } catch (e) { return null; }
  }
  function safeQr(value, pattern) {
    try {
      var u = new URL(value), base = new URL(api);
      if (u.protocol !== 'https:' || u.origin !== base.origin || u.username || u.password || u.search || u.hash || !pattern.test(u.pathname)) return null;
      return u.href;
    } catch (e) { return null; }
  }
  function renderSaved() {
    var container = document.getElementById('bff27-saved-tickets');
    if (!container) return;
    container.textContent = '';
    try {
      var list = JSON.parse(localStorage.getItem('bff27-tickets') || '[]');
      if (!Array.isArray(list)) return;
      var urls = list.map(safeTicketUrl).filter(function (u, i, a) { return u && a.indexOf(u) === i; }).slice(-10);
      if (!urls.length) return;
      container.appendChild(el('h3', { text: 'Your saved ticket links' }));
      container.appendChild(el('p', { text: 'These links are saved in this browser only. Bookmark them and keep them private.' }));
      urls.forEach(function (url, i) {
        container.appendChild(el('p', {}, [el('a', { href: url, target: '_blank', rel: 'noopener noreferrer', text: 'Open ticket page ' + (i + 1) })]));
      });
    } catch (e) {}
  }
  function remember(url) {
    url = safeTicketUrl(url);
    if (!url) return;
    try {
      var list = JSON.parse(localStorage.getItem('bff27-tickets') || '[]');
      if (!Array.isArray(list)) list = [];
      if (list.indexOf(url) === -1) list.push(url);
      localStorage.setItem('bff27-tickets', JSON.stringify(list.slice(-10)));
      renderSaved();
    } catch (e) {}
  }

  // The "Pay by hand" box is collapsed by default; open it whenever checkout fails so the
  // Lightning and on-chain addresses are in front of the visitor without a click.
  function openManualPay() {
    var d = document.getElementById('bff27-manual-pay');
    if (d) d.open = true;
  }

  function setButtons(label, enabled, hint) {
    if (hint === RETRY_HINT) openManualPay();
    var saleStatus = document.getElementById('bff27-sale-status');
    if (saleStatus) saleStatus.textContent = enabled ? 'Tickets available · ' + sats(type.priceSats) : (hint || label + '. For help, write to hello@bitcoinfilmfest.com.');
    buttons.forEach(function (b) {
      // A button may keep its own label when selling (data-label), e.g. the stub,
      // which already shows the price above it.
      b.textContent = enabled && b.dataset.label ? b.dataset.label : label;
      b.disabled = !(enabled || hint === RETRY_HINT);
      b.classList.toggle('bff27-btn--soon', !enabled);
    });
  }

  // Anonymous outcome counters in GoatCounter (events, no personal data), so a visitor
  // who is stuck on "Checking checkout…" shows up as a number instead of staying invisible.
  function track(name) {
    var tries = 0;
    (function send() {
      try {
        if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'bff27-checkout/' + name, title: 'BFF27 checkout ' + name, event: true });
        else if (tries++ < 10) setTimeout(send, 500);
      } catch (e) {}
    })();
  }

  // fetch() with a hard time limit. A request that never answers (blocked or filtered
  // domain, bad connection) used to leave the page on "Checking checkout…" forever.
  function fetchJson(url, options, ms) {
    return new Promise(function (resolve, reject) {
      var done = false, ctrl = typeof AbortController === 'function' ? new AbortController() : null;
      var timer = setTimeout(function () {
        if (done) return;
        done = true;
        if (ctrl) ctrl.abort();
        reject(new Error('timeout'));
      }, ms);
      var opts = options ? Object.assign({}, options) : {};
      if (ctrl) opts.signal = ctrl.signal;
      fetch(url, opts).then(function (r) { return r.json().then(function (data) { return { status: r.status, ok: r.ok, data: data }; }); })
        .then(function (r) { if (done) return; done = true; clearTimeout(timer); resolve(r); },
        function (e) { if (done) return; done = true; clearTimeout(timer); reject(e); });
    });
  }

  var RETRY_HINT = 'Checkout did not load. Tap the button to try again, or reload the page. If it keeps failing, try another browser or network (a VPN, ad blocker or filtering DNS can block it). Or pay by hand: send the price to the Lightning address bitcoinfilmfest@getalby.com (the on-chain address is in the "Pay by hand" box below), then e-mail hello@bitcoinfilmfest.com with the time of payment and the address for your ticket.';
  var loading = false;
  function loadType(attempt) {
    if (loading) return;
    loading = true;
    fetchJson(api + '/api/types', null, 10000).then(function (r) { if (!r.ok) throw new Error('http'); return r.data; }).then(function (data) {
      loading = false;
      type = (data.types || []).find(function (t) { return t.id === 'early-bird'; }) || null;
      if (!type) { track('types-empty'); setButtons('Checkout unavailable', false); return; }
      if (!type.onSale) { setButtons(type.remaining === 0 ? 'Sold out' : 'Sales closed', false); return; }
      type.lightningAddress = data.lightningAddress;
      type.zaps = data.zaps;
      track('types-ok');
      setButtons('Buy · ' + sats(type.priceSats), true);
    }).catch(function (e) {
      loading = false;
      if (attempt < 2) { loadType(attempt + 1); return; }
      track('types-fail-' + (e && e.message === 'timeout' ? 'timeout' : e && e.message === 'http' ? 'http' : 'network'));
      setButtons('Checkout not loading · Retry', false, RETRY_HINT);
    });
  }
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      if (!type && !loading) { setButtons('Checking checkout…', false); loadType(1); }
    });
  });
  loadType(1);

  function body() { return dialog.querySelector('.bff27-checkout-body'); }
  function show(nodes) {
    var b = body();
    while (b.firstChild) b.removeChild(b.firstChild);
    nodes.forEach(function (n) { if (n) b.appendChild(n); });
  }
  function close() {
    clearTimeout(pollTimer);
    if (dialog.open) dialog.close();
  }

  function openDialog() {
    if (!type || !type.onSale || (dialog && dialog.open)) return;
    if (!dialog) {
      dialog = el('dialog', { 'class': 'bff27-checkout', 'aria-labelledby': 'bff27-checkout-title' }, [
        el('button', { type: 'button', 'class': 'bff27-checkout-close', 'aria-label': 'Close', text: '×' }),
        el('p', { 'class': 'bff27-section-label', text: 'BFF’27 · tickets' }),
        el('h2', { id: 'bff27-checkout-title', text: typeName(type) }),
        el('div', { 'class': 'bff27-checkout-body' })
      ]);
      dialog.querySelector('.bff27-checkout-close').addEventListener('click', close);
      dialog.addEventListener('cancel', function () { clearTimeout(pollTimer); });
      document.body.appendChild(dialog);
    }
    showEmail();
    dialog.showModal();
    dialog.querySelector('#bff27-contact').focus();
  }

  function newCheckoutId() {
    return Array.from(crypto.getRandomValues(new Uint8Array(16)), function (n) {
      return n.toString(16).padStart(2, '0');
    }).join('');
  }

  function showEmail() {
    var id = null, lastEmail = '';
    var contact = el('input', { name: 'email', id: 'bff27-contact', type: 'email', required: 'required', autocomplete: 'email',
      inputmode: 'email', placeholder: 'you@example.com', maxlength: '254' });
    var honey = el('input', { name: 'website', type: 'text', hidden: 'hidden', tabindex: '-1', autocomplete: 'off', 'aria-hidden': 'true' });
    var submit = el('button', { type: 'submit', 'class': 'bff27-btn', text: 'Continue to payment' });
    var error = el('p', { 'class': 'bff27-checkout-error', role: 'alert' });
    var form = el('form', { 'class': 'bff27-checkout-form' }, [
      el('p', { 'class': 'bff27-checkout-note', text: 'Step 1 of 2 · Your e-mail' }),
      el('label', { 'for': 'bff27-contact', text: 'E-mail' }), contact, honey,
      el('p', { 'class': 'bff27-checkout-note', text: 'We save your e-mail even if you don’t pay. This doesn’t reserve a pass or sign you up for the newsletter.' }),
      el('p', {}, [el('a', { href: 'ticket-terms/', text: 'Ticket terms, refunds and privacy' })]),
      error, submit
    ]);
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (submit.disabled) return;
      var email = contact.value.trim();
      if (!id || lastEmail !== email) { id = newCheckoutId(); lastEmail = email; }
      submit.disabled = true; contact.readOnly = true;
      error.textContent = '';
      submit.textContent = 'Saving e-mail…';
      fetchJson(api + '/api/leads', { method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ checkoutId: id, email: email, website: honey.value }) }, 10000)
        .then(function (r) {
          if (!dialog.open || !form.isConnected) return;
          if (r.status !== 201 || !r.data.ok) throw new Error(r.data.error || 'Could not save your e-mail. Try again.');
          showPayment(id);
        }).catch(function (e) {
          if (!dialog.open || !form.isConnected) return;
          error.textContent = e && e.message && !/timeout|JSON|network|fetch/i.test(e.message)
            ? e.message : 'Could not save your e-mail. Try again.';
          submit.disabled = false; contact.readOnly = false;
          submit.textContent = 'Continue to payment';
        });
    });
    show([form]);
  }

  function showPayment(checkoutId) {
    var unit = type.priceSats;
    var qty = el('select', { name: 'qty', id: 'bff27-qty' }, [1, 2, 3, 4].map(function (n) {
      return el('option', { value: String(n), text: n + (n === 1 ? ' ticket' : ' tickets') + ' · ' + sats(n * unit) });
    }));
    function relabel() {
      Array.prototype.forEach.call(qty.options, function (o) {
        var n = Number(o.value);
        o.textContent = n + (n === 1 ? ' ticket' : ' tickets') + ' · ' + sats(n * unit);
      });
    }
    var npub = el('input', { name: 'npub', id: 'bff27-npub', type: 'text', autocomplete: 'off', spellcheck: 'false',
      placeholder: 'npub1…', maxlength: '80' });
    var code = el('input', { name: 'code', id: 'bff27-code', type: 'text', autocomplete: 'off', spellcheck: 'false',
      autocapitalize: 'characters', placeholder: 'CODE', maxlength: '32' });
    var codeNote = el('p', { 'class': 'bff27-checkout-note', 'aria-live': 'polite' });
    var codeBox = el('details', { 'class': 'bff27-checkout-code' }, [
      el('summary', { text: 'Have a code?' }),
      el('label', { 'for': 'bff27-code', text: 'Discount code' }), code, codeNote
    ]);
    code.value = urlCode;
    if (code.value) codeBox.open = true;
    var checkTimer = null, checkSeq = 0, verifiedCode = '';
    function checkCode() {
      clearTimeout(checkTimer);
      verifiedCode = '';
      var value = code.value.trim();
      var seq = ++checkSeq;
      if (!value) { unit = type.priceSats; relabel(); codeNote.textContent = ''; return; }
      checkTimer = setTimeout(function () {
        codeNote.textContent = 'Checking code…';
        fetchJson(api + '/api/codes/check', { method: 'POST', headers: { 'content-type': 'application/json' },
          body: JSON.stringify({ type: type.id, qty: Number(qty.value), code: value }) }, 10000)
          .then(function (r) { return r.data; })
          .then(function (res) {
            if (seq !== checkSeq) return;
            unit = res.ok ? res.unitSats : type.priceSats;
            if (res.ok && Number.isFinite(Number(res.unitSats)) && Number(res.unitSats) > 0) verifiedCode = value;
            relabel();
            codeNote.textContent = res.ok
              ? 'Code ' + res.code + ': ' + sats(res.unitSats) + ' per ticket instead of ' + sats(res.listSats) + '.'
              : (res.error || 'That code does not work.');
          })
          .catch(function () { if (seq === checkSeq) codeNote.textContent = 'Could not check the code. It is checked again when you order.'; });
      }, 400);
    }
    code.addEventListener('input', checkCode);
    qty.addEventListener('change', function () { if (code.value.trim()) checkCode(); });
    if (code.value) checkCode();
    var submit = el('button', { type: 'submit', 'class': 'bff27-btn', text: 'Get Lightning invoice' });
    var formError = el('p', { 'class': 'bff27-checkout-error', role: 'alert' });
    var manual = el('button', { type: 'button', 'class': 'bff27-btn bff27-btn--ghost', text: 'See pay-by-hand options' });
    var manualRow = el('div', { hidden: 'hidden' }, [manual]);
    manual.addEventListener('click', function () {
      close();
      var details = document.getElementById('bff27-manual-pay');
      if (details) { details.open = true; details.querySelector('summary').focus(); details.scrollIntoView({ block: 'center' }); }
    });
    var form = el('form', { 'class': 'bff27-checkout-form' }, [
      el('p', { 'class': 'bff27-checkout-note', text: 'Step 2 of 2 · Pay with Lightning' }),
      el('p', { 'class': 'bff27-checkout-note', text: 'E-mail saved. We e-mail you the link to your ticket after payment.' }),
      el('label', { 'for': 'bff27-qty', text: 'How many' }), qty,
      el('label', { 'for': 'bff27-npub', text: 'npub (optional)' }), npub,
      codeBox, formError, manualRow, submit
    ]);
    function active() { return dialog.open && form.isConnected; }
    function busy(value) {
      submit.disabled = qty.disabled = value;
      code.readOnly = npub.readOnly = value;
      submit.textContent = value ? 'Creating invoice…' : 'Get Lightning invoice';
    }
    function invoiceFailed(message) {
      track('order-fail-error');
      openManualPay(); manualRow.hidden = false;
      formError.textContent = message + ' Your e-mail is saved. If you already paid, don’t pay again.';
      busy(false);
    }
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (submit.disabled) return;
      var npubValue = npub.value.trim(), codeValue = code.value.trim();
      if (codeValue && codeValue !== verifiedCode) { formError.textContent = 'Check the code before ordering, or remove it to continue without a code.'; return; }
      var payload = { type: type.id, qty: Number(qty.value), checkoutId: checkoutId };
      if (npubValue) payload.npub = npubValue;
      if (codeValue) payload.code = codeValue;
      var expectedAmount = Number(unit) * payload.qty;
      formError.textContent = '';
      manualRow.hidden = true;
      busy(true);
      fetchJson(api + '/api/orders', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(payload) }, 25000)
        .then(function (r) {
          if (!active()) return;
          var order = r.data;
          if (r.status >= 500) { invoiceFailed('Could not create a Lightning invoice. Try again shortly or pay by hand.'); return; }
          if (!order.ok) { track('order-rejected'); formError.textContent = order.error || 'Something went wrong. Try again.'; busy(false); return; }
          if (codeValue && Number(order.amountSats) !== expectedAmount) { formError.textContent = 'The code price could not be confirmed. Do not pay; contact hello@bitcoinfilmfest.com.'; busy(false); return; }
          if (!safeTicketUrl(order.ticketUrl)) { formError.textContent = 'Could not create a safe ticket link. Please write to hello@bitcoinfilmfest.com before paying.'; busy(false); return; }
          track('order-created');
          showInvoice(order);
        })
        .catch(function () {
          if (active()) invoiceFailed('Could not check whether the invoice was created. Try again without changing your order details, or pay by hand.');
        });
    });
    show([form]);
    qty.focus();
  }

  function showInvoice(order) {
    var ticketUrl = safeTicketUrl(order.ticketUrl);
    var copy = el('button', { type: 'button', 'class': 'bff27-btn bff27-btn--ghost', text: 'Copy invoice' });
    var invoice = el('input', { id: 'bff27-invoice', readonly: 'readonly', value: order.paymentRequest });
    copy.addEventListener('click', function () {
      if (!navigator.clipboard || !navigator.clipboard.writeText) { invoice.focus(); invoice.select(); copy.textContent = 'Select and copy invoice'; return; }
      navigator.clipboard.writeText(order.paymentRequest).then(function () { copy.textContent = 'Copied'; }).catch(function () { invoice.focus(); invoice.select(); copy.textContent = 'Select and copy invoice'; });
    });
    var status = el('p', { 'class': 'bff27-checkout-status', role: 'status', tabindex: '-1', text: 'Waiting for payment…' });
    var invoiceQr = safeQr(order.invoiceQr, /^\/api\/orders\/[a-f0-9]{32}\/invoice\.svg$/);
    show([
      el('p', { text: sats(order.amountSats) + ' · scan with any Lightning wallet.' }),
      invoiceQr ? el('img', { 'class': 'bff27-checkout-qr', src: invoiceQr, alt: 'Lightning invoice QR code', width: '260', height: '260', referrerpolicy: 'no-referrer' }) : el('p', { text: 'Invoice QR unavailable. Copy the invoice below instead.' }),
      el('label', { 'for': 'bff27-invoice', text: 'Lightning invoice (select to copy)' }), invoice,
      el('div', { 'class': 'bff27-checkout-actions' }, [
        el('a', { 'class': 'bff27-btn', href: 'lightning:' + order.paymentRequest, text: 'Open in wallet' }),
        copy
      ]),
      status,
      el('p', {}, [el('a', { href: ticketUrl, target: '_blank', rel: 'noopener noreferrer', text: 'Save your ticket page now' })]),
      el('p', { 'class': 'bff27-checkout-note', text: 'Bookmark this private link before paying. If you close this window, use it to check payment. We also e-mail your ticket once payment is confirmed.' })
    ]);
    status.focus();
    poll(order, status);
  }

  function poll(order, status) {
    clearTimeout(pollTimer);
    var deadline = Date.parse(order.expiresAt);
    if (Number.isFinite(deadline) && Date.now() >= deadline) {
      status.textContent = 'The reservation time has ended. Do not pay this invoice. If you paid, open your ticket page or contact hello@bitcoinfilmfest.com.';
      return;
    }
    pollTimer = setTimeout(function () {
      fetchJson(api + '/api/orders/' + order.orderId, null, 10000).then(function (r) { return r.data; }).then(function (o) {
        if (!dialog.open || !status.isConnected) return;
        if (o.status === 'paid') showTickets(o);
        else if (o.status === 'expired') status.textContent = 'The invoice has expired. Do not pay it. If you paid, open your ticket page or contact hello@bitcoinfilmfest.com.';
        else poll(order, status);
      }).catch(function () { if (dialog.open && status.isConnected) { status.textContent = 'Checking…'; poll(order, status); } });
    }, 2500);
  }

  function showTickets(order) {
    var ticketUrl = safeTicketUrl(order.ticketUrl);
    var paidStatus = el('p', { 'class': 'bff27-checkout-status', role: 'status', tabindex: '-1', text: 'Paid. See you in Warsaw.' });
    var nodes = [paidStatus];
    order.tickets.forEach(function (t, i) {
      var ticketQr = safeQr(t.qr, /^\/api\/tickets\/[a-f0-9]{32}\/qr\.svg$/);
      nodes.push(el('figure', { 'class': 'bff27-checkout-ticket' }, [
        ticketQr ? el('img', { 'class': 'bff27-checkout-qr', src: ticketQr, alt: 'Ticket QR code ' + (i + 1), width: '220', height: '220', referrerpolicy: 'no-referrer' }) : el('p', { text: 'Ticket QR unavailable here. Open your ticket page.' }),
        el('figcaption', { text: 'Admit one · ' + (i + 1) + ' of ' + order.tickets.length })
      ]));
    });
    if (ticketUrl) nodes.push(el('a', { 'class': 'bff27-btn', href: ticketUrl, target: '_blank', rel: 'noopener noreferrer', text: 'Save your ticket page' }));
    else nodes.push(el('p', { role: 'alert', text: 'Ticket link unavailable. Contact hello@bitcoinfilmfest.com for help.' }));
    nodes.push(el('p', { 'class': 'bff27-checkout-note', text: 'Bookmark that page and show the QR code at the door. Keep the link private.' }));
    show(nodes);
    remember(ticketUrl);
    paidStatus.focus();
  }

  renderSaved();
  buttons.forEach(function (b) { b.addEventListener('click', openDialog); });
})();