import sys, re, urllib.request, os
BTN = os.environ.get('RYD_BTN', 'vote ngay')
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def R(old, new, count=1):
    global s
    n = s.count(old)
    if n == 0: sys.exit('MISSING: ' + old[:90])
    if count and n != count: sys.exit(f'COUNT {n}: ' + old[:90])
    s = s.replace(old, new)

# ---- font: Press Start 2P has no Vietnamese, use Tiny5 (pixel, has vietnamese subset) scaled up to match
R('<html lang="en">', '<html lang="vi">')

# long nav button label needs a tighter header on phones
if len(BTN) > 10:
    R('<style>\n', '<style>\n@media(max-width:420px){.sheet-in header{gap:1px!important}nav a{padding:8px 2px!important;font-size:12px!important}header .btn{font-size:11px!important;padding:9px 5px!important;flex:none}}\n', 1)
R('family=Press+Start+2P&family=Nunito', 'family=Press+Start+2P&family=Nunito')
R('--px:"Press Start 2P",monospace', '--px:"PxVi",monospace')
R('<style>\n', '<style>\n' + open('/home/user/work/pxvi.css').read() + '\n.h1{letter-spacing:.18em;word-spacing:.35em;line-height:1.75!important}\n.hsub{margin-top:14px!important}\n/* narrow pixel font: give small pixel-font labels room to breathe, like the english one */\n.hrange,.mt,.facts b,.note b,.slot .date,#loader p,#rbDone h2,.streak-in h3{letter-spacing:.16em;word-spacing:.45em}\n.hrange{font-size:13px!important;line-height:1.9!important;letter-spacing:.16em!important;word-spacing:.45em!important}\n.stats div{display:flex;flex-direction:column;justify-content:center}\n/* the brand logo stays in the english pixel font */\n.logo{font-family:"Press Start 2P",monospace!important}\n@media(max-width:520px){.hero h1{font-size:40px!important;line-height:2.05!important;letter-spacing:.08em;word-spacing:.2em}}\n@media(max-width:380px){.hero h1{font-size:36px!important}}\n@media(max-width:420px){nav a{flex:none!important}}@media(max-width:370px){.sheet-in .logo{font-size:7px!important}nav a{padding:8px 3px!important}header .btn{padding:9px 5px!important}}@media(max-width:340px){.sheet-in .logo{font-size:6px!important}nav a{font-size:11px!important;padding:8px 2px!important}header .btn{font-size:11px!important;padding:8px 4px!important}}\n', 1)

# ---- header / home
R('data-cur="en" aria-label="đổi sang tiếng việt"', 'data-cur="vi" aria-label="switch to english"')
R('<a href="#about">about</a>', '<a href="#about">giới thiệu</a>')
R('<a href="#result">result</a>', '<a href="#result">kết quả</a>')
R('<button class="btn" id="rate">rate now</button>', '<button class="btn" id="rate">' + BTN + '</button>')
R('id="greet">good morning, survivor</span><span class="tag">2 tries a day</span>', 'id="greet">chào buổi sáng, chiến binh</span><span class="tag">2 lượt mỗi ngày</span>')
R('aria-label="ambient sound volume" title="ambient sound"', 'aria-label="âm lượng âm thanh nền" title="âm thanh nền"')
R('aria-label="sound volume" aria-expanded="false" aria-controls="ambPop2">', 'aria-label="âm lượng" aria-expanded="false" aria-controls="ambPop2">')
R('</svg><span>sound</span></button>', '</svg><span>âm thanh</span></button>')
R('<span class="lbl">ambient sound</span><input id="ambVol2" type="range" min="0" max="100" step="5" aria-label="sound volume">', '<span class="lbl">âm thanh nền</span><input id="ambVol2" type="range" min="0" max="100" step="5" aria-label="âm lượng">')
R('<span class="lbl">ambient sound</span><input id="ambVol" type="range" min="0" max="100" step="5" aria-label="ambient sound volume">', '<span class="lbl">âm thanh nền</span><input id="ambVol" type="range" min="0" max="100" step="5" aria-label="âm lượng âm thanh nền">')
R('aria-label="rating scale"><span class="sl">rating scale</span>', 'aria-label="thang điểm"><span class="sl">thang điểm</span>')
EN_SCALE = ['cooked','burnt','crispy','soggy','mid','decent','kinda slay','served','slayed','ate']
VI_SCALE = ['toang','khét lẹt','cháy cạnh','nhão nhoẹt','tàm tạm','ổn áp','đỉnh','đỉnh nóc','kịch trần','bay phấp phới']
for i,(e,v) in enumerate(zip(EN_SCALE, VI_SCALE)):
    R(f'<li><b>{i+1}</b>{e}</li>', f'<li><b>{i+1}</b>{v}</li>')
R("const SCALE = ['cooked','burnt','crispy','soggy','mid','decent','kinda slay','served','slayed','ate'];",
  "const SCALE = [" + ",".join(f"'{w}'" for w in VI_SCALE) + "];")
R('<h1 class="h1">how is<br><span>your <em>day</em><i class="qm">?</i></span></h1>', '<h1 class="h1">hôm nay<br><span>bạn <em>sao rồi</em>?</span></h1>')
R("<p class=\"sub\">life sucks sometimes, yet you've survived <mark>100%</mark> of your worst days. so… how bad is this one?</p>",
  '<p class="sub">đời đôi khi hơi tồi, nhưng bạn đã sống sót qua <mark>100%</mark> những ngày tệ nhất rồi đó. vậy… hôm nay của bạn ra sao?</p>')
R("<button class=\"btn\" id=\"rate2\">rate my day</button><small>everyone's scores become one score for today</small>",
  '<button class="btn" id="rate2">' + BTN + '</button><small>cộng đồng mạng chung tay cho điểm mỗi ngày</small>')
R('<li>ratings close at <span class="tz" data-t="23:45"></span></li>', '<li>chốt sổ lúc <span class="tz" data-t="23:45"></span></li>')
R("<li>today's final score drops at <span class=\"tz\" data-t=\"00:00\"></span></li>", '<li>điểm hôm nay ra lò lúc <span class="tz" data-t="00:00"></span></li>')
R('<span class="lbl">today</span>', '<span class="lbl">hôm nay</span>')
R('<span class="open" id="openTxt">ratings open</span>', '<span class="open" id="openTxt">đang mở</span>')
R('aria-label="Pixel mascot holding a score sign"', 'aria-label="linh vật pixel cầm bảng điểm"')

# ---- about
R('<h1 class="h1">about this <em>mess</em></h1>', '<h1 class="h1">về cái web <em>tào lao</em> này</h1>')
R("<p><b>why did i make this site?</b> honestly? i'm unemployed and have nothing better to do. my calendar is wide open. like, <mark>suspiciously</mark> wide open.</p>",
  '<p><b>sao lại có cái trang này?</b> chia sẻ cùng cộng đồng mạng: tui đang thất nghiệp, rảnh không có gì làm. lỡ mua claude 600k/tháng thì <mark>bào cho đáng</mark> thôi! với lại lỡ hr có thấy thì biết đâu thoát kiếp thất nghiệp. 🙏</p>')
R("<p>but while i'm free, my claude isn't allowed to be. so i birthed this thing (well, i did the yelling, it did all the work). we call that teamwork!</p>\n", '')
R("<p>still, i want random strangers on the internet to know this: even the darkest days happen for a reason. so hang in there. better days are coming. probably not on a monday, <u>but they're coming.</u></p>",
  '<p>điều duy nhất tui muốn nhắn gửi đến mấy bà là: đêm không kéo dài mãi mãi, mặt trời rồi sẽ mọc. nên ráng lên, ngày đẹp trời sẽ tới. không hôm nay thì ngày mai, hoặc ngày kia, <u>nhưng chắc chắn sẽ tới.</u></p>')
R("<p>now come join me on a completely pointless quest to answer life's biggest question: <b>which day is the best day?</b></p>",
  '<p>sẵn sàng chưa? giờ thì cùng làm một nhiệm vụ vô bổ hết sức, để trả lời câu hỏi không ai quan tâm: <b>ngày nào mới là ngày đỉnh nhất?</b></p>')
R('<p class="sign">— one jobless human & one overworked ai</p>', '<p class="sign">— một content writer thất nghiệp & một con ai làm quần quật</p>')
R('<a class="btn" href="#rate">rate my day</a><a class="btn ghost" href="#result">see the results</a>', '<a class="btn" href="#rate">chấm ngày của tui</a><a class="btn ghost" href="#result">xem kết quả</a>')
R('<b>totally real stats</b>', '<b>số liệu thật 100%</b>')
R('<li><span>hours spent on this</span><span>too many</span></li>', '<li><span>số giờ đổ vào đây</span><span>nhiều vãi</span></li>')
R('<li><span>budget</span><span>$0</span></li>', '<li><span>ngân sách</span><span>0đ</span></li>')
R('<li><span>lines of code i wrote</span><span>0</span></li>', '<li><span>số dòng code tui viết</span><span>0</span></li>')
R('<li><span>lines claude wrote</span><span>all of them</span></li>', '<li><span>số dòng claude viết</span><span>tất tần tật</span></li>')
R('<li><span>job offers so far</span><span>0 (yet)</span></li>', '<li><span>số offer việc làm</span><span>0 (tạm thời)</span></li>')

# ---- result
R('<h1 class="h1">the <em>results</em></h1>', '<h1 class="h1">kết <em>quả</em></h1>')
R('</svg>fame</a>', '</svg>bảng vàng</a>'); R('</svg>shame</a>', '</svg>bảng nhọ</a>')
R('aria-label="year"', 'aria-label="năm"'); R('aria-label="month"', 'aria-label="tháng"', 0)
R("<span><i class=\"lb\"></i>luckiest day</span><span><i class=\"lw\"></i>worst day</span><span>score = median of everyone's votes, rounded (.5 goes up)</span>",
  '<span><i class="lb"></i>ngày hên nhất</span><span><i class="lw"></i>ngày xui nhất</span><span>điểm = trung vị phiếu của mọi người, làm tròn (từ 0,5 trở lên thì làm tròn lên)</span>')
R('<p class="sample">sample data for now. real votes show up here once voting goes live.</p>', '<p class="sample">dữ liệu mẫu thôi nha. phiếu thật sẽ hiện ở đây khi web chạy chính thức.</p>')
R('content:"  · see hall of fame →"', 'content:"  · xem bảng vàng →"')
R('content:"  · see hall of shame →"', 'content:"  · xem bảng nhọ →"')

# ---- hall
R('<h1 class="h1" id="hallTitle">hall of <em>fame</em></h1>', '<h1 class="h1" id="hallTitle">bảng <em>vàng</em></h1>')
R('</svg>hall of fame</a>', '</svg>bảng vàng</a>'); R('</svg>hall of shame</a>', '</svg>bảng nhọ</a>')
R('<button data-p="week">week</button><button data-p="month">month</button><button data-p="quarter">quarter</button><button data-p="year">year</button>',
  '<button data-p="week">tuần</button><button data-p="month">tháng</button><button data-p="quarter">quý</button><button data-p="year">năm</button>')
R('<p class="sample">sample data and sample reasons for now. the real top 3 shows up once voting goes live.</p>',
  '<p class="sample">dữ liệu và lý do mẫu thôi nha. top 3 thật sẽ hiện khi web chạy chính thức.</p>')

# ---- rate view
R('<h1 class="h1" id="rbTitle">rate your <em>day</em></h1>', '<h1 class="h1" id="rbTitle">chấm điểm <em>hôm nay</em></h1>')
R('aria-label="your score from 1 to 10"', 'aria-label="điểm của bạn từ 1 tới 10"')
R('<div class="rb-ends"><span>← absolutely cooked</span><span>ate, no crumbs →</span></div>', '<div class="rb-ends"><span>← toang toàn tập</span><span>bay phấp phới luôn →</span></div>')
R('aria-live="polite">pick a number. no pressure. (some pressure.)</p>', 'aria-live="polite">chọn một số đi. chọn mới có điểm nha mấy bà!</p>')
R('for="rbWhy">care to share your reason? <small>(optional)</small></label>', 'for="rbWhy">có muốn kể lý do không? <small>(không bắt buộc)</small></label>')
R("placeholder=\"we don't judge, be your damn self here\"", 'placeholder="cứ trút nỗi lòng vào đây (nếu trửi thề hãy viết tắt 🥰)"')
R('id="rbGo" disabled>lock it in</button>', 'id="rbGo" disabled>chốt đơn</button>')
R("<mark>*where does my reason go?</mark> it's anonymous, and you can reread it in your history. the most unhinged ones make the hall of fame or shame.", '<mark>*lý do bạn viết sẽ đi đâu?</mark> gửi đi ẩn danh, bạn xem lại được trong phần lịch sử. lý do "độc lạ" nhất sẽ được xướng tên trên bảng vàng hoặc bảng nhọ.')
R('<mark>*why 2 votes a day?</mark> because one rough morning shouldn\'t get the final say. your last vote is the one that counts.', '<mark>*sao mỗi ngày tới 2 lượt?</mark> sếp la buổi sáng nhưng chiều sếp có thể tăng lương. điểm số cuối cùng mới quan trọng.')
R('<h2 id="rbDoneT">your rating has been recorded.</h2>', '<h2 id="rbDoneT">điểm của bạn đã được ghi nhận.</h2>')
R('<button class="btn" id="rbOk">got it</button>', '<button class="btn" id="rbOk">oke luôn</button>')

# ---- my history page
R('</svg>my history</a>', '</svg>lịch sử của tui</a>')
R('<h1 class="h1" id="hiTitle">my <em>history</em></h1>', '<h1 class="h1" id="hiTitle">lịch sử <em>của tui</em></h1>')
R("<p class=\"hsub\" id=\"hiSub\">every score you gave in the last 3 months, right here. this list lives only in this browser: switch phones or clear your data and it's gone.</p>",
  '<p class="hsub" id="hiSub">tất cả điểm bạn chấm trong 3 tháng gần nhất nằm hết ở đây. danh sách này chỉ nằm trong trình duyệt này thôi: đổi điện thoại hay xoá dữ liệu là bay màu.</p>')
R('id="rbHist">see my history</a>', 'id="rbHist">xem lịch sử của tui</a>')
R("""  wd: ['mon','tue','wed','thu','fri','sat','sun'],
  month: (m, y) => `${MONTHS_EN[m-1]} ${y}`,
  stats: ['your votes', 'days rated', 'your average', 'your best day', 'your worst day'],
  notes: 'your reasons',
  noNotes: 'no reasons written this month. a person of few words.',
  empty: 'nothing here yet. your scores show up here after you vote.',
  go: 'rate my day'""", """  wd: ['t2','t3','t4','t5','t6','t7','cn'],
  month: (m, y) => `${MONTHS_EN[m-1]}/${y}`,
  stats: ['số vote của bạn', 'số ngày đã chấm', 'điểm trung bình', 'ngày đỉnh nhất', 'ngày toang nhất'],
  notes: 'lý do bạn đã viết',
  noNotes: 'tháng này bạn chưa viết lý do nào. kiệm lời ghê.',
  empty: 'chưa có gì hết. chấm điểm trước đi rồi mới thấy kết quả nha!',
  go: 'chấm ngày của tui'""")

# ---- footer / loader / peek
R('<b id="factY">on this day</b>', '<b id="factY">ngày này</b>')
R('</svg>feedback</a>', '</svg>góp ý</a>')
R('<p>finding today…</p>', '<p>đang lật tới hôm nay…</p>')
R('title="Preview the sky at another hour">preview time', 'title="xem bầu trời ở giờ khác">xem giờ khác')

# ---- JS: dates
R("const MON = ['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];", "const MON = ['TH01','TH02','TH03','TH04','TH05','TH06','TH07','TH08','TH09','TH10','TH11','TH12'];")
R("const DAY = ['sun','mon','tue','wed','thu','fri','sat'];", "const DAY = ['cn','t2','t3','t4','t5','t6','t7'];\nconst pad2 = n => String(n).padStart(2,'0');\nconst DAYF = ['chủ nhật','thứ hai','thứ ba','thứ tư','thứ năm','thứ sáu','thứ bảy'];")
R("$('#dateTxt').textContent = `${DAY[now.getDay()]} · ${now.getDate()} ${MON[now.getMonth()]} ${now.getFullYear()}`;",
  "$('#dateTxt').textContent = `${DAYF[now.getDay()]} · ${pad2(now.getDate())}/${pad2(now.getMonth()+1)}/${now.getFullYear()}`;")
R("your browser is blocking saved data. you can still vote, but your history won't be kept.", 'trình duyệt của bạn đang chặn lưu dữ liệu. vẫn vote được nha, nhưng lịch sử sẽ không được lưu.')
R('class="tx" aria-label="close"', 'class="tx" aria-label="đóng"')
R("toast('psst! tap <b>rate now</b> to score today from 1 to 10. you get 2 tries.')", "toast('bấm <b>" + BTN + "</b> để chấm hôm nay từ 1 tới 10. mỗi người 2 lượt nha.')")

# special days: vietnamese greetings, no western holidays
R("const SPG = { tet: 'happy tet holiday' };", "const SPG = { tet: 'chúc mừng năm mới!', trungthu: 'trung thu vui vẻ', reunify: 'mừng ngày thống nhất', labor: 'mừng quốc tế lao động', national: 'mừng quốc khánh', martyrs: 'tri ân các anh hùng liệt sĩ', aug: 'kỷ niệm cách mạng tháng tám', teacher: 'nhớ ơn các thầy cô' };")
R("const WEST = d => {", "const WEST = d => null;\nconst WEST_EN = d => {")

# result page
R("const MONTHS_EN = ['january','february','march','april','may','june','july','august','september','october','november','december'];",
  "const MONTHS_EN = ['tháng 01','tháng 02','tháng 03','tháng 04','tháng 05','tháng 06','tháng 07','tháng 08','tháng 09','tháng 10','tháng 11','tháng 12'];")
R("'opens 3:00 am' : m >= 1425 ? 'closed' : 'voting…'", "'mở 03:00' : m >= 1425 ? 'đã đóng' : 'đang chấm…'")
R('.slot .date{font-size:10.5px;line-height:1.6}', '.slot .date{font-size:12.5px;line-height:1.6;letter-spacing:.05em;word-spacing:.1em}')
R("title=\"${num(x.votes)} vote${x.votes === 1 ? '' : 's'} · ${word}\"", 'title="${num(x.votes)} phiếu · ${word}"')
R("${tag === 'best' ? '★ luckiest' : tag === 'worst' ? '☁ worst' : word}", "${tag === 'best' ? '★ hên nhất' : tag === 'worst' ? '☁ xui nhất' : word}")
R("['mon','tue','wed','thu','fri','sat','sun'].map(d =>", "['t2','t3','t4','t5','t6','t7','cn'].map(d =>")
R("$('#monthTitle').textContent = `${MONTHS_EN[M-1]} ${Y}`;", "$('#monthTitle').textContent = `${MONTHS_EN[M-1]}/${Y}`;")
R("const fmtDays = list => list.map(x => `${MONTHS_EN[M-1].slice(0,3)} ${x.d}`).join(', ');", "const fmtDays = list => list.map(x => `${pad2(x.d)}/${pad2(M)}`).join(', ');")
R("const MORE = ['more', 'less'];", "const MORE = ['xem thêm', 'thu gọn'];")
R("const NUM = 'en';", "const NUM = 'vi';")
R("['votes', 'votes this month', num(total)],", "['votes', 'số vote tháng này', num(total)],")
R("['days', 'days scored', `${scored.length} of ${live}`],", "['days', 'ngày đã chấm', `${scored.length} / ${live}`],")
R("['avg', 'average score', `${avg} / 10`],", "['avg', 'điểm trung bình', `${avg} / 10`],")
R("['busy', 'busiest day', `${fmtDays(busiest.slice(0, 3))}${busiest.length > 3 ? ` +${busiest.length - 3}` : ''} · ${num(most)} vote${most === 1 ? '' : 's'}`],", "['busy', 'ngày đông vui nhất', `${fmtDays(busiest.slice(0, 3))}${busiest.length > 3 ? ` +${busiest.length - 3}` : ''} · ${num(most)} phiếu`],")
R("bests.length > 1 ? 'luckiest days' : 'luckiest day',", "'ngày hên nhất',"); R("<i class=tie>(tie)</i>' : ''}<small>scored ${best}/10", "<i class=tie>(đồng hạng)</i>' : ''}<small>được ${best}/10")
R("worsts.length > 1 ? 'worst days' : 'worst day',", "'ngày xui nhất',"); R("<i class=tie>(tie)</i>' : ''}<small>scored ${worst}/10", "<i class=tie>(đồng hạng)</i>' : ''}<small>được ${worst}/10")
R("[['avg', 'loading…', '–', 'wide']]", "[['avg', 'đang tải…', '–', 'wide']]"); R('<p class="hempty">loading…</p>', '<p class="hempty">đang tải…</p>')
R("[['avg', 'nothing yet', 'come back tomorrow', 'wide']]", "[['avg', 'chưa có gì', 'mai quay lại nha', 'wide']]")

R("${MONTHS_EN[+m.slice(5)-1]} ${m.slice(0,4)}</option>", "${MONTHS_EN[+m.slice(5)-1]}/${m.slice(0,4)}</option>")
# hall
R("""  fame: ['slept 9 hours. no alarm. no regrets.','my crush replied with more than "haha".','found 50k in my old jeans.','mu won. that\\'s the whole reason.','boss called in sick. office was a spa.','the bánh mì lady gave me extra pâté.'],
  shame: ['stepped in a puddle. socks on.','mu lost. again. i\\'m tired.','the grab driver cancelled 4 times.','spilled cà phê sữa đá on my laptop.','printer said no. printer always says no.','said "you too" when the waiter said enjoy your meal.']""",
"""  fame: ['ngủ 9 tiếng. không báo thức. không hối hận.','crush rep tin nhắn dài hơn chữ "haha".','lục quần jean cũ thấy tờ 50k.','mu thắng. hết lý do.','sếp xin nghỉ ốm. văn phòng thành spa.','cô bán bánh mì cho thêm pa tê.'],
  shame: ['lội vũng nước. đang mang tất.','mu lại thua. mệt lắm rồi.','tài xế grab hủy 4 lần liền.','đổ cà phê sữa đá lên laptop.','máy in nói không. máy in lúc nào cũng nói không.','nhân viên chúc ngon miệng, tui đáp "bạn cũng vậy".']""")
R("fame: 'the days that ate and left no crumbs. framed forever, by popular vote.',", "fame: 'những ngày đỉnh nóc kịch trần. đóng khung treo tường, toàn dân bình chọn.',")
R("shame: 'the days that got absolutely cooked. we don\\'t talk about them. (we do, right here.)'", "shame: 'đen thôi, đỏ lại mấy hồi. chôn vùi những ngày không như ý ở đây.'")
R("let [a, b] = startOf(0), label = `this ${p} (so far)`;", "const PV = {week:'tuần', month:'tháng', quarter:'quý', year:'năm'};\n  let [a, b] = startOf(0), label = `${PV[p]} này (tạm tính)`;")
R("label = `last ${p} (final)`;", "label = `${PV[p]} trước (đã chốt)`;")
R("const fmtD = d => `${DAY[d.getDay()]}, ${MONTHS_EN[d.getMonth()].slice(0,3)} ${d.getDate()}`;", "const fmtD = d => `${DAY[d.getDay()]}, ${pad2(d.getDate())}/${pad2(d.getMonth()+1)}`;")
R("$('#hallTitle').innerHTML = `hall of <em>${hallKind}</em>`;", "$('#hallTitle').innerHTML = `bảng <em>${hallKind === 'fame' ? 'vàng' : 'nhọ'}</em>`;")
R("'no day scored 6 or more here. rough stretch, huh.' : 'no day scored under 6 here. look at us thriving.'", "'chưa ghi nhận ngày có điểm cao nhất. vậy là ngày nào cũng oke!' : 'trộm vía, chưa ghi nhận ngày nào dưới 6 điểm.'")
R("'<p class=\"hempty\">no finished days here yet. check back tomorrow.</p>'", "'<p class=\"hempty\">chưa có ngày nào chốt điểm. mai ghé lại nha.</p>'")
R("${fame ? 'luckiest' : 'rock bottom'}", "${fame ? 'hên nhất' : 'chạm đáy'}")
R("${num(c.votes)} vote${c.votes === 1 ? '' : 's'}${top.filter(x => x.rank === 1).length > 1 ? ' · shared #1' : ''}", "${num(c.votes)} phiếu${top.filter(x => x.rank === 1).length > 1 ? ' · đồng hạng #1' : ''}")
R("${word(x.score)} · ${num(x.votes)} vote${x.votes === 1 ? '' : 's'}</small>", "${word(x.score)} · ${num(x.votes)} phiếu</small>")
R("no day has ${MINV} votes yet. that's the minimum to get on the board.", "chưa có ngày nào đủ ${MINV} phiếu để lên bảng.")
R("'<p class=\"hempty\">only one day made the cut so far. the rest of the top 3 fills in as days end.</p>'", "'<p class=\"hempty\">mới có một ngày lọt bảng. top 3 sẽ đầy dần khi các ngày kết thúc.</p>'")

# stories picked by the owner (user copy 24/12: "vitamin cười cho toàn dân", "gửi bạn thật nhiều cái ôm online")
R("""h: 'honorable mentions', s: 'no high score needed, just comedy. vitamin lol for everyone.', q: [[5, 'shook the boss\\'s hand at my interview. he was there to deliver water.'], [7, 'sent "love you babe" to the company group chat. the boss hearted it. not sure if i\\'m fired or taken.'], [6, 'power went out 10 minutes into my workout. the universe gets me.']]""",
"""h: 'đáng được nhắc tên', s: 'không cần điểm cao, chỉ cần hề. vitamin cười cho toàn dân.', q: [[5, 'đi phỏng vấn, tự tin bắt tay sếp. hoá ra là anh giao nước.'], [7, 'nhắn "dạ em yêu anh" vào nhóm công ty. sếp thả tim. giờ tui không biết mình còn việc hay có thêm người yêu.'], [6, 'tập gym được 10 phút thì cúp điện. ông trời cũng thương tui.']]""")
R("""h: 'group hug', s: 'some days just need someone to sit next to you. sending you lots of online hugs.', q: [[6, 'found the sweater grandma knitted me. it doesn\\'t fit anymore. put it back in the closet anyway.'], [5, 'we broke up after 4 years. still bought two milk teas on the way home.'], [7, 'mom asked if i\\'d eaten. said yes. i hadn\\'t, but her voice was enough.']]""",
"""h: 'ôm một cái', s: 'có những ngày chỉ cần ai đó ngồi cạnh. gửi bạn thật nhiều cái ôm online.', q: [[6, 'hôm nay dọn phòng thấy cái áo len ngoại đan. mặc thử thì chật rồi mà không nỡ cất.'], [5, 'chia tay sau 4 năm. tối về vẫn quen tay mua 2 ly trà sữa.'], [7, 'mẹ gọi hỏi ăn cơm chưa, tui nói rồi. thật ra chưa, mà nghe giọng mẹ là no.']]""")
R("<span>rated ${x.score}/10</span>", "<span>chấm ${x.score}/10</span>")
R("font:18px/1.5 var(--px);letter-spacing:-.04em;word-spacing:-.2em;color:var(--deep)", "font:20px/1.5 var(--px);letter-spacing:.1em;word-spacing:.3em;color:var(--deep)")
R(".tales h2{font-size:15px}", ".tales h2{font-size:19px}")

# atvncg facts
ATV = {
'01-25':'2024|"anh trai vượt ngàn chông gai", phiên bản việt của "call me by fire", chính thức được công bố.',
'06-28':'2024|bài hát chủ đề "hỏa ca" ra mắt.',
'06-29':'2024|tập 1 "anh trai vượt ngàn chông gai" lên sóng vtv3.',
'10-19':'2024|chung kết "anh trai vượt ngàn chông gai" lên sóng, cường seven thành trưởng "gia tộc anh tài toàn năng" 17 thành viên. cùng đêm đó, concert day 1 kéo khoảng 20.000 khán giả tới ravopark thủ đức.',
'12-14':'2024|concert atvncg day 2 thắp sáng vinhomes ocean park 3, hưng yên.',
'03-22':'2025|concert atvncg day 3 chiếm sóng khu đô thị the global city, thủ đức, tp.hcm.',
'03-23':'2025|concert atvncg day 4 tiếp tục cháy tại the global city, tp.hcm.',
'06-14':'2025|concert atvncg day 5 bùng nổ tại vinhomes ocean park 3, hưng yên.',
'06-15':'2025|concert atvncg day 6, đêm thứ hai ở hưng yên.',
'09-06':'2025|concert atvncg day 7 mở màn cuối tuần cuối cùng tại tp.hcm.',
'09-07':'2025|concert atvncg thứ 8 kéo dài quá 1 giờ sáng, đủ 33 anh tài và hơn 50 bài hát.',
'04-26':'2026|các anh tài tái hợp trong "gai home concert" ở hưng yên, đúng dịp nghỉ lễ giỗ tổ hùng vương.'}
start = s.index('const ATVNCG = {'); end = s.index('};', start)
s = s[:start] + 'const ATVNCG = {\n' + ',\n'.join(f"'{k}':'{v}'" for k,v in ATV.items()) + '\n' + s[end:]
import json as _j
_FV = _j.load(open('/home/user/work/facts_vi.json'))
start = s.index('const FACTS = {'); end = s.index('};', start)
s = s[:start] + 'const FACTS = {\n' + ',\n'.join("'%s':'%s'" % (k, v.replace("'", "\\'")) for k, v in _FV.items()) + '\n' + s[end:]

import json as _json
for _n, _f in (('FACTS28','facts28.json'), ('FACTS29','facts29.json')):
    _d = _json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), _f)))
    start = s.index('const %s = {' % _n); end = s.index('};', start)
    s = s[:start] + ('const %s = {\n' % _n) + ',\n'.join("'%s':'%s'" % (k, (x[0] + '|' + x[2]).replace("'", "\\'")) for k, x in sorted(_d.items())) + '\n' + s[end:]
R("a.setAttribute('aria-label', 'watch anh trai vượt ngàn chông gai on youtube');", "a.setAttribute('aria-label', 'xem anh trai vượt ngàn chông gai trên youtube');")
R("{ head: 'on this day, some years ago', t: 'the owner of this website was born. the world got a little more chaotic. go say happy birthday on threads.', atv: false }",
  "{ head: 'ngày này, mấy năm trước', t: 'chủ web này chào đời. thế giới từ đó loạn hơn một chút. ghé threads chúc mừng sinh nhật đi.', atv: false }")
R("y: +y < 0 ? `${-y} bc` : y", "y: +y < 0 ? `${-y} tcn` : y")
R("f.head || `on this day in ${f.y}`", "f.head || `ngày này năm ${f.y}`")

# place names shown in vietnamese
VN = {'ha long bay':'vịnh hạ long','one pillar pagoda':'chùa một cột','golden bridge':'cầu vàng','hoi an ancient town':'phố cổ hội an','ben thanh market':'chợ bến thành',
'landmark 81':'landmark 81','son doong cave':'hang sơn đoòng','thien mu pagoda':'chùa thiên mụ','hai phong opera house':'nhà hát lớn hải phòng','cai rang floating market':'chợ nổi cái răng',
'o quy ho pass':'đèo ô quy hồ','dien bien phu victory monument':'tượng đài chiến thắng điện biên phủ','moc chau tea hills':'đồi chè mộc châu','mau son mountain':'núi mẫu sơn',
'sam son beach':'biển sầm sơn','kim lien village':'làng sen kim liên','thien cam beach':'biển thiên cầm','ban gioc waterfall':'thác bản giốc','lung cu flag tower':'cột cờ lũng cú',
'fansipan peak':'đỉnh fansipan','nui coc lake':'hồ núi cốc','hung kings temple':'đền hùng','quan ho singing on the lake':'hát quan họ trên thuyền','keo pagoda bell tower':'gác chuông chùa keo',
'trang an':'tràng an','ly son island':'đảo lý sơn','banh it cham towers':'tháp chăm bánh ít','nha trang beach':'biển nha trang','da lat railway station':'ga đà lạt','ganh da dia':'gành đá đĩa',
'nam cat tien forest':'rừng nam cát tiên','ba den mountain':'núi bà đen','ben tre coconut groves':'vườn dừa bến tre','dong thap lotus fields':'đồng sen đồng tháp','bac lieu wind farm':'cánh đồng điện gió bạc liêu',
'tra su cajuput forest':'rừng tràm trà sư','pho':'phở','banh mi':'bánh mì','ca phe sua da':'cà phê sữa đá','bun cha':'bún chả','banh xeo':'bánh xèo','goi cuon':'gỏi cuốn','com tam':'cơm tấm',
'bun bo hue':'bún bò huế','che ba mau':'chè ba màu','banh chung':'bánh chưng','nuoc mia':'nước mía','banh cuon':'bánh cuốn','xoi xeo':'xôi xéo','tra da on the sidewalk':'trà đá vỉa hè',
'mi quang':'mì quảng','banh flan':'bánh flan','independence palace':'dinh độc lập','ho chi minh mausoleum':'lăng chủ tịch hồ chí minh',
'great wall of china':'vạn lý trường thành','n seoul tower':'tháp n seoul','taj mahal':'đền taj mahal','mount fuji':'núi phú sĩ','angkor wat':'đền angkor wat',
'petronas towers':'tháp đôi petronas','burj khalifa':'tháp burj khalifa','marina bay sands':'marina bay sands','borobudur':'đền borobudur','wat arun':'chùa wat arun',
'bagan temples':'đền tháp bagan','chocolate hills':'đồi sô-cô-la','neuschwanstein castle':'lâu đài neuschwanstein','venice canals':'kênh đào venice','eiffel tower':'tháp eiffel',
'dutch windmills & tulips':'cối xay gió và hoa tulip hà lan','old trafford':'sân old trafford','santorini':'đảo santorini','colosseum':'đấu trường la mã','sagrada familia':'nhà thờ sagrada família',
'tower bridge':'cầu tháp london','charles bridge, prague':'cầu charles, praha','brandenburg gate':'cổng brandenburg',"santa's village, rovaniemi":'làng ông già noel, rovaniemi'}
names = re.findall(r"name: '([^']+)'", s)
missing = [n for n in names if n not in VN]
if missing: sys.exit('no VN name for: ' + ', '.join(missing))
R("$('#place').textContent = cur.name;", "$('#place').textContent = VN_NAME[cur.name] || cur.name;")
R("const showPlace = () => {", "const VN_NAME = " + repr(VN) + ";\nconst showPlace = () => {")

# greeting / clock / status
R("const GREET = h => h < 3 ? 'hey night owl' : h < 11 ? 'good morning, survivor' : h < 14 ? 'lunch break? rate it' : h < 18 ? 'afternoon slump detected' : 'evening, champ';",
  "const GREET = h => h < 4 ? 'muốn chạy thận hả?' : h < 8 ? '+1 con chim sớm' : h < 11.5 ? 'bán mình cho tư bản' : h < 12.5 ? 'đi ăn trưa đi' : h < 14 ? 'ngủ trước tasks sau' : h < 17 ? 'trà sữa chưa?' : h < 20 ? 'tạm biệt tư bản' : h < 22 ? 'xõa đi' : 'ngủ đi mấy má';")
R("`${hm(t)} GMT+7 (${hm(yours(t))} your time)`", "`${hm(t)} GMT+7 (${hm(yours(t))} giờ chỗ bạn)`")
R("return H === 0 && M === 0 ? 'midnight' : `${H % 12 || 12}:${String(M).padStart(2,'0')} ${H < 12 ? 'am' : 'pm'}`; };", "return `${String(H).padStart(2,'0')}:${String(M).padStart(2,'0')}`; };")
R("  more: 'more', less: 'less', loadMore: n => `show ${n} more`, all: 'show all days', dayNotes: d => `your reasons · ${d}`", "  more: 'xem thêm', less: 'thu gọn', loadMore: n => `xem thêm ${n} lý do`, all: 'xem cả tháng', dayNotes: d => `lý do ngày ${d}`")
R("open ? `● open now · closes ${tzTxt('23:45')}` : (gh >= 23.75 ? `closed · counting today's score` : `closed · opens ${tzTxt('03:00')}`)",
  "open ? `● đang mở · đóng lúc ${tzTxt('23:45')}` : (gh >= 23.75 ? `đã đóng · đang đếm điểm hôm nay` : `đã đóng · mở lại lúc ${tzTxt('03:00')}`)")

# rate
R("""const RSAY = ['oof. sending a virtual hug. and snacks.','burnt toast energy. tomorrow\\'s a new loaf.','crispy around the edges. we see you.','soggy, like cereal left too long. valid.','perfectly mid. the beige of days.','decent! not bad, not a movie either.','kinda slay. a solid little day.','served. look at you go.','slayed. who hurt the haters?','ate and left no crumbs. main character behavior.'""",
  """const RSAY = ['cho tui gửi bạn một cái ôm nha, stay strong bấy bề.','một với một là hai, tomorrow will be fine.','gắp lửa bỏ tay tui, vận xui ngày mai hết.','hôm nay nhão nhoẹt, ngày mai nét nèn nẹt liền 🫦.','tàm tạm đúng nghĩa. chào mừng tới với hội người mid đặc.','trên trung bình, học sinh khá cũng có giấy khen á.','chậm mà chắc, đỉnh nóc mấy hồi.','ghê chưa ghê chưa? xin vía nha.','kịch trần. nhìn mẹ nè con!','ăn và không để lại vụn. slayyy!'""")
R("$('#rbSay').textContent = 'pick a number. no pressure. (some pressure.)';", "$('#rbSay').textContent = 'chọn một số đi. chọn mới có điểm nha mấy bà!';")
R("$('#rbSub').textContent = `${DAY[now.getDay()]}, ${now.getDate()} ${MON[now.getMonth()].toLowerCase()}. ${2 - myVotes().length === 2 ? 'you have 2 tries today.' : 'last try of the day. make it count.'}`;",
  "$('#rbSub').textContent = `${DAYF[now.getDay()]}, ${pad2(now.getDate())}/${pad2(now.getMonth()+1)}. ${2 - myVotes().length === 2 ? 'bạn còn 2 lượt.' : 'bạn còn 1 lượt.'}`;")
R("couldn't load the scores. refresh to try again?", "chưa tải được điểm. tải lại trang thử nha?")
R("'sending…'", "'đang gửi…'")
R("couldn't send it. tap again?", "mạng lỗi, chưa gửi được. bấm lại nha?")
R("showDone('ratings are closed right now.', `they open again at ${tzTxt('03:00')}. go sleep, survivor.`, 0);", "showDone('đóng cửa. điên cuồng tính toán.', `mở lại lúc ${tzTxt('03:00')}. mời cộng đồng mạng quay lại sau.`, 0);")
R("showDone('you already used both tries today.', 'come again tomorrow?', 0);", "showDone('hôm nay bạn xài hết 2 lượt rồi.', 'mai quay lại nha?', 0);")
R("""  7: ['wow! 7 days in a row!', "you're basically a regular now 🤩"],
  14: ['wow! 14 days in a row!', 'keep coming back, a little gift is on its way 🎁'],
  30: ['wow! 30 days in a row!', 'a certificate for our ride-or-die regular ✨']""", """  7: ['wow! bạn đã đánh giá 7 ngày liên tục!', 'sắp thành fan cứng rồi 🤩'],
  14: ['wow! bạn đã đánh giá 14 ngày liên tục!', 'tiếp tục truy cập nha, sắp được tặng quà ó 🎁'],
  30: ['wow! bạn đã đánh giá 30 ngày liên tục!', 'tặng fan cứng cái phiếu chứng nhận ✨']""")
R('<button class="btn ghost" id="stCert">get my certificate</button>', '<button class="btn ghost" id="stCert">tải phiếu chứng nhận</button>')
R('<button class="btn ghost" id="rbShare">share my day</button>', '<button class="btn ghost" id="rbShare">chia sẻ điểm hôm nay</button>')
R('<div class="st-btns"><button class="btn" id="shotSave">save image</button><button class="btn ghost" id="shotX">close</button>',
  '<div class="st-btns"><button class="btn" id="shotSave">lưu ảnh</button><button class="btn ghost" id="shotX">đóng</button>')
R("""  day: 'my day today', foot: 'how is yours? rate it at', file: 'my-day',
  cert: 'certificate', certSub: 'proudly awarded to you for',
  certL1: 'visiting ' + SITE_URL, certL2: 'and rating your day',
  certDays: n => `${n} days in a row`, rankL: 'rank:', rank: { 7: 'rising fan', 14: 'loyal fan', 30: 'ride-or-die regular' },
  issued: 'issued', certFile: n => `certificate-${n}-days`,
  track: [0, 0]""", """  day: 'hôm nay của tui', foot: 'hôm nay của bạn mấy điểm? vào chấm nè', file: 'diem-hom-nay',
  cert: 'phiếu chứng nhận', certSub: 'trao tặng bạn vì đã',
  certL1: 'ghé ' + SITE_URL, certL2: 'và tham gia đánh giá',
  certDays: n => `${n} ngày liên tục`, rankL: 'hạng:', rank: { 7: 'fan mới nổi', 14: 'fan chăm chỉ', 30: 'fan cứng chính hiệu' },
  issued: 'cấp ngày', certFile: n => `chung-nhan-${n}-ngay`,
  track: [.16, .45]""")
R("const cardDate = d => `${DAY[d.getDay()]}, ${d.getDate()} ${MON[d.getMonth()].toLowerCase()} ${d.getFullYear()}`;",
  "const cardDate = d => `${DAYF[d.getDay()]}, ${pad2(d.getDate())}/${pad2(d.getMonth()+1)}/${d.getFullYear()}`;")
R("const ZOOM_TXT = ['zoom in', 'zoom out'];", "const ZOOM_TXT = ['phóng to', 'thu nhỏ'];")
R("showDone('your rating has been recorded.', used >= 2 ? 'that was your last try. come again tomorrow?' : 'you have 1 try left today.', score);",
  "showDone('điểm của bạn đã được ghi nhận.', used >= 2 ? 'đó là lượt cuối rồi. mai quay lại nha?' : 'hôm nay bạn còn 1 lượt.', score);")
pass  # title stays rateyourdays
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
