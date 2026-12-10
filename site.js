// site.js — intro reveal, builds accordion, footer year
(function () {
  // Split the headline into masked words so each can rise on its own.
  document.querySelectorAll('[data-reveal]').forEach(function (el) {
    var i = 0;
    function split(node, dim) {
      var frag = document.createDocumentFragment();
      node.textContent.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\s+$/.test(part)) {
          frag.appendChild(document.createTextNode(' '));
          return;
        }
        var w = document.createElement('span');
        w.className = 'w';
        var wi = document.createElement('span');
        wi.className = 'wi';
        wi.style.setProperty('--i', i++);
        wi.textContent = part;
        w.appendChild(wi);
        frag.appendChild(w);
      });
      return frag;
    }
    Array.prototype.slice.call(el.childNodes).forEach(function (node) {
      if (node.nodeType === 3) {
        el.replaceChild(split(node), node);
      } else if (node.nodeType === 1) {
        var inner = split(node);
        node.textContent = '';
        node.appendChild(inner);
      }
    });
    el.classList.add('is-split');
  });

  var cards = Array.prototype.slice.call(document.querySelectorAll('[data-card]'));

  function activate(card) {
    cards.forEach(function (c) {
      var on = c === card;
      c.classList.toggle('is-active', on);
      c.querySelector('.card-toggle').setAttribute('aria-expanded', on ? 'true' : 'false');
      var cta = c.querySelector('.card-cta');
      if (cta) cta.tabIndex = on ? 0 : -1;
    });
  }

  cards.forEach(function (card, n) {
    card.style.setProperty('--i', n);
    var toggle = card.querySelector('.card-toggle');
    // Hover opens only under a mouse: on touch the enter event rides in with
    // the tap that is already selecting.
    card.addEventListener('pointerenter', function (e) {
      if (e.pointerType === 'mouse') activate(card);
    });
    toggle.addEventListener('click', function () {
      activate(card);
    });
    toggle.addEventListener('focus', function () {
      activate(card);
    });
  });

  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
