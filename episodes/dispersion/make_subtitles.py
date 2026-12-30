"""Subtitles for the Dispersion episode — What is Dispersion?

Split off Dec 26, 2026 from What is Refraction? (Light and
Perception split): sentences 1–2 are new (Dec 26, 2026); sentences
3–9 are the former Refraction beat 3's rows, verbatim. Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/dispersion.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/dispersion.en.studio.srt (English, pre-shifted by the
card, for YouTube Studio upload), and the translated script
files script.<lang>.md.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
SEG = os.path.join(HERE, "out", "seg")


EN = [panels.split_sentences(t) for t in panels.DISPLAY]




FR = [["La réfraction repose sur un seul nombre : l'indice de réfraction, la mesure de combien un matériau ralentit la lumière.", "Mais ce nombre a une ride — la plus colorée de l'optique : l'indice dépend, légèrement, de la longueur d'onde de la lumière.", 'Dans le verre ordinaire, la lumière bleue trouve un indice légèrement plus élevé que la lumière rouge — alors le bleu ralentit un peu plus, et à chaque frontière il plie un peu plus fort.', "Faites passer de la lumière blanche à travers un prisme et la petite différence se compose aux deux faces inclinées : les couleurs s'étalent en éventail, le rouge le moins, le violet le plus, jusqu'au spectre complet.", "Cet éventail, c'est la dispersion, et ce n'est pas un tour de prisme — c'est ce que n'importe quelle goutte de pluie fait à la lumière du soleil, et c'est pourquoi le ciel peut trier la lumière en arc-en-ciel.", "À l'intérieur d'un objectif, le même éventail est un défaut : chaque couleur plie d'une quantité légèrement différente, alors les couleurs ne peuvent pas toutes partager un même foyer, et les bords se parent de franges colorées.", "Les verriers le combattent en appariant des verres de force dispersive différente — un élément crown et un élément flint, repliant l'éventail ensemble.", "Mais remarquez ce que la dispersion prouve, parce que toute la série s'appuie dessus : la lumière blanche n'a jamais été une seule chose.", "C'était toutes les couleurs voyageant ensemble, en attendant un pli pour les trier."]]

ES = [['La refracción se basa en un solo número: el índice de refracción, la medida de cuánto frena la luz un material.', 'Pero ese número tiene una arruga, y es la más colorida de la óptica: el índice depende, ligeramente, de la longitud de onda de la luz.', 'En el vidrio ordinario, la luz azul encuentra un índice ligeramente más alto que la luz roja, así que el azul se frena un poco más, y en cada frontera se dobla un poco más fuerte.', 'Haz pasar luz blanca a través de un prisma y la pequeña diferencia se compone en las dos caras inclinadas: los colores se abren en abanico, el rojo el que menos, el violeta el que más, hasta el espectro completo.', 'Ese abanico es la dispersión, y no es un truco del prisma: es lo que cualquier gota de lluvia hace con la luz del sol, y por eso el cielo puede ordenar la luz en un arcoíris.', 'Dentro de un objetivo, ese mismo abanico es un defecto: cada color se dobla en una cantidad ligeramente distinta, así que los colores no pueden compartir un solo foco, y los bordes desarrollan franjas de color.', 'Los vidrieros lo combaten emparejando vidrios de distinta fuerza dispersiva: un elemento crown y un elemento flint, cerrando el abanico juntos.', 'Pero fíjate en lo que la dispersión demuestra, porque toda la serie se apoya en ello: la luz blanca nunca fue una sola cosa.', 'Era todos los colores viajando juntos, esperando un doblez que los ordenara.']]

IT = [["La rifrazione si basa su un solo numero: l'indice di rifrazione, la misura di quanto un materiale rallenta la luce.", "Ma quel numero ha una piega, ed è la più colorata dell'ottica: l'indice dipende, leggermente, dalla lunghezza d'onda della luce.", "Nel vetro comune, la luce blu trova un indice leggermente più alto della luce rossa — così il blu rallenta un po' di più, e a ogni confine si piega un po' più forte.", 'Fai passare luce bianca attraverso un prisma e la piccola differenza si compone sulle due facce inclinate: i colori si aprono a ventaglio, il rosso il meno, il violetto il più, fino allo spettro completo.', 'Quel ventaglio è la dispersione, e non è un trucco da prisma — è ciò che qualsiasi goccia di pioggia fa alla luce del sole, ed è perché il cielo può ordinare la luce in un arcobaleno.', 'Dentro un obiettivo, lo stesso ventaglio è un difetto: ogni colore si piega di una quantità leggermente diversa, così i colori non possono condividere un unico fuoco, e i bordi sviluppano frange colorate.', 'I vetrai la combattono accoppiando vetri di diversa forza dispersiva — un elemento crown e un elemento flint, richiudendo il ventaglio insieme.', "Ma nota ciò che la dispersione dimostra, perché l'intera serie ci si appoggia: la luce bianca non è mai stata una cosa sola.", 'Era tutti i colori che viaggiavano insieme, in attesa di una piega che li ordinasse.']]

PT_BR = [['A refração se baseia em um único número: o índice de refração, a medida de quanto um material desacelera a luz.', 'Mas esse número tem uma ruga, e é a mais colorida da óptica: o índice depende, ligeiramente, do comprimento de onda da luz.', 'No vidro comum, a luz azul encontra um índice ligeiramente maior do que a luz vermelha — então o azul desacelera um pouco mais, e em cada fronteira ele se dobra um pouco mais forte.', 'Passe luz branca por um prisma e a pequena diferença se compõe nas duas faces inclinadas: as cores se abrem em leque, o vermelho o mínimo, o violeta o máximo, até o espectro completo.', 'Esse leque é a dispersão, e não é um truque de prisma — é o que qualquer gota de chuva faz com a luz do sol, e é por isso que o céu pode ordenar a luz em um arco-íris.', 'Dentro de uma lente, o mesmo leque é um defeito: cada cor se dobra em uma quantidade ligeiramente diferente, então as cores não podem todas compartilhar um único foco, e as bordas ganham franjas coloridas.', 'Os vidreiros a combatem pareando vidros de força dispersiva diferente — um elemento crown e um elemento flint, fechando o leque juntos.', 'Mas note o que a dispersão prova, porque a série inteira se apoia nisso: a luz branca nunca foi uma coisa só.', 'Era todas as cores viajando juntas, esperando uma dobra para ordená-las.']]

PT_PT = [['A refração baseia-se num único número: o índice de refração, a medida de quanto um material abranda a luz.', 'Mas esse número tem uma ruga, e é a mais colorida da ótica: o índice depende, ligeiramente, do comprimento de onda da luz.', 'No vidro comum, a luz azul encontra um índice ligeiramente maior do que a luz vermelha — logo o azul desacelera um pouco mais, e em cada fronteira dobra-se um pouco mais forte.', 'Passe luz branca por um prisma e a pequena diferença compõe-se nas duas faces inclinadas: as cores abrem-se em leque, o vermelho o mínimo, o violeta o máximo, até ao espetro completo.', 'Esse leque é a dispersão, e não é um truque de prisma — é o que qualquer gota de chuva faz com a luz do sol, e é por isso que o céu pode ordenar a luz num arco-íris.', 'Dentro de uma objetiva, o mesmo leque é um defeito: cada cor dobra-se numa quantidade ligeiramente diferente, logo as cores não podem todas partilhar um único foco, e os bordos ganham franjas coloridas.', 'Os vidreiros combatem-na emparelhando vidros de força dispersiva diferente — um elemento crown e um elemento flint, fechando o leque em conjunto.', 'Mas repare no que a dispersão prova, porque toda a série se apoia nisso: a luz branca nunca foi uma coisa só.', 'Era todas as cores a viajar juntas, à espera de uma dobra que as ordenasse.']]

ZH = [['折射只靠一个数字运行：折射率，衡量一种材料把光减慢多少的量度。', '但这个数字有一道皱褶，而且是光学中最丰富多彩的一道：折射率轻微地取决于光的波长。', '在普通玻璃中，蓝光遇到的折射率比红光略高——所以蓝光减速稍多一点，在每个边界上弯曲得也稍强一点。', '让白光穿过棱镜，这点小差异在两个倾斜的面上复合：颜色扇形展开，红色最少，紫色最多，直到完整的光谱。', '这种扇形展开就是色散，它不是棱镜的把戏——任何一滴雨对阳光做的都是同一件事，这就是为什么天空能把光梳理成彩虹。', '在镜头内部，同样的扇形是缺陷：每种颜色弯曲的量略有不同，所以颜色无法共享一个焦点，边缘长出彩色条纹。', '玻璃制造商通过配对色散强度不同的玻璃来对抗它——一片冕牌元件和一片火石元件，一起把扇形合上。', '但请注意色散证明了什么，因为整个系列都建立在它之上：白光从来就不是单一的东西。', '它一直是所有颜色一起旅行，等待一次弯曲来把它们分拣出来。']]

PA = [["ਅਪਵਰਤਨ ਇੱਕੋ ਅੰਕ 'ਤੇ ਚੱਲਦਾ ਹੈ: ਅਪਵਰਤਨ ਸੂਚਕਾਂਕ, ਇਸ ਦਾ ਮਾਪ ਕਿ ਕੋਈ ਸਮੱਗਰੀ ਰੋਸ਼ਨੀ ਨੂੰ ਕਿੰਨਾ ਹੌਲੀ ਕਰਦੀ ਹੈ।", "ਪਰ ਉਸ ਅੰਕ ਵਿੱਚ ਇੱਕ ਸਿਲਵਟ ਹੈ, ਅਤੇ ਇਹ ਪ੍ਰਕਾਸ਼ ਵਿਗਿਆਨ ਵਿੱਚ ਸਭ ਤੋਂ ਰੰਗੀਨ ਹੈ: ਸੂਚਕਾਂਕ, ਥੋੜ੍ਹਾ ਜਿਹਾ, ਰੋਸ਼ਨੀ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।", "ਆਮ ਸ਼ੀਸ਼ੇ ਵਿੱਚ, ਨੀਲੀ ਰੋਸ਼ਨੀ ਨੂੰ ਲਾਲ ਰੋਸ਼ਨੀ ਨਾਲੋਂ ਥੋੜ੍ਹਾ ਉੱਚਾ ਸੂਚਕਾਂਕ ਮਿਲਦਾ ਹੈ — ਇਸ ਲਈ ਨੀਲੀ ਥੋੜ੍ਹੀ ਵੱਧ ਹੌਲੀ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਹਰ ਸੀਮਾ 'ਤੇ ਇਹ ਥੋੜ੍ਹੀ ਵੱਧ ਜ਼ੋਰ ਨਾਲ ਮੁੜਦੀ ਹੈ।", "ਚਿੱਟੀ ਰੋਸ਼ਨੀ ਨੂੰ ਕਿਸੇ ਪ੍ਰਿਜ਼ਮ ਵਿੱਚੋਂ ਲੰਘਾਓ ਅਤੇ ਛੋਟਾ ਜਿਹਾ ਫ਼ਰਕ ਦੋ ਝੁਕੀਆਂ ਸਤਹਾਂ 'ਤੇ ਮਿਲ ਜਾਂਦਾ ਹੈ: ਰੰਗ ਪੱਖੇ ਵਾਂਗ ਫੈਲ ਜਾਂਦੇ ਹਨ, ਲਾਲ ਸਭ ਤੋਂ ਘੱਟ, ਜਾਮਨੀ ਸਭ ਤੋਂ ਵੱਧ, ਪੂਰੇ ਸਪੈਕਟ੍ਰਮ ਤੱਕ।", 'ਇਹ ਫੈਲਾਅ ਫੈਲਾਅ (ਡਿਸਪਰਸ਼ਨ) ਹੈ, ਅਤੇ ਇਹ ਕੋਈ ਪ੍ਰਿਜ਼ਮ ਦੀ ਚਾਲ ਨਹੀਂ ਹੈ — ਇਹ ਉਹੀ ਹੈ ਜੋ ਕੋਈ ਵੀ ਮੀਂਹ ਦੀ ਬੂੰਦ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਨਾਲ ਕਰਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਅਸਮਾਨ ਰੋਸ਼ਨੀ ਨੂੰ ਸਤਰੰਗੀ ਪੀਂਘ ਵਿੱਚ ਛਾਂਟ ਸਕਦਾ ਹੈ।', "ਕਿਸੇ ਲੈਂਜ਼ ਦੇ ਅੰਦਰ, ਉਹੀ ਪੱਖਾ ਇੱਕ ਨੁਕਸ ਹੈ: ਹਰ ਰੰਗ ਥੋੜ੍ਹੀ ਵੱਖਰੀ ਮਾਤਰਾ ਵਿੱਚ ਮੁੜਦਾ ਹੈ, ਇਸ ਲਈ ਰੰਗ ਇੱਕੋ ਫੋਕਸ ਸਾਂਝਾ ਨਹੀਂ ਕਰ ਸਕਦੇ, ਅਤੇ ਕਿਨਾਰਿਆਂ 'ਤੇ ਰੰਗੀਨ ਝਾਲਰਾਂ ਉੱਗ ਆਉਂਦੀਆਂ ਹਨ।", 'ਸ਼ੀਸ਼ਾ ਬਣਾਉਣ ਵਾਲੇ ਇਸ ਨਾਲ ਵੱਖਰੀ ਫੈਲਾਅ ਸ਼ਕਤੀ ਵਾਲੇ ਸ਼ੀਸ਼ਿਆਂ ਨੂੰ ਜੋੜ ਕੇ ਲੜਦੇ ਹਨ — ਇੱਕ ਕ੍ਰਾਊਨ ਤੱਤ ਅਤੇ ਇੱਕ ਫਲਿੰਟ ਤੱਤ, ਪੱਖੇ ਨੂੰ ਮਿਲ ਕੇ ਬੰਦ ਮੋੜਦੇ ਹੋਏ।', "ਪਰ ਧਿਆਨ ਦਿਓ ਕਿ ਫੈਲਾਅ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਸਾਰੀ ਲੜੀ ਇਸ 'ਤੇ ਟਿਕੀ ਹੈ: ਚਿੱਟੀ ਰੋਸ਼ਨੀ ਕਦੇ ਇੱਕ ਚੀਜ਼ ਨਹੀਂ ਸੀ।", 'ਇਹ ਸਾਰੇ ਰੰਗ ਇਕੱਠੇ ਸਫ਼ਰ ਕਰ ਰਹੇ ਸਨ, ਕਿਸੇ ਮੋੜ ਦੀ ਉਡੀਕ ਵਿੱਚ ਜੋ ਉਨ੍ਹਾਂ ਨੂੰ ਛਾਂਟ ਦੇਵੇ।']]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)",
         "zh": "中文", "pa": "ਪੰਜਾਬੀ"}


ATEMPO = 0.92  # build_umbrella.py applies atempo=0.92 to every take


def _probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", p],
                       capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


def seg_durs():
    """Segment durations, computed analytically exactly as
    build_umbrella derives them (fitted take + TAIL_PAD). A built
    segment, when present, is only a cross-check."""
    ds = []
    for beat in range(1, len(panels.DISPLAY) + 1):
        a = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
        d = _probe(a) / ATEMPO + panels.TAIL_PAD.get(beat, 0.0)
        p = os.path.join(SEG, f"seg{beat}.mp4")
        if os.path.exists(p) and abs(_probe(p) - d) > 0.1:
            print(f"warning: out/seg/seg{beat}.mp4 is stale "
                  f"({_probe(p):.3f} vs analytic {d:.3f}); using analytic")
        ds.append(d)
    return ds


def srt_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def weight(lang, s):
    return len(s) if lang == "zh" else len(s.split())


def sent_chunks(sentence, lang):
    """Cues for ONE sentence, chunked by panels.cue_chunks. English uses
    the PIL line measure too, so its cues are identical to the burned
    portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return panels.cue_chunks(sentence, lang, measure)


def main():
    for lang, beats in LANGS.items():
        assert len(beats) == len(EN), lang
        for i, (a, b) in enumerate(zip(EN, beats)):
            if not b:
                continue  # translation pending for this beat
            assert len(a) == len(b), f"{lang} beat {i + 1}: {len(a)} vs {len(b)}"
    ds = seg_durs()
    stats = {}
    en_timed = []
    for lang, beats in LANGS.items():
        cues, t0, n = [], 0.0, 0
        for bi, sents in enumerate(beats):
            wins = panels.sentence_windows(
                bi, ds[bi] - panels.TAIL_PAD.get(bi + 1, 0.0))
            for si, s in enumerate(sents):
                chunks = sent_chunks(s, lang)
                w0, w1, _ = wins[si]
                if lang == "en":
                    bounds = panels.chunk_bounds(chunks, wins[si])
                else:
                    tot = sum(weight(lang, c) for c in chunks)
                    bounds, t = [], w0
                    for c in chunks:
                        d = (w1 - w0) * weight(lang, c) / tot
                        bounds.append((t, t + d))
                        t += d
                for (b0, b1), c in zip(bounds, chunks):
                    n += 1
                    cues.append(f"{n}\n{srt_time(t0 + b0)} --> "
                                f"{srt_time(t0 + b1)}\n{c}\n")
                    if lang == "en":
                        en_timed.append((t0 + b0, t0 + b1, c))
            t0 += ds[bi]
        with open(os.path.join(SUBS, f"dispersion.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "dispersion.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Dispersion: One Glass, Many Indices'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Dispersion? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
                 ""]
        for bi, sents in enumerate(LANGS[lang], 1):
            if not sents:
                continue  # translation pending — no placeholder text
            lines.append(f"## Beat {bi} — {titles[bi]}")
            lines.append('"' + " ".join(sents) + '"')
            lines.append("")
        with open(os.path.join(HERE, f"script.{lang}.md"), "w") as f:
            f.write("\n".join(lines))
    print("STATS", stats)


if __name__ == "__main__":
    main()
