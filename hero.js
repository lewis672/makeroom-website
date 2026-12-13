// The hero panel opens out of the MakeRoom logo: brackets close around the purple
// square, then slide apart while the square unfolds into the enquiry panel.
(function () {
  var root = document.documentElement;
  if (!root.classList.contains("anim")) return;
  var room = document.querySelector(".room-hero");
  if (!room) return;
  room.classList.add("started");

  function finish() {
    room.classList.add("done", "opened");
  }

  try {
    var tl = room.querySelector(".tl"), br = room.querySelector(".br");
    var seed = room.querySelector(".seed"), demo = room.querySelector(".demo");
    var cs = getComputedStyle(room);
    var W = room.clientWidth, H = room.clientHeight;
    var pad = parseFloat(cs.paddingLeft);
    var b = parseFloat(getComputedStyle(tl).borderTopWidth);

    // Logo drawn in a 400-unit box: brackets 56 units thick, square 90 units.
    var L = Math.min(Math.min(W, H) * 0.46, 240);
    var k = L / 320, cx = W / 2, cy = Math.min(H / 2, 300);
    var px = function (u) { return cx + (u - 200) * k; };
    var py = function (u) { return cy + (u - 200) * k; };
    var bw = 205 * k, bh = 245 * k, stroke = 56 * k;

    var ease = "cubic-bezier(.65,0,.3,1)";
    var T = 1900;
    var hold = [0, 0.22, 0.42];

    var tlFrom = { left: px(40) + "px", top: py(40) + "px", width: bw + "px", height: bh + "px",
      borderTopWidth: stroke + "px", borderLeftWidth: stroke + "px", borderTopLeftRadius: 28 * k + "px" };
    var tlTo = { left: "0px", top: "0px", width: W * 0.42 + "px", height: H * 0.42 + "px",
      borderTopWidth: b + "px", borderLeftWidth: b + "px", borderTopLeftRadius: "12px" };

    var brFrom = { right: W - (px(155) + bw) + "px", bottom: H - (py(115) + bh) + "px", width: bw + "px", height: bh + "px",
      borderBottomWidth: stroke + "px", borderRightWidth: stroke + "px", borderBottomRightRadius: 28 * k + "px" };
    var brTo = { right: "0px", bottom: "0px", width: W * 0.42 + "px", height: H * 0.42 + "px",
      borderBottomWidth: b + "px", borderRightWidth: b + "px", borderBottomRightRadius: "12px" };

    var seedFrom = { left: px(155) + "px", top: py(155) + "px", width: 90 * k + "px", height: 90 * k + "px", borderRadius: 22 * k + "px" };
    // The square grows into the panel and fades into its lavender.
    var dW = demo.offsetWidth, dH = demo.offsetHeight;
    var seedTo = { left: pad + "px", top: pad + "px", width: dW + "px", height: dH + "px", borderRadius: "24px" };

    function frames(from, to) {
      var a = Object.assign({ opacity: 0, transform: "scale(.92)", offset: hold[0] }, from);
      var c = Object.assign({ opacity: 1, transform: "none", offset: hold[1] }, from);
      var d = Object.assign({ opacity: 1, transform: "none", offset: hold[2], easing: ease }, from);
      var e = Object.assign({ opacity: 1, transform: "none", offset: 1 }, to);
      return [a, c, d, e];
    }

    // Panel grows from the square's starting position.
    var dw = demo.offsetWidth, dh = demo.offsetHeight;
    var sx = px(155) - pad, sy = py(155) - pad, S = 90 * k;
    var clipFrom = "inset(" + sy + "px " + (dw - sx - S) + "px " + (dh - sy - S) + "px " + sx + "px round " + 22 * k + "px)";
    var clipTo = "inset(0px 0px 0px 0px round 24px)";

    var opts = { duration: T, fill: "forwards" };
    var anims = [
      tl.animate(frames(tlFrom, tlTo), opts),
      br.animate(frames(brFrom, brTo), opts),
      seed.animate([
        Object.assign({ opacity: 0, transform: "scale(.92)", offset: 0 }, seedFrom),
        Object.assign({ opacity: 1, transform: "none", offset: hold[1] }, seedFrom),
        Object.assign({ opacity: 1, transform: "none", offset: hold[2], easing: ease }, seedFrom),
        Object.assign({ opacity: 0.55, transform: "none", offset: 0.7, easing: ease }, {
          left: (px(155) + pad) / 2 + "px", top: (py(155) + pad) / 2 + "px",
          width: (90 * k + dW) / 2 + "px", height: (90 * k + dH) / 2 + "px", borderRadius: "20px" }),
        Object.assign({ opacity: 0, transform: "none", offset: 1 }, seedTo)
      ], opts),
      demo.animate([
        { clipPath: clipFrom, offset: 0 },
        { clipPath: clipFrom, offset: 0.5, easing: ease },
        { clipPath: clipTo, offset: 1 }
      ], opts)
    ];

    setTimeout(function () { room.classList.add("opened"); }, T * 0.82);
    anims[0].finished.then(function () {
      finish();
      anims.forEach(function (a) { a.cancel(); });
    });
  } catch (e) {
    finish();
  }
})();
