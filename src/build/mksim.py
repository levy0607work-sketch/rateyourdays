# make the "giả lập" (simulator) build: fake clock + floating panel. usage: mksim.py in.html out.html
import sys
s = open(sys.argv[1]).read()
PATCH = r'''<script>
/* simulator: shift the whole clock to the chosen GMT+7 date & time */
(function () {
  var k = localStorage.getItem('ryd-sim') || '2027-02-06T10:00';
  var p = k.split(/[-T:]/).map(Number);
  var tgt = Date.UTC(p[0], p[1] - 1, p[2], p[3], p[4]) - 7 * 3600e3;
  var R = Date, off = tgt - R.now();
  function D() { if (!new.target) return new D().toString(); return arguments.length ? new (Function.prototype.bind.apply(R, [null].concat([].slice.call(arguments))))() : new R(R.now() + off); }
  D.prototype = R.prototype; D.now = function () { return R.now() + off; }; D.UTC = R.UTC; D.parse = R.parse;
  window.Date = D; window.__rydSim = k;
})();
</script>
'''
PANEL = r'''<div id="sim">
  <b>giả lập ngày</b>
  <select id="simPick"></select>
  <input id="simDT" type="datetime-local">
  <div class="sr"><button id="simGo" type="button">xem ngày này</button><button id="simPrev" type="button">◀ hôm trước</button><button id="simNext" type="button">hôm sau ▶</button></div>
  <small>giờ GMT+7 · mỗi lần tải lại có 2 lượt vote mới</small>
  <div class="sr"><button id="simHist" type="button">nạp lịch sử mẫu (3 tháng)</button><button id="simHistX" type="button">xoá lịch sử</button></div>
  <div class="sr"><button class="simSt" data-n="7" type="button">thử pop-up 7 ngày</button><button class="simSt" data-n="14" type="button">14 ngày</button><button class="simSt" data-n="30" type="button">30 ngày</button></div>
  <button id="simHide" type="button" aria-label="thu gọn">–</button>
</div>
<style>
#sim{position:fixed;left:10px;bottom:10px;z-index:9999;background:#fff;border:3px solid #020B1A;box-shadow:4px 4px 0 #020B1A;padding:10px 12px;font:600 13px/1.3 Nunito,system-ui,sans-serif;color:#020B1A;display:flex;flex-direction:column;gap:6px;width:250px}
#sim b{font-size:12px;letter-spacing:.04em;color:#E8363F}
#sim select,#sim input{font:inherit;border:2px solid #020B1A;padding:4px 6px;background:#fff;width:100%;box-sizing:border-box}
#sim .sr{display:flex;gap:4px;flex-wrap:wrap}
#sim .sr button{font:inherit;font-size:12px;border:2px solid #020B1A;background:#FFD23F;padding:4px 6px;cursor:pointer}
#sim .sr button+button{background:#fff}
#sim small{opacity:.65;font-size:11px}
#simHide{position:absolute;top:4px;right:6px;border:0;background:none;font:700 16px/1 Nunito,sans-serif;cursor:pointer}
#sim.min{width:auto}#sim.min>*:not(b):not(#simHide){display:none}#sim.min b{padding-right:18px}
</style>
<script>
(function () {
  var P = [
    ['', '— chọn nhanh ngày đặc biệt —'],
    ['2027-02-03T10:00', 'tết: 27 tết (bắt đầu "happy tet holiday")'],
    ['2027-02-05T10:00', 'tết: 30 tết (giao thừa)'],
    ['2027-02-06T10:00', 'tết: mùng 1 tết 2027'],
    ['2027-02-10T10:00', 'tết: mùng 5 (ngày cuối)'],
    ['2027-02-11T10:00', 'tết: mùng 6 (hết tết)'],
    ['2027-09-13T20:00', 'trung thu: 2 ngày trước rằm'],
    ['2027-09-15T20:00', 'trung thu 2027 (rằm tháng 8)'],
    ['2027-04-30T10:00', '30/4 thống nhất'],
    ['2027-05-01T10:00', '1/5 quốc tế lao động'],
    ['2027-05-07T10:00', '7/5 điện biên phủ'],
    ['2027-07-27T10:00', '27/7 thương binh liệt sĩ'],
    ['2027-08-19T10:00', '19/8 cách mạng tháng tám'],
    ['2027-09-02T10:00', '2/9 quốc khánh'],
    ['2027-01-01T10:00', '1/1 năm mới (pháo hoa)'],
    ['2027-02-14T10:00', 'eng: valentine 14/2'],
    ['2027-03-28T10:00', 'eng: easter 2027'],
    ['2026-10-31T20:00', 'eng: halloween 31/10'],
    ['2026-11-26T10:00', 'eng: thanksgiving 2026'],
    ['2026-12-24T20:00', 'eng: christmas eve'],
    ['2026-12-25T10:00', 'eng: christmas'],
    ['2026-12-31T21:00', '31/12 giao thừa dương lịch (pháo hoa)'],
    ['2027-07-06T10:00', 'sinh nhật chủ web 6/7'],
    ['2027-01-25T10:00', 'atvncg: 25/1 công bố chương trình'],
    ['2027-03-22T10:00', 'atvncg: 22/3 concert day 3'],
    ['2027-04-26T10:00', 'atvncg: 26/4 gai home'],
    ['2027-06-28T10:00', 'atvncg: 28/6 hỏa ca'],
    ['2027-03-15T10:00', 'fact năm trước công nguyên (15/3)'],
    ['2027-03-10T02:30', 'giờ chưa mở vote (02:30)'],
    ['2027-03-10T23:50', 'giờ đang chốt điểm (23:50)']
  ];
  var sel = document.getElementById('simPick'), dt = document.getElementById('simDT'), box = document.getElementById('sim');
  P.forEach(function (x) { var o = document.createElement('option'); o.value = x[0]; o.textContent = x[1]; sel.appendChild(o); });
  dt.value = window.__rydSim; sel.value = window.__rydSim;
  if (innerWidth < 600) box.classList.add('min');
  var go = function (v) { if (!v) return; localStorage.setItem('ryd-sim', v.slice(0, 16)); location.reload(); };
  var shift = function (n) { var p = dt.value.split(/[-T:]/).map(Number), d = new Date(Date.UTC(p[0], p[1] - 1, p[2] + n, p[3], p[4])); go(d.toISOString().slice(0, 16)); };
  sel.addEventListener('change', function () { go(sel.value); });
  document.getElementById('simGo').addEventListener('click', function () { go(dt.value); });
  document.getElementById('simPrev').addEventListener('click', function () { shift(-1); });
  document.getElementById('simNext').addEventListener('click', function () { shift(1); });
  document.getElementById('simHide').addEventListener('click', function () { box.classList.toggle('min'); });
  // sample history: ~2 votes a day for the last 100 days (older ones get dropped by the 3-month rule), lots of reasons, some long
  var SAY = ['sếp khen trước cả phòng. chắc mai sếp đòi gì đó.', 'mưa ướt hết, quên áo mưa lần thứ 3 trong tuần.', 'ăn bún bò ngon xỉu', 'deadline dí sát nút mà vẫn kịp nộp, tự hào về bản thân ghê.',
    'cãi nhau với người yêu vì chuyện chọn quán ăn. cuối cùng ăn mì gói ở nhà.', 'ngủ quên, trễ họp 20 phút, vào thì họp đã xong.', 'trúng voucher trà sữa 50%', 'kẹt xe 2 tiếng trên cầu sài gòn, nghe hết một album luôn.',
    'mẹ gọi điện hỏi có người yêu chưa. chưa mẹ ơi.', 'hôm nay bình thường thôi, không có gì để kể.', 'được nghỉ sớm, về nhà nằm lướt điện thoại tới tối. một ngày hoàn hảo theo đúng nghĩa của một người lười như tui. mai lại đi làm tiếp, nhưng thôi kệ, nghĩ sau.',
    'mất ví. tìm cả buổi thì ra nó nằm trong tủ lạnh.', 'mu thắng rồi, ngủ ngon', 'mu lại thua. thôi tắt tivi đi ngủ.', 'con mèo nhà hàng xóm sang ngủ trên xe tui', 'phỏng vấn xong, chờ kết quả mà tim đập thình thịch',
    'được bạn cũ rủ đi cà phê sau 5 năm không gặp. ngồi nói chuyện từ chiều tới tối, kể đủ thứ chuyện hồi đi học, cười muốn xỉu. về nhà thấy nhẹ cả người, đúng là có những người bạn gặp lại là như chưa từng xa.',
    'đau răng cả ngày', 'đi xem concert anh trai, khóc như mưa', 'trời đẹp quá trời'];
  var seed = 7; var rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  document.getElementById('simHist').addEventListener('click', function () {
    var h = [], base = Date.now() + 7 * 3600e3;
    for (var i = 100; i >= 1; i--) {
      var day = new Date(base - i * 864e5).toISOString().slice(0, 10), n = rnd() < .15 ? 0 : rnd() < .5 ? 1 : 2;
      for (var j = 0; j < n; j++) h.push({ day: day, score: 1 + Math.floor(rnd() * 10), reason: rnd() < .7 ? SAY[Math.floor(rnd() * SAY.length)] : '' });
    }
    localStorage.setItem('ryd-history', JSON.stringify(h)); location.hash = '#history'; location.reload();
  });
  document.querySelectorAll('.simSt').forEach(function (x) { x.addEventListener('click', function () { if (window.__streak) window.__streak(+x.dataset.n); }); });
  document.getElementById('simHistX').addEventListener('click', function () { localStorage.removeItem('ryd-history'); location.reload(); });
})();
</script>
'''
assert s.count('<head>') == 1 and s.count('</body>') == 1
s = s.replace('<head>', '<head>\n' + PATCH, 1).replace('</body>', PANEL + '</body>', 1)
s = s.replace("const RKEY = 'ryd-votes';", "const RKEY = 'ryd-votes-sim-' + Date.now();", 1)
s = s.replace('<title>rateyourdays', '<title>rateyourdays – giả lập', 1)
s = s.replace('</head>', '<script>document.documentElement.classList.add("sim")</script>\n</head>', 1)  # shows the sky test slider
open(sys.argv[2], 'w').write(s)
