# owner page demo with invented comments. usage: mkadmindemo.py out.html
import sys, os
d=os.path.dirname(os.path.abspath(__file__)); s=open(d+'/admin/index.html').read()
fake=r'''const DB = { url: '', key: '' };
{ // demo: a pretend server, nothing is sent or saved
const POOL = [[3,'đi phỏng vấn, tự tin bắt tay sếp. hoá ra là anh giao nước.'],[7,'nhắn "dạ em yêu anh" vào nhóm công ty. sếp thả tim.'],[6,'tập gym được 10 phút thì cúp điện. ông trời cũng thương tui.'],[5,'dọn phòng thấy cái áo len ngoại đan. mặc thử thì chật rồi mà không nỡ cất.'],[4,'chia tay sau 4 năm. tối về vẫn quen tay mua 2 ly trà sữa.'],[7,'mẹ gọi hỏi ăn cơm chưa, tui nói rồi. thật ra chưa.'],[9,'được tăng lương =)) đủ mua thêm 1 ly cà phê mỗi ngày'],[8,'trúng vé số 100k, khao cả phòng 300k'],[2,'thi rớt lần 3. bác giữ xe chúc năm sau gặp lại.'],[10,'con chó nhà tui biết bắt tay rồi!!!'],[3,'nằm viện một mình, cô giường bên chia cho nửa trái cam.'],[6,'bình thường'],[5,'mưa, kẹt xe, ướt hết giày'],[8,'ngủ trưa 3 tiếng, dậy tưởng mai rồi'],[1,'hôm nay là giỗ ba. nhớ ba.'],[7,'nấu ăn lần đầu không cháy, chỉ hơi đen'],[4,'liên hệ 0900 000 000 để vay tiền nhanh'],[9,'crush hỏi mượn cây bút. tui đưa luôn cả hộp.']];
const t0 = new Date(Date.now() + 7 * 3600e3), dk = n => new Date(t0 - n * 864e5).toISOString().slice(0, 10), SC = [7,4,8,6,3,9,5,7,6,8,2,7];
const V = SC.flatMap((_, i) => Array.from({ length: 7 }, (_, j) => { const [score, reason] = POOL[(i * 7 + j) % POOL.length]; return { id: i * 10 + j + 1, day: dk(i + 1), score, reason }; }));
let P = {}, S = []; const w = k => { const d = new Date(k + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() - (d.getUTCDay() + 6) % 7); return +d; };
for (const [id, kind] of [[2,'fun'],[4,'hug'],[13,'fun']]) { const v = V.find(x => x.id === id); if (v) S.push({ ...v, kind, tops: [] }); }
const API = { admin_days: () => SC.map((s, i) => ({ day: dk(i + 1), votes: 30 + i * 7 % 23, score: s, reasons: 7, picked: (P[dk(i + 1)] || []).length })).reverse(),
 admin_today: () => [{ day: dk(0), votes: 5, reasons: [{ score: 8, reason: 'hôm nay chưa hết ngày mà vui rồi' }, { score: 4, reason: 'họp 3 tiếng để chốt lịch họp' }] }],
 admin_reasons: a => V.filter(v => v.day === a.p_day).map(v => ({ ...v, picked: (P[a.p_day] || []).includes(v.id) })), admin_pick: a => (P[a.p_day] = a.p_ids).length,
 admin_stories: () => S.slice().sort((a, b) => a.day < b.day ? 1 : -1), admin_story: a => { S = S.filter(x => x.id !== a.p_id); if (a.p_kind) S.push({ ...V.find(v => v.id === a.p_id), kind: a.p_kind, tops: [] }); return null; },
 admin_story_top: a => { const x = S.find(y => y.id === a.p_id); x.tops = x.tops.filter(t => t !== a.p_period); if (a.p_on) x.tops = [...x.tops, a.p_period]; return null; } };
window.fetch = async (u, o) => ({ ok: true, status: 200, json: async () => JSON.parse(JSON.stringify(API[u.split('/').pop()](JSON.parse(o.body)) ?? null)) });
}'''
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('const DB = null; // filled in by mkadmin.py',fake)
r("try { ses = JSON.parse(localStorage.getItem(SKEY)); } catch {}","ses = { a: 'demo', r: 'demo' };")
r('rateyourdays · quản trị','rateyourdays · quản trị (bản mẫu, bình luận bịa)')
r('id="out" type="button" hidden>','id="out" type="button" style="display:none" hidden>')
open(sys.argv[1],'w').write(s)
