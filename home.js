// home.js — builds accordion + footer year
(function () {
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

  cards.forEach(function (card) {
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
