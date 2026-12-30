# CHAOS sections refactor — plan (Dec 20, 2026)

Direction from François (Dec 20, 2026): the series stays **one long flat list of videos to view one by one**, but the build and the records should be organised into **sections (chapters)**. Each section groups episodes and carries **its own sub-index**, which makes reshuffling episodes around cheap. Sections are also how viewers browse: **one playlist per section**, alongside the existing master series playlist. The Facebook Page table-of-contents post (post_id 122098215237566745) must reflect the same structure.

Status: PLAN ONLY. Nothing here is built yet.

**Decisions taken by François, Dec 20, 2026:**
- **A — CICP goes to the Codecs section** ("A go to codec").
- **B — True codec episodes commissioned** (see §1b for the list; series grows to 40 episodes).
- **C — Numberless folder names approved** ("C sounds good") — Option 2 in §3.
- **Index:** episode numbers were "awesome to talk about an episode" with — numbers stay as the conversational reference, always resolved through the maintained index (series map + dashboard + TOC post). They just stop being stored in folder names.

## 1. Proposed section mapping (post-insertion numbering, 31 episodes)

Sections partition the flat list into contiguous groups — grouping alone never reorders viewing order; only a deliberate reshuffle does.

| Section | Episodes |
|---|---|
| 1 · Color Fundamentals | 1 Intro · 2 Color Model · 3 HSV · 4 LMS, Pantones, LUV, XYZ · 5 Color Space · 6 Dynamic Range |
| 2 · SDR | 7 SDR · 8 sRGB Texture · 9 LUT · 10 BT Standards · 11 Y′CbCr · 12 Y′CbCr Matrix · 13 Y′CbCr Texture |
| 3 · HDR | 14 DCI-P3 · 15 HDR · 16 PQ · 17 HLG · 18 HDR10 and HDR10+ · 19 Dolby Vision |
| 4 · Image and Video Codecs | 20 Swapchain Colorspace · 21 HDR Color Data · 22 RGBM · 23 BC6H · (30 H.273 / CICP — see decision A) |
| 5 · Light, Optics and Perception | 24 Light and Perception · 25 Optic and Lenses |
| 6 · Displays and Projectors | 26 Display Fundamentals · 27 Projectors Technology · 28 Screens Technology |
| 7 · Paint | 29 How Does Paint Work? |
| Finale | 31 What Is a Rainbow? |

Edge calls baked into this draft (all reversible, all François's to move):
- **Ep6 Dynamic Range** closes Fundamentals — it is the hinge both SDR and HDR hang from.
- **Ep10 BT Standards** sits mid-SDR as the bridge into the Y′CbCr trilogy.
- **Ep14 DCI-P3** heads HDR (wide gamut is the HDR on-ramp).
- **Ep20 Swapchain** sits in Codecs by association (it is presentation, not a codec — the odd one out in any grouping).
- **Ep31 Rainbow** is a finale/coda outside the sections, not inside Light/Optics.

## 1b. The Codecs section as commissioned (Dec 20, 2026)

François's list, in his order. The section sits after the HDR section; BC6H keeps its home in HDR and is **cross-listed** in the Codecs playlist (dual membership is a playlist property — numbering/section home unchanged).

| Flat no. | Episode | Status |
|---|---|---|
| 24 | Image Codec Fundamentals | NEW — to draft |
| 25 | TGA / JPEG / PNG | NEW — to draft |
| 26 | Hardware Image Codecs (DXT / ASTC) | NEW — to draft |
| 27 | BC7 | NEW — to draft |
| 28 | Video Codec Fundamentals | NEW — to draft |
| 29 | H.264 | NEW — to draft |
| 30 | H.265 | NEW — to draft |
| 31 | VP9 (and Family) | NEW — to draft |
| 32 | AV1 | NEW — to draft |
| 33 | H.273 / CICP | exists (produced) — moves here per Decision A |

Surrounding flat order with the section in place (40 episodes total): 1–6 Fundamentals · 7–13 SDR · 14–19 HDR (through Dolby Vision) · 20 Swapchain · 21 HDR Color Data · 22 RGBM · 23 BC6H (cross-listed in both the HDR and Codecs playlists) · 24–33 Codecs as above · 34 Light and Perception · 35 Optic and Lenses · 36 Display Fundamentals · 37 Projectors · 38 Screens · 39 Paint · 40 Rainbow. (Where the HDR/Codecs section boundary falls across 20–23 is a sub-index detail to settle in the pass; the flat order is unaffected.)

Open micro-placement: Ep20 Swapchain — proposed as the bridge into the codecs block (presentation hands the image to the codecs); alternative is tail of HDR. François has not ruled; default to bridge unless he says otherwise.

## 2. The sections index (single source of truth)

- `series-episode-map.md` becomes section-structured: one block per section, episodes listed in order under it, each with its derived flat number shown for reading.
- A machine-readable mirror (working name `files/build-tools/sections.json`): an ordered list of sections, each `{ name, slug, episodes: [slug, …] }` with **numberless episode slugs**. Flat episode number = position in the concatenation of all sections. This is the file a reshuffle edits.
- `build_all.py`, `clean_all.py`, and `gen_dashboard.py` derive their CANONICAL order from `sections.json` instead of hard-coding the list. The dashboard renders sections with sub-indexes (1.1, 1.2, … alongside the flat number).
- Intro-card hues already derive from the flat number (golden angle), so they follow automatically when numbers are re-derived.

## 3. Folder names — the one structural choice

Today slugs carry numbers (`ep21-rgbm`), so every reshuffle renames folders on the VM, the Mac, and GitHub (Dec 19 renumber + Dec 20 Mac rename repair are the recent cost).

- **Option 1 — keep numbered folders.** The renumber pass becomes a scripted, index-driven operation (read sections.json, compute renames, apply on VM + Mac + GitHub, regenerate cards, rebuild shifted episodes). Cheaper than by hand, still a real operation per reshuffle.
- **Option 2 — numberless folders** (`episodes/rgbm/`). A reshuffle then renames *nothing*: only the index, cards/hues, and the Previous/Next chains change. One-time migration cost: rename all 29 folders on VM + Mac + GitHub, update every script that parses a number out of a folder name, the sync cron patterns, and staging folders. This is the option that actually makes reshuffling cheap forever.

Recommendation: Option 2, done once, as part of this refactor.

## 4. Playlists

- One YouTube playlist per section, titled with the section name (e.g. "Color Fundamentals — Color, Hues, And Other Sorcery"), populated in section order as episodes publish.
- The existing series playlist `PLWO5bX6m1JgA` remains the flat master list, appended in flat order as today.
- Section playlists are created/populated at publish time per episode (needs the Chrome extension path, like staging). Until an episode is public it simply isn't in its section playlist yet.

## 5. Facebook TOC post

- The TOC post is rewritten with section headings; under each, that section's episodes with durations and links (Reel link once launched on the feed, YouTube link before that, "coming soon" until published) — same swap-at-launch rule as today.
- Its current text is stale twice over (pre-renumber order, Ep20 at the old 5:18 duration), so the rewrite folds into this same pass — the post gets renumbered once, into the final structure.
- Draft text: `files/publishing/toc-post-sections-draft-2026-12-20.md`.
- The edit itself goes through the website as the Page (connector edit caps at 1,024 chars; the post is ~3,700), so it waits for the Chrome extension, bundled with re-staging.

## 6. Manuscript

- The book's chapters mirror the same sections (the Google Doc tabs get grouped/renamed to match when François approves the mapping). No Doc edits without his approval, as always.

## 7. Sequencing

1. Mac full-series build (running Dec 20, 2026) finishes — do not churn VM build inputs meanwhile (the sync cron would push them mid-build).
2. Ep21 HDR Color Data production completes on the VM; François reviews it (his stated gate for extra-episode questions).
3. François settles Decisions A–C.
4. One combined pass: build the sections index, (Option 2: migrate folder names), insert Ep21 at its derived number, re-derive all numbers from Ep21 on, regenerate cards/assets, spoken cross-reference audit, VM rebuilds of shifted episodes, records (series map, Context.md, release calendar, publishing checklist), GitHub push, Mac folder sync.
5. When Chrome is reachable: create section playlists, re-stage the staged set in the new order, rewrite the TOC post.

## 8. What a reshuffle looks like after this refactor

Edit `sections.json` (move a slug), run the renumber pass (cards + chains + records + rebuilds of affected episodes), done. Under Option 2, no folder on any machine changes name.
