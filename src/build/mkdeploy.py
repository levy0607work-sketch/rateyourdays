# make the live-site copy: dist/index.html + favicon links in <head>, test slider hidden
import sys
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
head = ('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n'
        # link preview (threads, facebook, zalo): one picture for everyone, vietnamese
        '<meta name="description" content="vào đây đánh giá ngày của bạn">\n'
        '<meta property="og:type" content="website">\n<meta property="og:site_name" content="rateyourdays">\n'
        '<meta property="og:url" content="https://rateyourdays.vercel.app/">\n'
        '<meta property="og:title" content="vào đây đánh giá ngày của bạn">\n'
        '<meta property="og:description" content="cộng đồng mạng chung tay cho điểm mỗi ngày">\n'
        '<meta property="og:image" content="https://rateyourdays.vercel.app/og.png">\n'
        '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<style>#peek{display:none!important}</style>\n')
i = s.index('<link rel="icon" href=\'data:image/svg+xml')
s = s[:i] + head + s[i:]
# real votes: the page is in the file twice (EN + VI). this key is the public one, made to be seen in the browser.
def both(a, b):
    global s
    assert s.count(a) == 2, (s.count(a), a)
    s = s.replace(a, b)
both('const DB = null;', "const DB = { url: 'https://aosrfyayxoehavgqmdrr.supabase.co', key: 'sb_publishable_nsVCIp0Z7YZLUv0I9deTHQ_TS1f9mpK' };")
both("const LAUNCH = '2026-10-01';", "const LAUNCH = '2026-12-24';")
open(out, 'w').write(s)
