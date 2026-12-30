#!/usr/bin/env python3
"""Render merged intro cards for every CHAOS episode.

One opening screen per episode: the series sting (cover art + CHAOS +
subtitle + credit) with the EPISODE title faded in on the same screen,
held to 10.0 s total while the dub master plays continuously (fade-out
over the last 0.8 s). Replaces the old sting + separate title card.

Outputs per episode folder: intro-card.mp4 (1280x720) and
intro-card-portrait.mp4 (720x1280). Titles are read from each episode's
build_umbrella.py (EP_LABEL / EP_TITLE). VM-side authoring tool: the
cards are finished assets that get synced to the Mac like the clips.

Each episode's card can carry its own color identity: EPISODE_HUES
below maps slug -> hue rotation in degrees, applied to the composed
card (see make_card). Since Dec 27, 2026 the hues derive from the
SECTION-BASED SCHEME (see the note at hue_for): a pure function of
(section, position within section) with anchors in sections.json.
0 = the series orange, unchanged.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EPS = os.path.join(ROOT, "episodes")
SHARED = os.path.join(ROOT, "episode")
DUB = os.path.join(SHARED, "dub-intro-melodica.wav")
STING = {"landscape": os.path.join(SHARED, "series-intro-sting-48k.mp4"),
         "portrait": os.path.join(SHARED, "series-intro-sting-portrait-48k.mp4")}
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
ORANGE = (255, 128, 0)
WHITE = (245, 245, 245)
GREY = (190, 190, 200)

# Per-episode HUE rotation in degrees — GOLDEN-ANGLE system
# (owner-approved and applied to production Nov 28, 2026; supersedes
# the even-wheel strawman demo of the same day, whose ~21.2° steps
# left neighbouring episodes nearly indistinguishable). Each
# episode's card gets its own color identity by rotating the hue of
# the COMPOSED card (ffmpeg hue filter applied after the title
# overlay is composited, so the sting art, the acrostic's orange
# first letters and the overlay's orange accent bar all shift
# together; the white/grey title text is achromatic and unaffected).
# Layout, timing and audio are untouched. Ep1 = 0: the series orange
# stays the home base. Assignment: golden-angle spacing by episode
# order, hue(n) = ((n - 1) * 137.508) % 360, so consecutive episodes
# always land ~137.5° apart and read as distinct identities. Values
# are computed from the formula (rounded to 0.1°, as in the approved
# demo) over the explicit episode order below. Running this tool
# regenerates cards WITH these hues.
# SERIES REORDER (owner, Nov 28, 2026): the old episodes 13-16 (SDR,
# Y'CbCr, DCI-P3, HDR) moved up to positions 7-10; the old 7-12
# (What is Light and Perception?, BT Standards, Optics, Display Fundamentals,
# Projectors, Screens) shifted to 11-16. Folder slugs are NOT renamed
# -- the number is presentation, not identity -- so the list below is
# the canonical ORDER, and each slug's hue follows its NEW position:
# SDR(7)=105.0, Y'CbCr(8)=242.6, DCI-P3(9)=20.1, HDR(10)=157.6,
# Light(11)=295.1, BT(12)=72.6, Optics(13)=210.1, Display(14)=347.6,
# Projectors(15)=125.1, Screens(16)=262.6. Episodes 1-6 and 17 keep
# their hues.
# EPISODE 7 SPLIT (owner, Dec 1, 2026): Ep7's beats 5-6 became a NEW
# Episode 8 (ep18-srgb-hardware, "What is sRGB Hardware
# Acceleration?"); the old Episodes 8-17 shifted to 9-18 and their
# hues follow the NEW positions: SDR(7)=105.0, sRGB HW(8)=242.6,
# Y'CbCr(9)=20.1, DCI-P3(10)=157.6, HDR(11)=295.1, Light(12)=72.6,
# BT(13)=210.1, Optics(14)=347.6, Display(15)=125.1,
# Projectors(16)=262.6, Screens(17)=40.1, Paint(18)=177.6.
# Episodes 1-6 (published) are unmoved.
# FOLDER RENAME + NEW EPISODE 10 (owner, Dec 3, 2026): the episode
# folders were renamed to match the episode numbers (old -> new:
# ep13-sdr -> sdr, ep18-srgb-hardware -> srgb-texture,
# ep14-ycbcr -> ep10-ycbcr, ep15-dci-p3 -> ep12-dci-p3,
# ep16-hdr -> ep13-hdr, ep7-light-perception -> ep20-light-perception,
# ep8-bt-standards -> ep9-bt-standards,
# ep9-optics-lenses -> ep21-optics-lenses,
# ep10-display-fundamentals -> ep22-display-fundamentals,
# ep11-projectors -> ep23-projectors, ep12-screens -> ep24-screens,
# ep17-paint -> ep25-paint), and a NEW Episode 10 was inserted:
# ycbcr-texture, "What is a YCbCr texture?" (planned, not yet
# produced -- it is listed here so positions and hues are correct;
# its folder does not exist yet). The series is now 19 episodes.
# DCI-P3..Paint shifted to 11-19 and their hues follow the new
# positions: DCI-P3(11)=295.1, HDR(12)=72.6, Light(13)=210.1,
# BT(14)=347.6, Optics(15)=125.1, Display(16)=262.6,
# Projectors(17)=40.1, Screens(18)=177.6, Paint(19)=315.1.
# Episodes 1-9 keep their hues.
# BT STANDARDS MOVE + HDR ARC + THE RENAME PASS (owner, Dec 3,
# 2026): BT Standards moved to Episode 9 (immediately after the
# sRGB texture episode), and six new HDR-arc episodes were inserted
# after HDR: VK_EXT_swapchain_colorspace (14), PQ (15), HLOG (16),
# Dolby Vision (17), RGBM (18), BC6H (19) -- script drafts only, no
# folders yet; they are listed here so positions and hues are
# reserved. The single rename pass then renamed the folders to the
# FINAL 25-episode order below (ep9-ycbcr -> ep10-ycbcr;
# ep14-bt-standards -> ep9-bt-standards;
# ep13-light-perception -> ep20-light-perception; etc.), and the
# renumbered episodes' hues follow the new positions:
# BT(9)=20.1, YCbCr(10)=157.6, YCbCr texture(11)=295.1,
# DCI-P3(12)=72.6, HDR(13)=210.1, swapchain(14)=347.6, PQ(15)=125.1,
# HLOG(16)=262.6, Dolby Vision(17)=40.1, RGBM(18)=177.6,
# BC6H(19)=315.1, Light(20)=92.7, Optics(21)=230.2,
# Display(22)=7.7, Projectors(23)=145.2, Screens(24)=282.7,
# Paint(25)=60.2.
# LUT INSERTION + RENAME PASS (owner, Dec 3, 2026): a NEW Episode 9,
# "What is a LUT?" (lut, script draft only, no folder yet), was
# inserted right after the sRGB texture episode; everything from the
# old Episode 9 on shifted +1 and the produced folders were renamed
# to match (ep9-bt-standards -> bt-standards, ep10-ycbcr ->
# ycbcr, ycbcr-texture -> ep12-ycbcr-texture, ep12-dci-p3
# -> ep13-dci-p3, ep13-hdr -> ep14-hdr, ep20-light-perception ->
# ep21-light-perception, ep21-optics-lenses -> ep22-optics-lenses,
# ep22-display-fundamentals -> ep23-display-fundamentals,
# ep23-projectors -> ep24-projectors, ep24-screens -> ep25-screens,
# ep25-paint -> ep26-paint). The series is now 27 episodes, and the
# renumbered episodes' hues follow the new positions:
# LUT(9)=20.1, BT(10)=157.6, YCbCr(11)=295.1, YCbCr texture(12)=72.6,
# DCI-P3(13)=210.1, HDR(14)=347.6, swapchain(15)=125.1, PQ(16)=262.6,
# HLOG(17)=40.1, Dolby Vision(18)=177.6, RGBM(19)=315.1,
# BC6H(20)=92.7, Light(21)=230.2, Optics(22)=7.7, Display(23)=145.2,
# Projectors(24)=282.7, Screens(25)=60.2, Paint(26)=197.7,
# H.273(27)=335.2.
# EP11 SPLIT + RAINBOW FINALE (owner, Dec 4, 2026): the combined
# Y'CbCr episode split into Episode 11 "What is YCbCr?" (ycbcr,
# hue unchanged 295.1) and Episode 12 "What is YCbCr matrix?"
# (ycbcr-matrix); the texture episode became Episode 13 and
# everything after shifted +1; a new finale, Episode 29 "What is a
# rainbow?" (ep29-rainbow, draft only), was appended. The series is
# now 29 episodes; renumbered hues: matrix(12)=72.6, texture(13)=
# 210.1, DCI-P3(14)=347.6, HDR(15)=125.1, swapchain(16)=262.6,
# PQ(17)=40.1, HLOG(18)=177.6, Dolby Vision(19)=315.1, RGBM(20)=
# 92.7, BC6H(21)=230.2, Light(22)=7.7, Optics(23)=145.2,
# Display(24)=282.7, Projectors(25)=60.2, Screens(26)=197.7,
# Paint(27)=335.2, H.273(28)=112.7, Rainbow(29)=250.2.
# SWAPCHAIN MOVE (owner, Dec 6, 2026): VK_EXT_swapchain_colorspace
# moved from Episode 16 to Episode 19, AFTER the PQ / HLOG / Dolby
# Vision episodes it labels the output of: PQ(16)=262.6, HLOG(17)=
# 40.1, Dolby Vision(18)=177.6, swapchain(19)=315.1. P3(14) and
# HDR(15) unmoved; folder slugs unchanged (number is presentation).
# HDR10/HDR10+ INSERTION (owner, Dec 6, 2026): a NEW Episode 18,
# "What is HDR10 and HDR10+?" (hdr10-hdr10plus), was inserted
# BEFORE Dolby Vision; Dolby Vision -> 19, swapchain -> 20, and
# everything after shifted +1 (RGBM 21, BC6H 22, Light 23,
# Optics 24, Display 25, Projectors 26, Screens 27, Paint 28,
# H.273 29, rainbow 30). The series is now 30 episodes. New hues:
# HDR10+(18)=177.6, Dolby Vision(19)=315.1, swapchain(20)=92.7,
# RGBM(21)=230.2, BC6H(22)=7.7, Light(23)=145.2, Optics(24)=282.7,
# Display(25)=60.2, Projectors(26)=197.7, Screens(27)=335.2,
# Paint(28)=112.7, H.273(29)=250.2, Rainbow(30)=27.7.
# FOLDER RENAME (owner, Dec 6, 2026): the 11 produced folders whose
# slugs still carried pre-renumber numbers were renamed to match
# their episode numbers (ep17-pq -> pq, ep18-hlog -> hlog,
# ep16-swapchain-colorspace -> swapchain-colorspace, and so on
# through ep27-paint -> paint); the reserved finales became
# h273-cicp / rainbow. Hues are positional, so no hue
# changed -- only the slug strings did.
# CICP MOVE (owner, Dec 8, 2026): H.273 / CICP moved from Episode 29
# to Episode 21, immediately after swapchain (the label episode it
# extends); RGBM -> 22, BC6H -> 23, Light -> 24, Optics -> 25,
# Display -> 26, Projectors -> 27, Screens -> 28, Paint -> 29,
# rainbow stays 30. Folders renamed to match the same day. New hues:
# CICP(21)=230.2, RGBM(22)=7.7, BC6H(23)=145.2, Light(24)=282.7,
# Optics(25)=60.2, Display(26)=197.7, Projectors(27)=335.2,
# Screens(28)=112.7, Paint(29)=250.2, Rainbow(30)=27.7.
# CICP MOVE REVERSED (owner, Dec 19, 2026): H.273 / CICP moved back
# from Episode 21 to Episode 29, immediately before the rainbow
# finale; RGBM -> 21, BC6H -> 22, Light -> 23, Optics -> 24,
# Display -> 25, Projectors -> 26, Screens -> 27, Paint -> 28,
# rainbow stays 30. Folders renamed to match the same day. Hues
# return to the Dec 6 assignments: RGBM(21)=230.2, BC6H(22)=7.7,
# Light(23)=145.2, Optics(24)=282.7, Display(25)=60.2,
# Projectors(26)=197.7, Screens(27)=335.2, Paint(28)=112.7,
# CICP(29)=250.2, Rainbow(30)=27.7.
# SECTIONS REFACTOR (Dec 20, 2026): the order is DERIVED from
# build-tools/sections.json -- the single source of truth. Flat
# episode number = position in the concatenated sections (+ finale),
# so hues follow any future reshuffle automatically.
def _load_episode_order():
    import json as _json
    with open(os.path.join(HERE, "sections.json")) as _f:
        _data = _json.load(_f)
    _slugs = [e["slug"] for _sec in _data["sections"]
              for e in _sec["episodes"]]
    if _data.get("finale"):
        _slugs.append(_data["finale"]["slug"])
    return _slugs


_EPISODE_ORDER = _load_episode_order()

# SECTION-BASED HUE SCHEME v2 (owner-adopted Dec 28, 2026, 04:28
# EST: "Adopt v2 — re-key unpublished now, published 40 later";
# proposal: doc-review/section-hue-scheme-v2-randomized-2026-12-28.md)
# — SUPERSEDES the v1 within-section fold rule adopted Dec 27, 2026
# (doc-review/section-hue-scheme-proposal-2026-12-27.md), which the
# owner rejected the next morning ("It's not 1 color per section").
# Hue is a pure function of (section, position within section):
#   hue(slug) = (anchor[section] + (position - 1) * 137.508°) % 360
# The opener sits exactly on the section anchor; from there the
# episodes walk the GOLDEN ANGLE — the fleet's original
# randomization — restarted from each section's anchor. No fold, no
# window: consecutive episodes within a section are always 137.5°
# apart, every episode in a section has a distinct hue, and
# appending atlas entries re-keys nothing. Adopted WITHOUT the
# optional Cameras seam fix (the Cameras walk is not rotated).
# Anchors live in sections.json — one "hue_anchor_nominal" per
# section, in GENERATOR degrees, keyed by section slug so an anchor
# travels with its section through any reorder; the anchors are
# UNCHANGED from v1, so all 19 openers are identical between v1
# and v2. The card artwork adds a consistent ≈ +27° offset, so the
# measured on-card hue is nominal + 27° (the v2 proposal's tables
# list both columns for all 168 episodes).
# Rollout (owner ruling, Dec 28, 2026): everything unpublished
# re-keys to v2 from adoption; published Ep1–41 re-key in a later
# batch.
def _load_scheme():
    import json as _json
    with open(os.path.join(HERE, "sections.json")) as _f:
        _data = _json.load(_f)
    _anchors, _place = {}, {}
    for _sec in _data["sections"]:
        _anchors[_sec["slug"]] = float(_sec["hue_anchor_nominal"])
        for _i, _e in enumerate(_sec["episodes"]):
            _place[_e["slug"]] = (_sec["slug"], _i + 1)
    if _data.get("finale"):
        # A series finale (none in the current sections.json) counts
        # as an appended position of the last section.
        _last = _data["sections"][-1]
        _place[_data["finale"]["slug"]] = (
            _last["slug"], len(_last["episodes"]) + 1)
    return _anchors, _place


_SECTION_ANCHORS, _PLACEMENT = _load_scheme()


GOLDEN_ANGLE = 137.508


def hue_for(slug):
    """Hue rotation (degrees) for an episode slug; 0 = unchanged."""
    _sec, _pos = _PLACEMENT.get(slug, (None, None))
    if _sec is None:
        return 0.0
    return round((_SECTION_ANCHORS[_sec]
                  + (_pos - 1) * GOLDEN_ANGLE) % 360.0, 1)


EPISODE_HUES = {slug: hue_for(slug) for slug in _EPISODE_ORDER}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(" ".join(cmd[:3]) + " ...\n" + r.stderr[-800:])


def fit(draw, text, path, start, maxw):
    from PIL import ImageFont
    size = start
    while size > 24:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return ImageFont.truetype(path, 24)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    # Safety net (Dec 4, 2026): a single word wider than maxw parks on
    # its own line above and would overflow the card. fit_wrap()
    # shrinks the font until the word fits whole, so this pass only
    # fires at the floor size — break such a word at its underscores
    # (hard-splitting a chunk that still does not fit) so wrap() never
    # returns a line wider than maxw.
    fixed = []
    for ln in lines:
        if draw.textlength(ln, font=font) <= maxw:
            fixed.append(ln)
            continue
        chunks = [c for c in re.split(r"(?<=_)", ln) if c]
        cur = ""
        for c in chunks:
            while draw.textlength(c, font=font) > maxw:
                n = max(1, int(len(c) * maxw
                               / draw.textlength(c, font=font)))
                while n > 1 and draw.textlength(c[:n], font=font) > maxw:
                    n -= 1
                if cur:
                    fixed.append(cur)
                    cur = ""
                fixed.append(c[:n])
                c = c[n:]
            t = cur + c
            if draw.textlength(t, font=font) <= maxw:
                cur = t
            else:
                if cur:
                    fixed.append(cur)
                cur = c
        if cur:
            fixed.append(cur)
    return fixed


def fit_wrap(draw, text, path, start, maxw, max_lines=2):
    """Largest size <= start whose wrap fits within max_lines lines.

    TITLE-FIRST sizing (Nov 28, 2026): the old fit() shrank the title
    until the WHOLE title fit on one line, which is what made episode
    titles read small (~36 px) next to the acrostic. The title may now
    wrap to two lines at full size, so it stays the strongest read.
    """
    from PIL import ImageFont
    size = start
    while size > 24:
        f = ImageFont.truetype(path, size)
        lines = wrap(draw, text, f, maxw)
        # A single word longer than maxw lands on its own line at any
        # size (wrap() never splits a word), so the line-count check
        # alone lets it overflow the card — Ep16's title
        # ("VK_EXT_swapchain_colorspace?", one 28-char word) rendered
        # at 60 px and ran off both card orientations (Dec 4, 2026).
        # Require every wrapped line to actually fit, too.
        if len(lines) <= max_lines and all(
                draw.textlength(ln, font=f) <= maxw for ln in lines):
            return f
        size -= 2
    return ImageFont.truetype(path, 24)


def fit_title(draw, text, path, start, maxw, y0, y_limit, lead2, parity):
    """Size the EPISODE TITLE so it keeps priority over the acrostic.

    The legacy pick (fit_wrap: largest size whose wrap fits in <= 2
    lines) collapses on long titles — Ep10 landed at 28 px (cap
    height 20 px) against the acrostic's 32 px cap height baked into
    the sting, so the series branding read BIGGER than the episode
    title (owner flag, Dec 5, 2026). Measured on the rendered cards:
    acrostic cap height is 32 px landscape / 28 px portrait, its
    glyph top sits at y=315 landscape / y=631 portrait, and DejaVu
    Bold's cap height is 0.7333 of font size — so `parity` is the
    smallest font size whose cap height matches the acrostic's
    (44 landscape, 40 portrait).

    Policy:
      - If the legacy pick already reaches parity, keep it — the
        card renders exactly as before. (Ep8, the owner-approved
        reference at 60 px / ratio 1.375, is in this class, as is
        every episode already at or above parity.)
      - Otherwise rescue: take the largest size whose wrap fits in
        THREE lines within maxw AND whose rendered block bottom —
        exact glyph extents via getbbox — stays above y_limit, the
        ceiling just under the acrostic's glyph top. Three-line
        blocks use tighter leading (size + 6 instead of size +
        lead2). The rescue never returns smaller than the legacy
        pick; if no three-line size qualifies, the legacy pick
        stands.
    Returns (font, lines, extra_leading).
    """
    from PIL import ImageFont
    f2 = fit_wrap(draw, text, path, start, maxw)
    lines2 = wrap(draw, text, f2, maxw)
    if f2.size >= parity:
        return f2, lines2, lead2
    size = start
    while size > f2.size:
        f = ImageFont.truetype(path, size)
        lines = wrap(draw, text, f, maxw)
        # Dec 30, 2026 (Ep112): the rescue must not accept a wrap
        # produced by wrap()'s hard-split safety net — a line whose
        # tokens are not whole words of the title means a word was
        # broken mid-word ("Alpha-to-Coverag" / "e?"), which reads
        # as a typo on the card. Such sizes fall through to the
        # legacy pick, whose smaller font keeps every word whole.
        words = set(text.split())
        if not all(w in words for ln in lines for w in ln.split()):
            size -= 2
            continue
        if len(lines) == 3 and all(
                draw.textlength(ln, font=f) <= maxw for ln in lines):
            bottom = y0 + 2 * (size + 6) + f.getbbox(lines[-1])[3]
            if bottom <= y_limit:
                return f, lines, 6
        size -= 2
    return f2, lines2, lead2


# Owner, Dec 9, 2026: these episodes' titles must render on ONE line
# on the intro card (Ep21's "What is H.273 / CICP?" wrapped after
# "H.273", splitting H.273 from CICP). For slugs in this set,
# overlay_png sizes the title with fit_wrap(max_lines=1) — the
# largest size whose single line fits the column — instead of the
# title-first fit_title policy. Every other episode is untouched.
ONE_LINE_TITLES = {"h273-cicp"}


def overlay_png(path, W, H, label, title, one_line=False):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if W > H:  # landscape: right column, TITLE-FIRST (Nov 28, 2026,
        # Ep1 pilot): the episode title is the first/strongest read, at
        # the TOP of the column — orange bar, EPISODE N label, then the
        # title at up to 60 px — ABOVE the acrostic + credit baked into
        # the sting (now lower, y 308..618, as secondary branding).
        # The intro card is the ONE place the episode number appears
        # (owner rule, Nov 26, 2026) — label + title here, nowhere else.
        x0, maxw = 745, 488
        f_label = ImageFont.truetype(FR, 25)
        dr.rectangle([x0, 84, x0 + 120, 88], fill=ORANGE + (255,))
        dr.text((x0, 102), label, font=f_label, fill=GREY + (255,))
        # fit_title: parity with the acrostic (cap 32 px, glyph top
        # y=315) is the floor — long titles get a 3-line rescue block
        # ending by y=305 instead of shrinking below the branding.
        if one_line:
            f_title = fit_wrap(dr, title, FB, 60, maxw, max_lines=1)
            title_lines, lead = [title], 10
        else:
            f_title, title_lines, lead = fit_title(
                dr, title, FB, 60, maxw, y0=140, y_limit=305, lead2=10,
                parity=44)
        y = 140
        for ln in title_lines:
            dr.text((x0, y), ln, font=f_title, fill=WHITE + (255,))
            y += f_title.size + lead
    else:  # portrait: centred title only (no episode label here — the
        # number appears on the landscape card only).
        # TITLE-FIRST (Nov 28, 2026, Ep1 pilot): the title is the
        # first/strongest read — centred in the reserved zone under the
        # cover art (orange accent bar y=452, title from y=468 at up to
        # 60 px, <=2 lines, zone ends ~600), ABOVE the acrostic +
        # credit baked into the sting (y 624..~899, secondary). The
        # SOCIAL SAFE ZONE still binds the whole block: it ends with
        # the credit at ~899 <= 920 (build_sting_portrait.py).
        cx = W // 2
        dr.rectangle([cx - 60, 452, cx + 60, 456], fill=ORANGE + (255,))
        # fit_title: parity with the portrait acrostic (cap 28 px,
        # glyph top y=631) is the floor — long titles get a 3-line
        # rescue block ending by y=619; the composed block (title +
        # acrostic + credit, all in the sting below) still ends at
        # ~899, inside the safe zone.
        if one_line:
            f_title = fit_wrap(dr, title, FB, 60, 620, max_lines=1)
            title_lines, lead = [title], 8
        else:
            f_title, title_lines, lead = fit_title(
                dr, title, FB, 60, 620, y0=468, y_limit=619, lead2=8,
                parity=40)
        y = 468
        for ln in title_lines:
            tw = dr.textlength(ln, font=f_title)
            dr.text((cx - tw / 2, y), ln, font=f_title, fill=WHITE + (255,))
            y += f_title.size + lead
    im.save(path)


def make_card(ep_dir, orient, label, title, hue=0.0, out_path=None):
    W, H = (1280, 720) if orient == "landscape" else (720, 1280)
    png = os.path.join(ep_dir, f".intro-overlay-{orient}.png")
    overlay_png(png, W, H, label, title,
                one_line=os.path.basename(ep_dir) in ONE_LINE_TITLES)
    out = out_path or os.path.join(
        ep_dir, "intro-card.mp4" if orient == "landscape"
        else "intro-card-portrait.mp4")
    # Per-episode hue: rotate the COMPOSED card (sting + overlay) so
    # every colored element shifts together. Skipped at 0 degrees.
    hue_f = f",hue=h={hue:g}" if hue else ""
    run(["ffmpeg", "-y", "-v", "error",
         "-i", STING[orient],
         "-loop", "1", "-framerate", "30", "-i", png,
         "-i", DUB,
         "-filter_complex",
         # the sting fades to black over its last ~0.5 s; trim before the
         # fade and freeze the settled bright frame for the hold
         "[0:v]trim=0:5.4,setpts=PTS-STARTPTS,"
         "tpad=stop_mode=clone:stop_duration=5,fps=30,format=yuv420p[base];"
         "[1:v]format=rgba,fade=t=in:st=3.2:d=0.8[ov];"
         f"[base][ov]overlay=0:0{hue_f}[v]",
         "-map", "[v]", "-map", "2:a",
         "-af", "afade=t=out:st=9.2:d=0.8",
         "-t", "10",
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
         "-video_track_timescale", "15360",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", out])
    os.remove(png)
    return out


def titles_for(ep_dir):
    for name in ("build_umbrella.py", "build.py"):
        p = os.path.join(ep_dir, name)
        if not os.path.exists(p):
            continue
        src = open(p).read()
        t = re.search(r'EP_TITLE\s*=\s*"([^"]+)"', src)
        if t:
            # OWNER RULING (Dec 26, 2026): intro cards print NO episode
            # number — title only, both orientations (the EP_LABEL=""
            # treatment for every episode). The per-episode EP_LABEL in
            # build_umbrella.py / build.py is deliberately IGNORED here —
            # this is the central override, so the 100+ episode files do
            # not need editing. The global episode number is visible
            # only at publish and in the TOC; renumbers no longer touch
            # cards or finals. Hue derivation is keyed to the episode's
            # section + position within it (see hue_for).
            return ("", t.group(1))
    return None


def main():
    only = sys.argv[1:]
    done, missing = [], []
    for slug in sorted(os.listdir(EPS)):
        ep_dir = os.path.join(EPS, slug)
        if not os.path.isdir(ep_dir) or (only and slug not in only):
            continue
        tt = titles_for(ep_dir)
        if not tt:
            missing.append(slug)
            continue
        label, title = tt
        for orient in ("landscape", "portrait"):
            make_card(ep_dir, orient, label, title, hue=hue_for(slug))
        done.append(f"{slug}: {label} - {title}")
        print("card done", slug)
    for d in done:
        print(" ", d)
    if missing:
        print("NO TITLES FOUND:", missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
