#!/bin/sh
# full build: main (EN+VI) and the 22/3 preview (EN+VI)
set -e
W=/home/user/work
python3 $W/vi.py /home/user/rateyourdays/index.html /home/user/vi/index.html
python3 $W/compose.py /home/user/rateyourdays/index.html /home/user/vi/index.html /home/user/dist/index.html
$W/mkpreview.sh /home/user/rateyourdays/index.html /tmp/p-en.html
$W/mkpreview.sh /home/user/vi/index.html /tmp/p-vi.html
python3 $W/compose.py /tmp/p-en.html /tmp/p-vi.html /home/user/dist/preview.html
for f in /home/user/rateyourdays/index.html /home/user/vi/index.html; do sed -n '/<script>/,/<\/script>/p' $f | awk 'NR>1' | sed '$d' > /tmp/c.js; node --check /tmp/c.js; done
echo built
python3 $W/mksim.py /home/user/rateyourdays/index.html /tmp/s-en.html
python3 $W/mksim.py /home/user/vi/index.html /tmp/s-vi.html
python3 $W/compose.py /tmp/s-en.html /tmp/s-vi.html /home/user/dist/sim.html
echo sim built
