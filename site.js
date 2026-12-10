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
      c.querySelectorAll('.card-cta').forEach(function (link) {
        link.tabIndex = on ? 0 : -1;
      });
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

  // Interactive grid: the cell under the cursor lights lime and fades out,
  // leaving a short trail. Mouse only; draws only while something is fading.
  (function () {
    var canvas = document.querySelector('[data-grid]');
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!canvas || reduce) return;
    var ctx = canvas.getContext('2d');
    var CELL = 64;
    var FADE = 1100; // ms
    var cells = {}; // "col,row" -> time lit
    var running = false;
    var dpr = 1;
    var w = 0;
    var h = 0;

    function resize() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = canvas.clientWidth;
      h = canvas.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
    }

    // The CSS grid is centred, so a tile edge sits half a cell off centre.
    function originX() {
      var x = w / 2 - CELL / 2;
      return x - Math.ceil(x / CELL) * CELL;
    }

    function draw(now) {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      var ox = originX();
      var alive = false;
      for (var key in cells) {
        var t = (now - cells[key]) / FADE;
        if (t >= 1) {
          delete cells[key];
          continue;
        }
        alive = true;
        var parts = key.split(',');
        var ease = (1 - t) * (1 - t);
        ctx.fillStyle = 'rgba(206, 255, 0, ' + (0.7 * ease).toFixed(3) + ')';
        ctx.fillRect(ox + parts[0] * CELL + 1, parts[1] * CELL + 1, CELL - 1, CELL - 1);
      }
      if (alive) {
        requestAnimationFrame(draw);
      } else {
        running = false;
      }
    }

    window.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var rect = canvas.getBoundingClientRect();
      var x = e.clientX - rect.left;
      var y = e.clientY - rect.top;
      if (y < 0 || y > h) return;
      var col = Math.floor((x - originX()) / CELL);
      var row = Math.floor(y / CELL);
      cells[col + ',' + row] = performance.now();
      if (!running) {
        running = true;
        requestAnimationFrame(draw);
      }
    }, { passive: true });

    window.addEventListener('resize', resize);
    resize();
  })();

  // Wordmark loop: four frames, each naming which letters turn serif.
  (function () {
    var mark = document.querySelector('[data-wordmark]');
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!mark || reduce) return;
    var letters = mark.children; // C h r i s _ E d i n g t o n
    var FRAMES = ['00000000000000', '00100010001001', '11111011111111', '11110000111000'];
    var n = 0;
    setInterval(function () {
      n = (n + 1) % FRAMES.length;
      for (var i = 0; i < letters.length; i++) {
        letters[i].classList.toggle('s', FRAMES[n].charAt(i) === '1');
      }
    }, 310);
  })();

  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
