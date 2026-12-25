# compose.py EN.html VI.html OUT.html
# one file, two languages. the english page carries the vietnamese page as inert text at the end.
# a tiny boot script at the top checks the saved choice (or a vietnamese browser on first visit);
# for vietnamese it swallows the rest of the english page (so none of its scripts run) and writes the vietnamese one instead.
import sys
en, vi, out = [open(p, encoding='utf-8').read() if i < 2 else p for i, p in enumerate(sys.argv[1:4])]
assert '<!--' not in vi and '</plaintext' not in vi.lower()
# big audio data (sounds, fire clip) is identical in both languages: keep it only in the english part,
# the vietnamese copy gets placeholders that the boot script fills back in from the english text.
import re
AUD = re.compile(r'data:audio/[a-z]+;base64,[A-Za-z0-9+/=]{2000,}')
en_aud = AUD.findall(en)
def _ph(m):
    return '@@A%d@@' % en_aud.index(m.group(0)) if m.group(0) in en_aud else m.group(0)
vi = AUD.sub(_ph, vi)
packed = vi.replace('</script', '<\\/script')
BOOT = """<script>
(function () {
  // browsers that block all site data throw on localStorage: use a stand-in that lasts until the page closes, so voting still works
  try { localStorage.getItem('ryd-lang'); } catch (e) {
    window.__noStore = 1; // the page tells the visitor once
    var mk = function (keep) { var m = {}, h = function (o, k) { return Object.prototype.hasOwnProperty.call(o, k); };
      // window.name outlives a reload of the same tab: enough to keep the chosen language and the vote limit
      if (keep) try { var o = JSON.parse(window.name); keep.forEach(function (k) { if (h(o, k)) m[k] = String(o[k]); }); } catch (e3) {}
      var save = function () { if (!keep) return; var o = {}; keep.forEach(function (k) { if (h(m, k)) o[k] = m[k]; }); try { window.name = JSON.stringify(o); } catch (e4) {} };
      return { getItem: function (k) { return h(m, k) ? m[k] : null; }, setItem: function (k, v) { m[k] = String(v); save(); }, removeItem: function (k) { delete m[k]; save(); } }; };
    try { Object.defineProperty(window, 'localStorage', { value: mk(['ryd-lang', 'ryd-id']), configurable: true }); Object.defineProperty(window, 'sessionStorage', { value: mk(), configurable: true }); } catch (e2) {}
  }
  var L = null; try { L = localStorage.getItem('ryd-lang'); } catch (e) {}
  if (!L) L = /^vi/i.test(navigator.language || '') ? 'vi' : 'en';
  if (L !== 'vi') return;
  document.write('<plaintext hidden>');
  document.addEventListener('DOMContentLoaded', function () {
    var t = document.querySelector('plaintext').textContent;
    var a = t.indexOf('RYD-VI-START'), b = t.lastIndexOf('RYD-VI-END');
    if (a < 0 || b < 0) return;
    var html = t.slice(t.indexOf('>', a) + 1, t.lastIndexOf('</script', b)).replace(/<\\\\\\/script/g, '</script');
    var aud = t.slice(0, a).match(/data:audio\\/[a-z]+;base64,[A-Za-z0-9+\\/=]{2000,}/g) || [];
    html = html.replace(/@@A(\\d+)@@/g, function (m, n) { return aud[+n] || ''; });
    setTimeout(function () { document.open(); document.write(html); document.close(); }, 0);
  });
})();
</script>
"""
assert en.count('<meta charset="utf-8">\n') == 1
res = en.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + BOOT, 1)
tail = '<script type="text/plain" id="RYD-VI-START">' + packed + '</script><i hidden>RYD-VI-END</i>\n'
res = res.replace('</body>', tail + '</body>', 1)
open(out, 'w', encoding='utf-8').write(res)
print('ok', len(res))
