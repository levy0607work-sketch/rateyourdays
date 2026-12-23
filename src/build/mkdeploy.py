# make the live-site copy: dist/index.html + favicon links in <head>, test slider hidden
import sys
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
head = ('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n'
        '<style>#peek{display:none!important}</style>\n')
i = s.index('<link rel="icon" href=\'data:image/svg+xml')
s = s[:i] + head + s[i:]
open(out, 'w').write(s)
