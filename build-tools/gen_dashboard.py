#!/usr/bin/env python3
"""Generate dashboard.html — live production status for the Color Science series.

Scans files/episodes/, derives each episode's stage from the files on disk,
and writes a single self-contained HTML page (auto-refreshes every 60s when open).
Run after any milestone, or on a timer. Output: files/dashboard.html
"""
import html
import json
import os
import subprocess
import time

BASE = os.path.expanduser("~/workspace/goals/color-science-book-for-computer-graphics/files")
EPS = os.path.join(BASE, "episodes")
OUT = os.path.join(BASE, "dashboard.html")

TITLES = {
    "intro": "Colors are complicated",
    "whats-a-color-model": "What is a Color Model?",
    "hsv": "Color Models: HSV",
    "lms-pantone-xyz": "LMS, Pantones, LUV, XYZ",
    "color-space": "What is a Color Space?",
    "dynamic-range": "What is Dynamic Range?",
    "sdr": "SDR",
    "srgb-texture": "What is an sRGB texture?",
    "lut": "What is a LUT?",
    "bt-standards": "ITU BT Standards",
    "ycbcr": "What is YCbCr?",
    "ycbcr-matrix": "What is YCbCr matrix?",
    "ycbcr-texture": "What is a YCbCr texture?",
    "dci-p3": "DCI-P3",
    "hdr": "HDR",
    "swapchain-colorspace": "VK_EXT_swapchain_colorspace",
    "hdr-color-data": "What is HDR Color Data?",
    "pq": "What is PQ?",
    "hlog": "What is HLOG?",
    "dolby-vision": "What is Dolby Vision?",
    "rgbm": "What is RGBM?",
    "bc6h": "What is BC6H?",
    "light-perception": "What is Light and Perception?",
    "optics-lenses": "What is Optic and Lenses?",
    "display-fundamentals": "Display Fundamentals",
    "projectors": "Projectors",
    "screens": "Screens",
    "paint": "Paint",
    "h273-cicp": "H.273 / CICP",
    "rainbow": "What is a rainbow?",
}

# Canonical series order + public episode numbers (owner reorder,
# Nov 28, 2026: old 13-16 moved to positions 7-10, old 7-12 shifted
# to 11-16; Dec 1, 2026: Ep7 split -- its beats 5-6 became the new
# Episode 8, srgb-texture, and old 8-17 shifted to 9-18).
# Folder slugs keep their original numbers -- the slug is identity,
# the position here is the episode's public number, so the
# dashboard's Ep column and row order come from this map, NOT from
# the slug prefix.
# Dec 3, 2026 (owner): BT Standards moves to Episode 9 (right after
# the sRGB texture episode); YCbCr becomes Episode 10 and the
# YCbCr texture episode becomes Episode 11. Six new HDR-arc
# episodes (14-19: swapchain colour space, PQ, HLOG, Dolby Vision,
# RGBM, BC6H) were added as script drafts, and the single rename
# pass renamed the folders to this FINAL 25-episode order, so slug
# prefixes and public numbers agree again. Episodes 14-19 have no
# folders yet; they are listed so their numbers are reserved.
# Ep26 (ep26-h273-cicp, H.273 / CICP) was added later on Dec 3, 2026:
# Ep9's former beat 6, moved out to shorten Ep9; planned, no folder.
# LUT INSERTION (owner, Dec 3, 2026, later still): a NEW Episode 9,
# "What is a LUT?" (lut, script draft only, no folder yet), was
# inserted after the sRGB texture episode; everything from the old
# Episode 9 on shifted +1 and the produced folders were renamed to
# match, so H.273/CICP is now Episode 27 (ep27-h273-cicp) and the
# series is 27 episodes.
# EP11 SPLIT + RAINBOW (owner, Dec 4, 2026): the Y'CbCr episode
# split into Episodes 11 (What is YCbCr?) and 12 (What is YCbCr
# matrix?, ycbcr-matrix); texture -> 13, everything after +1;
# Episode 29 "What is a rainbow?" appended as the finale. 29 episodes.
# HDR10/HDR10+ INSERTION (owner, Dec 6, 2026): a NEW Episode 18,
# "What is HDR10 and HDR10+?" (hdr10-hdr10plus), inserted BEFORE
# Dolby Vision; Dolby Vision -> 19, swapchain -> 20, everything
# after +1, rainbow -> 30. The series is now 30 episodes.
# FOLDER RENAME (owner, Dec 6, 2026): the 11 produced folders whose
# slugs still carried pre-renumber numbers were renamed to match
# their episode numbers (ep17-pq -> pq, ep18-hlog -> hlog,
# ep16-swapchain-colorspace -> swapchain-colorspace, and so on
# through ep27-paint -> paint); the reserved finales became
# h273-cicp / rainbow. Slug prefixes and public numbers
# now agree, superseding the Nov 28 note above.
# CICP MOVES (owner): H.273/CICP moved up to Episode 21 on Dec 8,
# 2026, then back to Episode 29 on Dec 19, 2026 (folders renamed
# both times). This ORDER/TITLES data was never updated for the
# Dec 8 move, so it already carried the restored Dec 19 order;
# folder slugs and this list agree again as of the Dec 19 rename.
# ORDER / EPNUM / SECTIONS are DERIVED from build-tools/sections.json
# (sections refactor, Dec 20, 2026) -- the single source of truth.
# Flat episode number = position in the concatenated sections (+
# finale); SUBIDX is the per-section sub-index ("4.3"). Folder slugs
# are numberless; the historical comment block above records how the
# order evolved before the refactor.
def _load_sections():
    with open(os.path.join(BASE, "build-tools", "sections.json")) as f:
        return json.load(f)


_SECTIONS_DATA = _load_sections()
SECTIONS = [(sec["name"], [e["slug"] for e in sec["episodes"]])
            for sec in _SECTIONS_DATA["sections"]]
ORDER = [s for _name, slugs in SECTIONS for s in slugs]
if _SECTIONS_DATA.get("finale"):
    ORDER.append(_SECTIONS_DATA["finale"]["slug"])
EPNUM = {slug: i + 1 for i, slug in enumerate(ORDER)}
SUBIDX = {}
for _i, (_name, _slugs) in enumerate(SECTIONS, 1):
    for _j, _s in enumerate(_slugs, 1):
        SUBIDX[_s] = f"{_i}.{_j}"
if _SECTIONS_DATA.get("finale"):
    SUBIDX[_SECTIONS_DATA["finale"]["slug"]] = "Finale"

# Notes on the PREVIOUS (Helio-narrated) versions, delivered Nov 25–26, 2026.
# The episode table now tracks the CURRENT pass (Rueful Umbrella re-voice +
# CHAOS branding); these notes are history, not current status.
NOTES = {
    "intro": ("", "Helio version: retrofit verified (headers + on-screen text, durations unchanged). On the Mac, its landscape finals are .part-aa/.part-ab pairs; the plain .mp4 names there are the pre-retrofit versions."),
    "whats-a-color-model": ("", "Helio version: retrofit complete + clip-order defect fixed by renumbering; frame-checked on the assembled files."),
    "hsv": ("", "Helio version: visual rework complete (animated HSV cylinder, headers, portrait titles). QA pass."),
    "lms-pantone-xyz": ("", "Helio version: rework complete (real animation, missing second halves depicted). QA pass."),
    "color-space": ("", "Helio version: QA accuracy fix in (Adobe RGB green primary 0.21, 0.71)."),
    "dynamic-range": ("", "Helio version: QA fixes in (stops/squeeze visuals, header chips offset)."),
}

# Episodes whose NEW (Umbrella + CHAOS) versions have been verified AND synced
# to the Mac AND presented in chat. Updated by hand as deliveries land.
NEW_DELIVERED = set()

from datetime import datetime, timezone

# Epoch (UTC) when the CHAOS rebrand production started (Nov 26, 2026 ~04:00 EST).
REBRAND_EPOCH = datetime(2026, 11, 26, 9, 0, tzinfo=timezone.utc).timestamp()
# Epoch (UTC) when the series re-voice started (Nov 26, 2026 ~04:36 EST).
REVOICE_EPOCH = datetime(2026, 11, 26, 9, 36, tzinfo=timezone.utc).timestamp()


def work_rows():
    rows = []
    # --- Ep1 voice audition (British narrator) ---
    ep1 = os.path.join(EPS, "intro")
    n_audio = len([f for f in listdir_safe(os.path.join(ep1, "audio-british"))
                   if f.endswith(".mp3")])
    ob = listdir_safe(os.path.join(ep1, "out-british"))
    outs = [f for f in ob if f.endswith(".mp4")]
    joined = [f for f in outs if "with-intro-outro" in f]
    srt = [f for f in ob if f.endswith(".srt")]
    if joined:
        stage, cls = "BUILT — VERIFYING / SYNCING", "work"
    elif outs:
        stage, cls = "RENDERING", "work"
    elif n_audio:
        stage, cls = "RECORDING NARRATION", "work"
    else:
        stage, cls = "QUEUED", "prep"
    lm = latest_mtime(os.path.join(ep1, "out-british")) or latest_mtime(ep1)
    age = f"{int((time.time() - lm) / 60)}m ago" if lm else "—"
    rows.append(("Ep1 voice audition — British narrator (new voice)", stage, cls,
                 f"narration {n_audio}/8 · renders {len(outs)} · joined {len(joined)}/2 · EN subtitles {'yes' if srt else 'pending'}",
                 age))
    # --- CHAOS rebrand ---
    sting = os.path.join(BASE, "episode", "series-intro-sting.mp4")
    sting_new = os.path.exists(sting) and os.path.getmtime(sting) > REBRAND_EPOCH
    done_eps = 0
    for slug in TITLES:
        tc = os.path.join(EPS, slug, "title-landscape.mp4")
        if os.path.exists(tc) and os.path.getmtime(tc) > REBRAND_EPOCH:
            done_eps += 1
    if done_eps >= 18 and sting_new:
        stage, cls = "REBRANDED — VERIFYING / SYNCING", "work"
    elif done_eps or sting_new:
        stage, cls = "REBRANDING", "work"
    else:
        stage, cls = "QUEUED", "prep"
    rows.append(("Multi-language dubs (fr/es/it/pt/zh) — POST STAGE, after English is vetted",
                 "POST — QUEUED", "prep",
                 "single file, multiple audio tracks · English = default · Punjabi subtitles only",
                 ""))
    n_umb = 0
    for slug in TITLES:
        d = os.path.join(EPS, slug, "audio-umbrella")
        n_u = len([f for f in listdir_safe(d) if f.endswith(".mp3")])
        n_a = len([f for f in listdir_safe(os.path.join(EPS, slug, "audio"))
                   if f.endswith(".mp3")])
        if n_u and n_a and n_u >= n_a:
            n_umb += 1
    rows.append(("Series re-voice — Rueful Umbrella narrator (18 episodes)",
                 "RE-VOICING" if n_umb < 18 else "REBUILT — VERIFYING / SYNCING", "work",
                 f"narration fully recorded {n_umb}/18 episodes · subtitles re-timed per episode · CHAOS joins",
                 ""))
    rows.append(("CHAOS rebrand — sting, outro, title cards (18 episodes)", stage, cls,
                 f"sting {'new' if sting_new else 'pending'} · episodes rebranded {done_eps}/18",
                 ""))
    return "\n".join(
        f'<tr class="{c}"><td class="title">{html.escape(t)}</td>'
        f'<td><span class="stage {c}">{s}</span></td>'
        f'<td class="chips">{html.escape(p)}</td><td class="age">{a}</td></tr>'
        for t, s, c, p, a in rows)


def dur(path):
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", path],
            capture_output=True, text=True, timeout=20)
        return float(r.stdout.strip())
    except Exception:
        return None


def fmt_d(s):
    if s is None:
        return "?"
    return f"{int(s // 60)}:{int(s % 60):02d}"


def latest_mtime(folder):
    latest = 0
    for root, _dirs, files in os.walk(folder):
        for f in files:
            try:
                latest = max(latest, os.path.getmtime(os.path.join(root, f)))
            except OSError:
                pass
    return latest


def count(folder, ext):
    p = os.path.join(folder, ext[0]) if False else folder
    return 0


def listdir_safe(path):
    try:
        return os.listdir(path)
    except OSError:
        return []


def episode_row(slug, folder):
    def has(name):
        return os.path.exists(os.path.join(folder, name))

    def n(sub, suffix):
        return len([f for f in listdir_safe(os.path.join(folder, sub))
                    if f.endswith(suffix)])

    outs = sorted(f for f in listdir_safe(os.path.join(folder, "out"))
                  if f.endswith(".mp4"))
    clips = n("clips", ".mp4")
    audio = n("audio", ".mp3")
    umb = n("audio-umbrella", ".mp3")
    lm = latest_mtime(folder)
    age_min = (time.time() - lm) / 60 if lm else 99999
    active = age_min < 12

    # CURRENT PASS: Rueful Umbrella re-voice + CHAOS branding. An episode only
    # counts as progressed when its files postdate the re-voice start; the old
    # Helio renders still sitting in out/ do NOT count.
    def n_new(sub, suffix):
        d = os.path.join(folder, sub)
        return len([f for f in listdir_safe(d)
                    if f.endswith(suffix)
                    and os.path.getmtime(os.path.join(d, f)) > REVOICE_EPOCH])

    new_outs = n_new("out", ".mp4")
    new_subs = n_new("subtitles", ".srt")
    rebuilt = new_outs >= 6
    subs_done = new_subs >= 7
    # Ep1's Helio audio/ keeps the unsplit beat2.mp3 alongside the beat2a/2b
    # split the build actually uses, so its effective segment count is 8, not 9.
    expected = 8 if slug == "intro" else audio
    narr_done = umb > 0 and expected > 0 and umb >= expected

    if slug in NEW_DELIVERED:
        stage, cls = "RE-VOICED ✓ DELIVERED", "done"
    elif rebuilt and subs_done:
        stage, cls = "RE-VOICED — REBUILT, AWAITING DELIVERY", "work"
    elif rebuilt:
        stage, cls = "RE-VOICED — REBUILT, SUBTITLES PENDING", "work"
    elif new_outs:
        stage, cls = "REBUILDING WITH NEW VOICE", "work"
    elif narr_done:
        stage, cls = "NARRATION RE-RECORDED — REBUILD QUEUED", "work"
    elif umb:
        stage, cls = "RE-RECORDING NARRATION", "work"
    else:
        stage, cls = "QUEUED FOR RE-VOICE", "prep"

    main_d = None
    for o in outs:
        if "with-intro-outro" in o and "landscape" in o:
            main_d = dur(os.path.join(folder, "out", o))
    chips = []
    chips.append(("source", has("source.md") or has("script.md")))
    chips.append((f"clips {clips}", clips > 0))
    chips.append((f"umbrella {umb}/{audio}", narr_done))
    chips.append((f"renders new {new_outs}/6", rebuilt))
    chips.append((f"subtitles new {new_subs}/7", subs_done))
    chip_html = " ".join(
        f'<span class="chip {"on" if ok else "off"}">{html.escape(c)}</span>'
        for c, ok in chips)
    note = NOTES.get(slug, ("", ""))[1]
    return f"""<tr class="{cls}">
<td class="ep">EP{EPNUM.get(slug, "?")} · {SUBIDX.get(slug, "")}</td>
<td class="title">{html.escape(TITLES.get(slug, slug))}<div class="note">{html.escape(note)}</div></td>
<td><span class="stage {cls}">{stage}</span></td>
<td class="chips">{chip_html}</td>
<td class="dur">{fmt_d(main_d) if main_d else '—'}</td>
<td class="age">{('active now' if active else (f'{int(age_min)}m ago' if lm else '—'))}</td>
</tr>"""


def main():
    on_disk = [d for d in listdir_safe(EPS)
               if os.path.isdir(os.path.join(EPS, d))]
    slugs = [s for s in ORDER if s in on_disk]
    slugs += sorted(d for d in on_disk if d not in EPNUM)
    groups = []
    for name, sec_slugs in SECTIONS:
        body = [episode_row(s, os.path.join(EPS, s))
                for s in sec_slugs if s in on_disk]
        planned = [f"EP{EPNUM[s]} {TITLES.get(s, s)} (planned)"
                   for s in sec_slugs if s not in on_disk]
        if planned:
            body.append(
                '<tr class="prep"><td></td><td class="title">'
                + html.escape(" · ".join(planned))
                + '</td><td colspan="4"></td></tr>')
        if body:
            groups.append(
                f'<tr class="sechead"><td colspan="6">{html.escape(name)}</td></tr>')
            groups.extend(body)
    fin = _SECTIONS_DATA.get("finale")
    if fin and fin["slug"] in on_disk:
        groups.append('<tr class="sechead"><td colspan="6">Finale</td></tr>')
        groups.append(episode_row(fin["slug"],
                                  os.path.join(EPS, fin["slug"])))
    for s in slugs:
        if s not in SUBIDX:  # stray folders not in the index
            groups.append(episode_row(s, os.path.join(EPS, s)))
    rows = "\n".join(groups)
    work = work_rows()
    try:
        ps = subprocess.run(["bash", "-c",
                             "ps aux | grep -E 'ffmpeg|build\\.py' | grep -v grep | wc -l"],
                            capture_output=True, text=True, timeout=10)
        procs = ps.stdout.strip()
    except Exception:
        procs = "?"
    now = time.strftime("%H:%M:%S", time.localtime())
    page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta http-equiv="refresh" content="60">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CHAOS — Production Dashboard</title>
<style>
body{{font-family:-apple-system,'Segoe UI',sans-serif;margin:24px;background:#111;color:#eee}}
@media (prefers-color-scheme:light){{body{{background:#fafafa;color:#181818}} td,th{{border-color:#ddd!important}} .note{{color:#666!important}}}}
h1{{font-size:20px;margin:0 0 4px}} .sub{{color:#999;font-size:13px;margin-bottom:16px}}
table{{border-collapse:collapse;width:100%}}
th,td{{border-bottom:1px solid #333;padding:8px 6px;text-align:left;vertical-align:top;font-size:14px}}
.ep{{font-weight:700;white-space:nowrap}} .title{{min-width:180px}} .note{{color:#999;font-size:12px;max-width:340px}}
.chip{{display:inline-block;border-radius:9px;padding:1px 7px;margin:1px 2px;font-size:11px}}
.chip.on{{background:#1d5c2e;color:#b7f0c4}} .chip.off{{background:#333;color:#888}}
@media (prefers-color-scheme:light){{.chip.off{{background:#e5e5e5;color:#999}}}}
.stage{{font-weight:700;font-size:12px;white-space:nowrap}}
.stage.done{{color:#4caf6d}} .stage.work{{color:#e0a83c}} .stage.prep{{color:#888}}
.dur,.age{{white-space:nowrap;color:#aaa;font-size:13px}}
.foot{{margin-top:14px;color:#777;font-size:12px}}
</style></head><body>
<h1>CHAOS — Color, Hues, And Other Sorcery — production</h1>
<div class="sub">Updated {now} EST · builds running now: {procs} · page auto-refreshes every 60s</div>
<h2 style="font-size:16px;margin:14px 0 6px">Now in production</h2>
<table><tr><th>Work</th><th>Stage</th><th>Pieces</th><th>Last activity</th></tr>
{work}
</table>
<h2 style="font-size:16px;margin:18px 0 6px">Episodes</h2>
<table><tr><th>Ep</th><th>Title</th><th>Stage</th><th>Pieces</th><th>On-disk cut</th><th>Last activity</th></tr>
{rows}
</table>
<div class="foot">Stages track the CURRENT pass: the Rueful Umbrella re-voice with CHAOS branding. The Helio-narrated versions were all delivered Nov 25–26 and are being replaced episode by episode — an episode only reads RE-VOICED ✓ DELIVERED when its new version is verified, synced to this Mac folder, and presented in chat. "On-disk cut" is the full cut currently in the episode's out/ folder (old voice until its rebuild lands). Dashboard regenerates every ~10 min while production runs.</div>
</body></html>"""
    with open(OUT, "w") as f:
        f.write(page)
    print(f"wrote {OUT} ({len(page)} bytes), {len(slugs)} episodes, builds running: {procs}")


if __name__ == "__main__":
    main()
