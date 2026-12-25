# owner page demo with invented comments kept in memory. usage: mkadmindemo.py out.html
import sys, os
d=os.path.dirname(os.path.abspath(__file__)); s=open(d+'/admin2/index.html').read()
fake=r'''const DB = { url: '', key: '' };
{ // demo: a pretend server, nothing is sent or saved
const POOL = `3|đi phỏng vấn, tự tin bắt tay sếp. hoá ra là anh giao nước.
7|nhắn "dạ em yêu anh" vào nhóm công ty. sếp thả tim.
6|tập gym được 10 phút thì cúp điện. ông trời cũng thương tui.
5|dọn phòng thấy cái áo len ngoại đan. mặc thử thì chật rồi mà không nỡ cất.
4|chia tay sau 4 năm. tối về vẫn quen tay mua 2 ly trà sữa.
7|mẹ gọi hỏi ăn cơm chưa, tui nói rồi. thật ra chưa.
9|được tăng lương =)) đủ mua thêm 1 ly cà phê mỗi ngày
8|trúng vé số 100k, khao cả phòng 300k
2|thi rớt lần 3. bác giữ xe chúc năm sau gặp lại.
10|con chó nhà tui biết bắt tay rồi!!!
3|nằm viện một mình, cô giường bên chia cho nửa trái cam.
6|bình thường
5|mưa, kẹt xe, ướt hết giày
8|ngủ trưa 3 tiếng, dậy tưởng mai rồi
1|hôm nay là giỗ ba. nhớ ba.
7|nấu ăn lần đầu không cháy, chỉ hơi đen
4|liên hệ 0900 000 000 để vay tiền nhanh
9|crush hỏi mượn cây bút. tui đưa luôn cả hộp.
6|mua nhầm size áo, giờ có thêm cái áo ngủ
8|được cô bán xôi nhớ mặt, thêm trứng miễn phí
2|laptop hư ngay trước hạn nộp bài
5|họp online quên tắt mic, cả nhóm nghe tui hát
7|con mèo hàng xóm qua nhà tui ngủ cả ngày
3|nghỉ việc rồi. chưa dám nói với mẹ.
9|bạn thân 5 năm mới gặp lại, cười đau cả bụng haha
6|đi bộ về nhà, gió mát
4|nhớ nhà quá mà vé tết mắc
10|đậu bằng lái sau 4 lần thi!!!
5|thang máy hư, leo 12 tầng, tới nơi quên chìa khoá
8|má gửi cho thùng đồ ăn, mở ra toàn món mình thích
2|sếp nhắn "em rảnh không" lúc 10 giờ đêm
7|chụp hình thẻ lần đầu thấy mình đẹp
6|ăn bún đậu một mình cũng vui
3|bị bệnh mà không ai hỏi, trừ app đặt đồ ăn
9|được trả nợ sau 2 năm, xỉu
5|giặt đồ quên bỏ tờ 200k ra. tiền sạch thiệt.
8|hàng xóm hết hát karaoke rồi
4|trễ xe buýt đúng 3 giây
7|em trai 6 tuổi viết thư nói thương tui
1|mất ví, mất luôn tấm hình cũ của ông
10|em bé nhà chị tui chào đời rồi
6|trời lạnh, ăn khoai nướng
5|tóc cắt hư, thôi đội nón một tháng
3|đi khám, bác sĩ nói phải mổ. hơi sợ.
8|được khen "nhìn trẻ" kkk
7|trồng cây 3 tháng, nay ra nụ đầu tiên
2|deadline dí, cơm chưa ăn
9|leo núi xong rồi, chân không còn là của tui
6|xem lại phim cũ, vẫn khóc đoạn đó
4|điện thoại rớt xuống nước lần 2
8|quán quen làm sinh nhật cho tui
5|không có gì để kể, vậy cũng tốt
7|ông ngoại học được cách gọi video
3|cãi nhau với mẹ rồi cả hai ngồi ăn trái cây
9|được nghỉ sớm, về ngủ
6|đi chợ trả giá thành công 2 ngàn, quê quá
10|ba xuất viện rồi, cả nhà ăn lẩu
4|sáng ra thấy xe bị xì lốp
8|gửi nhầm meme cho thầy, thầy gửi lại cái hay hơn
5|một ngày dài`.split('\n').map(l => [+l.split('|')[0], l.slice(l.indexOf('|') + 1)]);
const t0 = new Date(Date.now() + 7 * 3600e3), dk = n => new Date(t0 - n * 864e5).toISOString().slice(0, 10), SC = [7,4,8,6,3,9,5,7,6,8,2,7,5,9,6,4,8,7,3,6];
const st = { week: k => { const d = new Date(k + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() - (d.getUTCDay() + 6) % 7); return d.toISOString().slice(0, 10); }, month: k => k.slice(0, 8) + '01', quarter: k => k.slice(0, 5) + String(Math.floor((+k.slice(5, 7) - 1) / 3) * 3 + 1).padStart(2, '0') + '-01', year: k => k.slice(0, 5) + '01-01' };
const DD = SC.map((s, i) => ({ day: dk(i + 1), votes: 30 + i * 7 % 23, score: s, avg: s + (i % 7 - 3) / 10 }));
const V = POOL.map(([score, reason], i) => ({ id: i + 1, day: dk(i % 20 + 1), score, reason }));
let P = [];
// weekly comment of a ranked day: longest clean one whose score is close to the day's
for (const d of DD) { const v = V.filter(x => x.day === d.day && !/\d[\d .]{7,}\d/.test(x.reason)).sort((a, b) => Math.abs(a.score - d.score) - Math.abs(b.score - d.score) || b.reason.length - a.reason.length)[0]; if (v) P.push({ ...v, period: 'week', start: st.week(d.day), slot: 'day', auto: true }); }
const API = { day_scores: () => DD, admin_today: () => [{ day: dk(0), votes: 5, reasons: [{ score: 8, reason: 'hôm nay chưa hết ngày mà vui rồi' }, { score: 4, reason: 'họp 3 tiếng để chốt lịch họp' }] }], admin_picks: () => P,
 admin_find: a => { const L = V.filter(v => st[a.p_period](v.day) === a.p_start && (!a.p_day || v.day === a.p_day) && v.score >= a.p_lo && v.score <= a.p_hi && v.reason.toLowerCase().includes(a.p_q.toLowerCase())), f = a.p_first && a.p_first.slice(1, -1).replace(/\\[mM]/g, '').split('|').map(w => w.replace(/\\/g, '')), h = v => !!f && f.some(w => (' ' + v.reason.toLowerCase().replace(/[.,!]/g, ' ') + ' ').includes(/^[\p{L}\s]+$/u.test(w) ? ' ' + w + ' ' : w)); return L.sort((x, y) => h(y) - h(x) || (x.day < y.day ? 1 : x.day > y.day ? -1 : x.id - y.id)).slice(a.p_skip, a.p_skip + 50).map(v => ({ ...v, total: L.length })); },
 admin_set: a => { const v = V.find(x => x.id === a.p_id), same = x => x.period === a.p_period && x.start === a.p_start && x.slot === a.p_slot; P = P.filter(x => x.auto ? a.p_on || !(same(x) && x.id === a.p_id) : !(same(x) && (x.id === a.p_id || a.p_on && a.p_slot === 'day' && x.day === v.day))); const n = { ...v, period: a.p_period, start: a.p_start, slot: a.p_slot, auto: false }, i = P.findIndex(x => same(x) && !x.auto && x.id === a.p_replace); if (a.p_on) i < 0 ? P.push(n) : P[i] = n; return null; } };
window.fetch = async (u, o) => ({ ok: true, status: 200, json: async () => JSON.parse(JSON.stringify(API[u.split('/').pop().split('?')[0]](JSON.parse(o.body)) ?? null)) });
}'''
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('const DB = null; // filled in by mkadmin.py',fake)
r("try { ses = JSON.parse(localStorage.getItem(SKEY)); } catch {}","ses = { a: 'demo', r: 'demo' };")
r('rateyourdays · quản trị</span>','rateyourdays · quản trị (bản mẫu, câu bịa)</span>')
r('<button id="out" type="button" hidden>','<button id="out" type="button" style="display:none" hidden>')
open(sys.argv[1],'w').write(s)
