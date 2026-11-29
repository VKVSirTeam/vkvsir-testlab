# YouTube update progress (Automobile Engineering series)

## Uniform format (use for every video)
- **Title:** `{Search phrase} in Hindi | Automobile Lec N | VKV Sir`, max 100 characters.
- **Description, line 1:** what shows in share previews and before "...more". A one-line hook, then `Free test, notes & PDFs 👉 https://test.vkvsir.com/p/ae/{unit}`.
  Never send people to vkvsir.com for PDFs. Notes and PDFs live on test.vkvsir.com.
- **Description, rest:**
  - 📘 what the lecture covers
  - 🧠 testing-effect line
  - 🎯 who it's for
  - ⏮ / ⏭ previous and next links
  - the short course list
  - the brand block: Vinod Kumar Verma, ECA/GECA, BTU, RTU, Technical Education Rajasthan; test.vkvsir.com, www.vkvsir.com and the subscribe link
- **Tags:** 500 characters max in total.
- **Unit links:**
  - Lec 1 → /p/ae
  - Lec 2–9 → /p/ae/2
  - Lec 10–12 → /p/ae/3
  - Lec 13–17 → /p/ae/4
  - Lec 18–28 → /p/ae/5
  - Lec 29–34 → /p/ae/6
  - Lec 35–37 → /p/ae/7

## Status (29 Nov 2026)
The whole Automobile Engineering series (all 41 videos, Lec 1 to 37B) is in the uniform format.
- 18 lectures were updated through vidIQ.
- 23 were updated with the free YouTube API: `python youtube/yt.py update youtube/ae_batch3.json` (descriptions are built by `youtube/gen_ae.py`).

Still in the older style: Carpentry Tools and Seasoning of Timber. Their test link is on line 2, not line 1.
Next: the other playlists (Workshop/MPWS, Hybrid & Electric Vehicles, others). List them with `python youtube/yt.py list`.

## Workshop / Manufacturing (29 Nov 2026): done
15 videos via `gen_ws.py` → `ws_batch.json`. Each one links its matching first-year lab unit (/p/lws/N) or /p/mp/3 for welding theory.

## Still to do, in order
2. Machine drawing / AutoCAD / orthographic, Product Design & Launching lectures, seminars, projects, creativity/interview talks
3. Skip personal and family videos (dance, birthdays, VID_ files and the like). Skip the college-fee and admission videos unless the owner asks.

## After all teaching videos are done: ask the owner
"Shall we add test questions built from each video's content?" (Verify each one against the fundamentals before adding it.)

## 29 Nov 2026 (later)
- New study-tip line (simple English, no research citation): "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
- Audience lines are now open-ended ("…students of any university … and similar exams in India and abroad"). Titles no longer name specific universities. RTU/BTU stay in the tags and the keyword block only.
- `patch_lines.py` applied both changes to the 56 published Automobile and Workshop videos.
- Hybrid & Electric Vehicles (17 lectures + the EV career video) done via `gen_hev.py`. Each keeps its original write-up and links to /p/ae/9.
- HEV Lec 12–20 have generic titles because their content isn't described anywhere. Ask the owner for the topics, or read their auto-captions to name them.

## Layout pass (29 Nov 2026)
`fix_layout.py` removes the ⏮/⏭ line and marks the current video in the series list with ▶ … 👈 you are here. It also adds the series' playlist link to the series header and a "📺 More free courses" block (the other playlists) above the brand block.
- Automobile (41 videos): done.
- Workshop (15) and HEV (18): pending. The daily API quota ran out after the caption downloads (about 200 units each).
  Resume after the quota reset (midnight Pacific time, about 1:30 pm IST): `python youtube/fix_layout.py ws` then `python youtube/fix_layout.py hev`
Then the next groups: Machine Drawing (10), AutoCAD (4), Product Development & Launching (19), Projects/Seminars (16), Creativity (5).

- 2026-11-29: layout fix applied to Workshop (15) + HEV (18). Machine Drawing & AutoCAD (11) done via gen_md.py + fix_layout.py md. Next: Product Development & Launching (19), Projects/Seminars (16), Creativity (5).
- 2026-11-29: Product Development (19) and Projects & Seminars (13) done. Creativity playlist: interview talk covered in ps; rest are personal/third-party (skipped). ALL teaching videos finished.
