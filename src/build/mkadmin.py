# owner page: put the public database address in. usage: mkadmin.py out.html
import sys, os, re
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'admin2/index.html')).read()
d = re.search(r"const DB = \{ url: '[^']+', key: '[^']+' \};", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mkdeploy.py')).read()).group(0)
assert s.count('const DB = null;') == 1
open(sys.argv[1], 'w').write(s.replace('const DB = null;', d))
