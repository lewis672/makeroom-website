// Scroll-linked "sorting" band: scattered admin squares tidy themselves into
// colour-coded rows (enquiries, quotes, invoices, follow-ups) as you scroll past.
(function () {
  var box = document.getElementById("sort");
  if (!box) return;
  var band = box.closest(".sort-band");
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cats = ["k1", "k2", "k3", "k4"];
  var items = [], cur = 0, target = 0, raf = 0, lastW = 0;

  function rng(seed) {
    return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  }
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }

  function build() {
    box.replaceChildren(); items = [];
    var W = box.clientWidth; lastW = W;
    var small = W < 640;
    var size = small ? 20 : 26, gap = small ? 8 : 12, step = size + gap;
    var cols = Math.min(Math.floor((W + gap) / step), small ? 14 : 28);
    var rows = cats.length;
    var H = small ? 210 : 230;
    box.style.setProperty("--h", H + "px");
    var gridH = rows * step - gap, y0 = Math.round((H - gridH) / 2);
    var r = rng(19);
    for (var row = 0; row < rows; row++) {
      for (var c = 0; c < cols; c++) {
        var el = document.createElement("i");
        el.className = cats[row];
        el.style.width = el.style.height = size + "px";
        box.appendChild(el);
        items.push({
          el: el,
          sx: r() * (W - size), sy: r() * (H - size), rot: (r() * 2 - 1) * 80,
          tx: c * step, ty: y0 + row * step,
          d: r() * 0.35
        });
      }
    }
    draw(reduce ? 1 : cur);
  }

  function draw(p) {
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      var e = ease(clamp((p - it.d) / 0.65));
      var x = it.sx + (it.tx - it.sx) * e, y = it.sy + (it.ty - it.sy) * e;
      it.el.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px) rotate(" + (it.rot * (1 - e)).toFixed(1) + "deg)";
    }
    band.classList.toggle("sorted", p > 0.97);
  }

  function measure() {
    var rect = band.getBoundingClientRect(), vh = innerHeight;
    target = clamp((vh * 0.9 - rect.top) / (vh * 0.42));
    if (!raf) raf = requestAnimationFrame(tick);
  }
  function tick() {
    raf = 0;
    cur += (target - cur) * 0.14;
    if (Math.abs(target - cur) < 0.001) cur = target;
    draw(cur);
    if (cur !== target) raf = requestAnimationFrame(tick);
  }

  build();
  if (reduce) return;
  measure();
  addEventListener("scroll", measure, { passive: true });
  addEventListener("resize", function () {
    if (Math.abs(box.clientWidth - lastW) > 30) build();
    measure();
  });
})();
