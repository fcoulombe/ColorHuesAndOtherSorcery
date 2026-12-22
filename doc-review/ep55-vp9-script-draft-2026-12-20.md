# Episode 80 — What is VP9? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder, no
narration recorded, no clips built. Written Dec 20, 2026 as part of the
codec block commissioned with the sections refactor.

Placement: Episode 80 in the new 108-episode order, in the Video Codecs section, immediately after "What is H.265?" (Episode 79)
and before "What is AV1?" (Episode 81). Nothing in the narration
depends on the episode number — references to earlier material are by
topic, never by position.

Continuity: the episode assumes H.264 (Episode 78) and H.265
(Episode 79) as already covered — the licensing thicket of the
previous episode is the backdrop, referred to by topic ("its several
pools"), never re-explained. It does NOT cover AVIF (an AV1-based
format) and does NOT front-run AV1's tools: AV1 is never named, and
the closing hands off by topic only — "the open line did not stop at
V P nine." WebP belongs to this episode, not the AV1 episode,
because lossy WebP is VP8 intra coding, a member of this family.

Spoken-text rules applied: plain speakable narration, series tone.
Letter acronyms are spaced for the TTS voice ("V P nine", "V P
eight", "B S D", "H T M L"); codec names are spoken as the series
says them ("H two six five", "jay-peg" is not needed here — JPEG is
spoken "J P E G" only in the draft facts, not the narration).
Numbers are written the way the narrator says them ("two thousand
and ten", "twenty-five billion", "thirty-nine percent"). Standard
names, dates, licence texts and test figures live in the draft
facts below, not in the spoken text, beyond what the narration
itself states. Narration as drafted: 735 words. Beat headers below
are planning aids for this draft only — they never reach the screen.

Primary sources the facts rest on: Wikipedia, "VP9" and "VP8"
(factual base, fetched Dec 20, 2026); the WebM Project's own pages —
the VP9 page (webmproject.org/vp9) and the "Additional IP Rights
Grant (Patents)" licence text (webmproject.org/license/additional/);
Google's official announcements — the WebM launch at Google I/O,
May 19, 2010, and Google Developers Blog, "WebP, a new image format
for the Web," Sep 30, 2010; YouTube's Engineering and Developers
Blog, "VP9: Faster, better, buffer-free YouTube videos," Apr 6,
2015, and the Google Developers case study "YouTube and HTML5
Video"; Google Developers, WebP documentation
(developers.google.com/speed/webp).

## Beat 1 — A Codec Bought and Opened (clip: beat1.mp4)
"Not every codec comes from a standards committee. The V P family came from a company: On2 Technologies, which built its name on a line of video codecs offered as alternatives to the M P E G standards. Its last independent codec was V P eight, first released in two thousand and eight as a proprietary product. In two thousand and ten, Google bought On2, and then did the thing nobody had to do. That May, Google released V P eight as open source, under the Web M project: the codec's source code published under a B S D style licence, the bitstream specification published for anyone to implement, and Google's own patents on it granted royalty free. Web M paired V P eight video with Vorbis audio in a container based on Matroska, and the stated purpose was a video format for the open web, one that any browser could ship without negotiating a licence or paying a royalty first. A commercial codec had been turned, by purchase and by choice, into public infrastructure."

## Beat 2 — Royalty Free, on Stated Terms (clip: beat2.mp4)
"V P nine is the successor Google built on that foundation, released in two thousand and thirteen, the same year as H two six five, and aimed at the same problem from the opposite direction. Where H two six five is a standard you license, V P nine is a codec Google offers on stated terms. The Web M project's patent grant, in Google's own words, is perpetual, worldwide, non-exclusive, no charge, royalty free and irrevocable, with one stated exception, covering the patents Google holds that its Web M implementations necessarily use; the reference code is open source. In later published comparisons, V P nine's efficiency generally landed in roughly the same range as H two six five, so the open alternative did not ask you to accept a clearly worse picture to avoid the licence. Its design centre was the web itself: high definition and four K delivered to browsers, at bit rates low enough for real connections. That combination, modern efficiency, no royalty, and source code anyone could read and ship, was the whole proposition. And its proving ground was ready made: YouTube."

## Beat 3 — YouTube and the Browsers (clip: beat3.mp4)
"The numbers Google reported tell the scale. By two thousand and fifteen, YouTube viewers had already watched more than twenty-five billion hours of V P nine video in a single year, and Google credited the codec with reducing bit rates by as much as half compared with the other codecs it discussed, its own figures, for its own service, but at a scale no other deployment could match. YouTube had switched its default player to H T M L five that same year, which is what let V P nine reach viewers inside the browser itself. Just as important is where V P nine could simply be included. Chrome shipped it, and Firefox shipped it, because there was no pool to negotiate with before the code could be turned on. Set that beside H two six five, still working through its several pools: on the open web, the codec that could be shipped freely was the codec that shipped. H two six five took the disc and much of the broadcast world. V P nine became a working codec of the browser, and the standing proof that a royalty free codec could carry the largest video service on earth."

## Beat 4 — WebP, the Stills Branch (clip: beat4.mp4)
"The family has a stills branch, and it predates V P nine. In two thousand and ten, the same year V P eight was opened, Google took the part of V P eight that codes a single picture from within itself, its intra frame coding, and wrapped it in a lightweight container. The result was Web P, a still image format for the web: a photograph compressed the way a video key frame is compressed. In Google's own test, re-encoding about a million web images as Web P cut their size by an average of thirty-nine percent. Web P later grew lossless coding, transparency and animation, but its lossy heart stayed that single V P eight frame. Web P is why this family's still image story lives here, with V P eight and V P nine, and not with the family that follows. One line of codecs, then: bought, opened, and given away, running the world's biggest video site and quietly shrinking its still pictures too. The open line did not stop at V P nine."

---

Draft facts, for the record: lineage — VP8 was developed by On2
Technologies and first released Sep 13, 2008, as On2 TrueMotion VP8,
the proprietary successor to VP7 (Wikipedia, "VP8," History
section). Google completed its acquisition of On2 in February 2010
(Wikipedia, "VP8" and "On2 Technologies"). NOTE on price: the
Wikipedia articles disagree with each other — "VP9" and some
mirrors give $134 million, while "On2 Technologies" and "VP8" give
approximately $124.6 million (the figure in Google's closing
announcement). The narration states NO price, deliberately; the
discrepancy is flagged for the owner in the delivery report rather
than resolved silently here. The opening: on May 19, 2010, at
Google I/O, Google released the VP8 codec software under a
BSD-like licence and the bitstream specification under an
irrevocable free patent licence, launching the WebM Project
(Wikipedia, "VP8"; the WebM Project's licence pages). WebM, as
launched, paired VP8 video with Vorbis audio in a Matroska-based
container (Wikipedia, "VP8"/"WebM"). The patent grant, quoted
nearly verbatim in the narration, is the WebM Project's
"Additional IP Rights Grant (Patents)": "Google hereby grants to
you a perpetual, worldwide, non-exclusive, no-charge, royalty-free,
irrevocable (except as stated in this section) patent license to
make, have made, use, offer to sell, sell, import, transfer, and
otherwise run, modify and propagate the contents of these
implementations of WebM," applying to Google's patent claims
"necessarily infringed by these implementations of WebM." The one
stated exception the narration mentions: the grant terminates for a
licensee who institutes patent litigation against the WebM
implementations — the reciprocity condition Wikipedia's "VP9"
article summarizes as free usage "as long as the user does not
engage in patent litigations." The grant covers GOOGLE's patents
only; the narration says exactly that ("the patents Google holds")
and does not claim no third party could ever assert a patent.
VP9: developed by Google, initial release June 17, 2013 (Wikipedia,
"VP9," infobox — older Wikipedia mirrors give a Dec 2012 date for
an early form; the narration claims only the year, two thousand
and thirteen, on which the current article and the WebM Project
agree in substance: profile 0 was finalized in June 2013). VP9 is
the successor to VP8 and "competes mainly with MPEG's High
Efficiency Video Coding (HEVC/H.265)" (Wikipedia, "VP9," lead).
Design centre: VP9 is "customized for video resolutions greater
than 1080p (such as UHD)" (Wikipedia, "VP9," Features), with
64×64 superblocks as its biggest tool change over VP8 — a tool the
narration deliberately does NOT detail, to keep this episode about
the open line rather than a second tools tour. Efficiency, stated
carefully because the record is mixed: an early subjective
comparison (2014, preliminary libvpx 1.2.0) found VP9 needing
about twice HEVC's bitrate on natural content while tying on
synthetic imagery; Netflix's large 2016 test found libvpx 20% less
efficient than x265, then found parameter tuning could "reduce or
even reverse the gap"; and the May 2017 Streaming Media comparison
(Jan Ozer, VMAF, vendor-reviewed settings) concluded "VP9 and both
HEVC codecs produce very similar performance" — all as collected in
Wikipedia, "VP9," Efficiency section (the same Netflix/Ozer lines
appear in "High Efficiency Video Coding," Coding efficiency). The
narration therefore says "later published comparisons" and "roughly
the same range," and claims nothing stronger. YouTube: Wikipedia,
"VP9" — "At first, VP9 was mainly used on Google's video platform
YouTube," which "offers VP9 video at all resolutions … through
DASH streaming." Google's own figures, attributed in the
narration as Google's: the YouTube blog of Apr 6, 2015 states
YouTube users had watched "more than 25 billion hours of VP9
video" in the previous year and that VP9 brings "HD and even 4K
(2160p) quality at half the bandwidth used by other known codecs";
the Google Developers case study repeats the 25-billion-hour figure
and "reduce video bit rates by as much as 50%." The narration's
"compared with the other codecs it discussed" preserves Google's
own comparison framing instead of converting it into a claim
against one named codec. HTML5: YouTube's blog of Jan 27, 2015,
"YouTube now defaults to HTML5 <video>," states the default switch
and credits VP9 with an average bandwidth reduction of 35% in that
post — a different Google figure for a different claim, NOT used
in the narration, recorded here so the two numbers are never
conflated in production. Browsers: Chrome shipped VP9 playback in
2013 (Chrome 29) and Mozilla added VP9 to Firefox in March 2014
(Wikipedia, "VP9," History); the narration names Chrome and Firefox
only, the two the sources anchor directly. The contrast with
H.265's pools is Episode 79's material, referred to by topic.
WebP: Google announced WebP on Sep 30, 2010, on the Google
Developers Blog: "we used an image compressor based on the VP8
codec … We applied the techniques from VP8 video intra frame
coding to push the envelope in still image coding," with a
lightweight RIFF-based container (~20 bytes overhead); Google's
test re-encoded "about 1,000,000 images from the web" to WebP
"without perceptibly compromising visual quality" for "an average
39% reduction in file size" — the narration's "about a million" and
"thirty-nine percent" are those figures, attributed to Google's own
test. WebP's later growth: lossless coding, alpha/transparency and
animation were added after the 2010 lossy launch (Google
Developers, WebP documentation; Wikipedia, "WebP," History) — the
narration's "its lossy heart stayed that single V P eight frame"
is the documentation's own framing that lossy WebP is VP8
intra-frame coding in a RIFF container. AVIF is not mentioned
anywhere in the episode: it is AV1-based and belongs to the next
episode. None of the dates, licence wording or figures above are
in the spoken text beyond what the narration itself states.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 56 to Episode 69; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 69 to Episode 71; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 71 to Episode 80; in-text references updated by topic. No teaching content, facts or hedges changed.
