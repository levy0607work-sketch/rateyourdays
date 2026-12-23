# rateyourdays

Rate your day from 1 to 10. Cute pixel site, one shared day on GMT+7 (votes open 03:00-23:45).

- `public/` = the live website (one `index.html` with English + Vietnamese, plus icons). Vercel serves this folder.
- `src/index.en.html` = the English source. The Vietnamese part is made from it by `src/build/vi.py`, then both are merged by `compose.py`.
- `src/loi-nhan.md` = saved messages for the future "daily message" feature.

Votes are stored only in each visitor's browser for now (shared storage with Supabase comes later).
