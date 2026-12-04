/* p* スライダー：三本の線（d・1+r−δ・u）でリスク中立確率を見る小さな計算機。
   <div class="pstar" data-delta="1"> のように置くと、待つコスト δ のつまみも表示する。 */
(function () {
  function fmt(x, k) { return (Math.round(x * Math.pow(10, k)) / Math.pow(10, k)).toFixed(k); }
  function build(box) {
    var withDelta = box.getAttribute('data-delta') === '1';
    var S = 120, K = 125;
    var ctl = [
      ['u', '上昇率 u（1年後の上振れ倍率）', 1.05, 2.5, 0.05, 1.5],
      ['d', '下落率 d（1年後の下振れ倍率）', 0, 1.0, 0.05, 0.5],
      ['r', '無リスク金利 r', 0, 0.3, 0.01, 0.05]
    ];
    if (withDelta) ctl.push(['delta', '待つコスト δ', 0, 0.6, 0.01, 0]);
    var html = '<div class="ps-ctl">';
    ctl.forEach(function (c) {
      html += '<label><span>' + c[1] + '</span><input type="range" min="' + c[2] + '" max="' + c[3] + '" step="' + c[4] + '" value="' + c[5] + '" data-k="' + c[0] + '"><output></output></label>';
    });
    html += '</div><svg viewBox="0 0 560 250" role="img" aria-label="三本の線で見るリスク中立確率"></svg><div class="ps-out" aria-live="polite"></div>';
    box.innerHTML = html;
    var svg = box.querySelector('svg'), out = box.querySelector('.ps-out');
    var inputs = box.querySelectorAll('input');
    function val(k) { var e = box.querySelector('input[data-k="' + k + '"]'); return e ? parseFloat(e.value) : 0; }
    function draw() {
      inputs.forEach(function (e) {
        var v = parseFloat(e.value);
        e.nextElementSibling.textContent = (e.getAttribute('data-k') === 'r' || e.getAttribute('data-k') === 'delta') ? fmt(v * 100, 0) + '%' : fmt(v, 2);
      });
      var u = val('u'), d = val('d'), r = val('r'), dl = val('delta');
      var base = 1 + r - dl;
      var lo = 0, hi = Math.max(1.8, u + 0.2);
      var y = function (v) { return 225 - (v - lo) / (hi - lo) * 205; };
      var x0 = 70, x1 = 400;
      var ok = d < base && base < u;
      var p = (base - d) / (u - d);
      var s = '';
      s += '<line x1="' + x0 + '" y1="20" x2="' + x0 + '" y2="230" class="nf-axis"/>';
      s += '<text x="' + x0 + '" y="246" text-anchor="middle" class="nf-sm">今</text><text x="' + x1 + '" y="246" text-anchor="middle" class="nf-sm">1年後</text>';
      s += '<circle cx="' + x0 + '" cy="' + y(1) + '" r="4" class="nf-pt"/><text x="' + (x0 - 8) + '" y="' + (y(1) + 4) + '" text-anchor="end" class="nf-lbl">1.0</text>';
      [[u, 'u', 'ps-u'], [d, 'd', 'ps-d'], [base, withDelta && dl > 0 ? '1+r−δ' : '1+r', 'ps-r']].forEach(function (L) {
        s += '<line x1="' + x0 + '" y1="' + y(1) + '" x2="' + x1 + '" y2="' + y(L[0]) + '" class="' + L[2] + '"/>';
        s += '<text x="' + (x1 + 8) + '" y="' + (y(L[0]) + 4) + '" class="nf-lbl">' + L[1] + ' = ' + fmt(L[0], 2) + '</text>';
      });
      if (ok) {
        var xb = x1 - 18;
        s += '<line x1="' + xb + '" y1="' + y(d) + '" x2="' + xb + '" y2="' + y(base) + '" class="ps-arrow"/>';
        s += '<line x1="' + (xb - 12) + '" y1="' + y(base) + '" x2="' + (xb - 12) + '" y2="' + y(u) + '" class="ps-arrow2"/>';
        s += '<text x="' + (xb - 4) + '" y="' + ((y(d) + y(base)) / 2 + 4) + '" text-anchor="end" class="nf-sm nf-acc">p* = ' + fmt(p, 3) + '</text>';
        s += '<text x="' + (xb - 16) + '" y="' + ((y(base) + y(u)) / 2 + 4) + '" text-anchor="end" class="nf-sm">1 − p* = ' + fmt(1 - p, 3) + '</text>';
      }
      svg.innerHTML = s;
      if (!ok) {
        out.innerHTML = '<p class="ps-warn">' + (withDelta && dl > 0 ? '1+r−δ' : '1+r') + ' = ' + fmt(base, 2) + ' が d と u の間にない。p* が 0〜1 に収まらず、元手なしで儲かる取引（裁定）が生まれる設定である。</p>';
        return;
      }
      var Su = S * u, Sd = S * d;
      var C = (p * Math.max(Su - K, 0) + (1 - p) * Math.max(Sd - K, 0)) / (1 + r);
      out.innerHTML = '<dl>' +
        '<div><dt>リスク中立確率 p*</dt><dd>' + fmt(p, 3) + '</dd></div>' +
        '<div><dt>1年後の事業価値（今 ' + S + '）</dt><dd>' + fmt(Su, 1) + ' ／ ' + fmt(Sd, 1) + '</dd></div>' +
        '<div><dt>待つ権利の価値（K = ' + K + '）</dt><dd>' + fmt(C, 1) + '</dd></div>' +
        '<div><dt>いま投資した場合の NPV</dt><dd>' + fmt(S - K, 1) + '</dd></div></dl>' +
        '<p class="ps-note">p* = (' + (withDelta ? '1 + r − δ' : '1 + r') + ' − d) ÷ (u − d) = (' + fmt(base, 2) + ' − ' + fmt(d, 2) + ') ÷ (' + fmt(u, 2) + ' − ' + fmt(d, 2) + ')。待つ権利の価値 = (p* × max(' + S + 'u − ' + K + ', 0) + (1 − p*) × max(' + S + 'd − ' + K + ', 0)) ÷ (1 + r)。</p>';
    }
    inputs.forEach(function (e) { e.addEventListener('input', draw); });
    draw();
  }
  document.querySelectorAll('.pstar').forEach(build);
})();
