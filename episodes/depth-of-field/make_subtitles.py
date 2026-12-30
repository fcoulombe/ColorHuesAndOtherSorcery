"""Subtitles for the an F-Number episode — What is Depth of Field?

Created Dec 20, 2026, with the episode (Ep54 of the 101-episode
order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/depth-of-field.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/depth-of-field.en.studio.srt (English, pre-shifted by the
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




FR = [
    [
        "L'épisode sur le nombre F a fixé la taille de la pupille qui rassemble la lumière ; cet épisode est ce que cette taille fait à la netteté en profondeur — le prix de l'ouverture, payé en mise au point, près et loin.",
        'La mise au point est un plan — exactement une distance est parfaitement nette.',
        "Devant et derrière, les points s'étalent en petits disques, et tant qu'un disque reste plus petit que ce que l'œil accepte comme un point, l'image se lit encore comme nette.",
        "Cette taille acceptée est le cercle de confusion ; l'étendue des distances dont les disques restent en dessous est la profondeur de champ.",
        "Fermez maintenant la pupille : une ouverture étroite n'admet qu'un mince cône de lumière de chaque point, et un mince cône reste étroit sur une longue distance de chaque côté du plan de mise au point — les disques grandissent lentement, le champ s'approfondit.",
        "Passez de F deux à F seize, et l'œil unique net d'un portrait devient un paysage net des pierres de premier plan à l'horizon.",
        "Le nombre F n'est pas la seule main sur ce cadran — les focales plus longues et les sujets plus proches amincissent le champ, les capteurs plus petits l'approfondissent — mais c'est la seule que le photographe peut bouger sans bouger.",
        'Le fond fondu de chaque portrait et la mise au point sans fin de chaque paysage sont ce cadran, tourné.',
        "La netteté elle-même est le sujet restant de l'épisode sur le nombre F — ses deux murs y attendent.",
    ],
]

ES = [
    [
        'El episodio del número F fijó el tamaño de la pupila que recoge la luz; este episodio es lo que ese tamaño le hace a la nitidez en profundidad —el precio de la abertura, pagado en foco, cerca y lejos.',
        'El foco es un plano —exactamente una distancia es perfectamente nítida.',
        'Delante y detrás de él, los puntos se untan en pequeños discos, y mientras un disco se mantenga más pequeño que lo que el ojo acepta como un punto, la imagen aún se lee como nítida.',
        'Ese tamaño aceptado es el círculo de confusión; el tramo de distancias cuyos discos se mantienen por debajo de él es la profundidad de campo.',
        'Ahora cierra la pupila: una abertura estrecha admite solo un cono delgado de luz de cada punto, y un cono delgado se mantiene estrecho durante un largo trecho a cada lado del plano de foco —los discos crecen despacio, el campo se profundiza.',
        'Pasa de F dos a F dieciséis, y el único ojo nítido de un retrato se convierte en un paisaje nítido desde las piedras del primer plano hasta el horizonte.',
        'El número F no es la única mano en este dial —las focales más largas y los sujetos más cercanos adelgazan el campo, los sensores más pequeños lo profundizan— pero es la única que el fotógrafo puede mover sin moverse.',
        'Cada fondo derretido de retrato y cada foco infinito de paisaje es este dial, girado.',
        'La nitidez misma es el tema restante del episodio del número F —sus dos paredes esperan allí.',
    ],
]

IT = [
    [
        "L'episodio sul numero F ha fissato la dimensione della pupilla che raccoglie la luce; questo episodio è ciò che quella dimensione fa alla nitidezza in profondità — il prezzo dell'apertura, pagato in fuoco, vicino e lontano.",
        'La messa a fuoco è un piano — esattamente una distanza è perfettamente nitida.',
        "Davanti e dietro, i punti si spalmano in piccoli dischi, e finché un disco resta più piccolo di ciò che l'occhio accetta come un punto, l'immagine si legge ancora come nitida.",
        "Quella dimensione accettata è il circolo di confusione; l'intervallo di distanze i cui dischi restano sotto di esso è la profondità di campo.",
        "Ora chiudi la pupilla: un'apertura stretta ammette solo un cono sottile di luce da ogni punto, e un cono sottile resta stretto per un lungo tratto da entrambi i lati del piano di fuoco — i dischi crescono lentamente, il campo si approfondisce.",
        "Passa da F due a F sedici, e l'unico occhio nitido di un ritratto diventa un paesaggio nitido dalle pietre in primo piano all'orizzonte.",
        "Il numero F non è l'unica mano su questo quadrante — focali più lunghe e soggetti più vicini assottigliano il campo, sensori più piccoli lo approfondiscono — ma è l'unica che il fotografo può muovere senza muoversi.",
        'Ogni sfondo sciolto di ritratto e ogni fuoco infinito di paesaggio è questo quadrante, girato.',
        "La nitidezza stessa è il soggetto restante dell'episodio sul numero F — i suoi due muri aspettano lì.",
    ],
]

PT_BR = [
    [
        'O episódio do número f fixou o tamanho da pupila que coleta a luz; este episódio é o que esse tamanho faz à nitidez em profundidade — o preço da abertura, pago em foco, perto e longe.',
        'O foco é um plano — exatamente uma distância é perfeitamente nítida.',
        'Na frente dele e atrás dele, os pontos se espalham em pequenos discos, e enquanto um disco ficar menor do que o que o olho aceita como um ponto, a imagem ainda se lê como nítida.',
        'Esse tamanho aceito é o círculo de confusão; o intervalo de distâncias cujos discos ficam abaixo dele é a profundidade de campo.',
        'Agora feche a pupila: uma abertura estreita admite apenas um cone fino de luz de cada ponto, e um cone fino permanece estreito por um longo caminho de cada lado do plano de foco — os discos crescem devagar, o campo se aprofunda.',
        'Passe de f/2 para f/16, e o único olho nítido de um retrato se torna uma paisagem nítida das pedras do primeiro plano ao horizonte.',
        'O número f não é a única mão neste mostrador — distâncias focais mais longas e assuntos mais próximos afinam o campo, sensores menores o aprofundam — mas é a única que o fotógrafo pode mover sem se mover.',
        'Cada fundo derretido de retrato e cada foco infinito de paisagem é este mostrador, girado.',
        'A nitidez em si é o assunto restante do episódio do número f — suas duas paredes esperam lá.',
    ],
]

PT_PT = [
    [
        'O episódio do número f fixou o tamanho da pupila que coleta a luz; este episódio é o que esse tamanho faz à nitidez em profundidade — o preço da abertura, pago em foco, perto e longe.',
        'O foco é um plano — exatamente uma distância é perfeitamente nítida.',
        'Na frente dele e atrás dele, os pontos espalham-se em pequenos discos, e enquanto um disco ficar menor do que o que o olho aceita como um ponto, a imagem ainda se lê como nítida.',
        'Esse tamanho aceite é o círculo de confusão; o intervalo de distâncias cujos discos ficam abaixo dele é a profundidade de campo.',
        'Agora feche a pupila: uma abertura estreita admite apenas um cone fino de luz de cada ponto, e um cone fino permanece estreito por um longo caminho de cada lado do plano de foco — os discos crescem devagar, o campo aprofunda-se.',
        'Passe de f/2 para f/16, e o único olho nítido de um retrato torna-se uma paisagem nítida das pedras do primeiro plano ao horizonte.',
        'O número f não é a única mão neste mostrador — distâncias focais mais longas e assuntos mais próximos afinam o campo, sensores menores aprofundam-no — mas é a única que o fotógrafo pode mover sem se mover.',
        'Cada fundo derretido de retrato e cada foco infinito de paisagem é este mostrador, rodado.',
        'A nitidez em si é o assunto restante do episódio do número f — as suas duas paredes esperam lá.',
    ],
]

ZH = [
    [
        'f 数那一集设定了收集光的瞳孔大小；这一集讲那个大小对纵深锐度的作用——光圈的代价，以对焦支付，近处和远处。',
        '对焦是一个平面——恰好一个距离是完美锐利的。',
        '在它前面和后面，点会涂抹成小圆盘，而只要圆盘比眼睛接受为一个点的尺寸更小，画面仍读作锐利。',
        '那个被接受的尺寸就是弥散圆；圆盘保持在它之下的距离跨度就是景深。',
        '现在收小瞳孔：窄开口只接纳来自每个点的细光锥，而细光锥在对焦平面两侧很长一段距离内保持狭窄——圆盘增长缓慢，景深加深。',
        '从 f/2 收到 f/16，肖像中唯一锐利的眼睛变成从前景石头到地平线都锐利的风景。',
        'f 数不是这个表盘上唯一的手——更长的焦距和更近的主体使景深变薄，更小的传感器使它加深——但它是摄影师唯一不用移动就能移动的那个。',
        '每张肖像融化的背景和每片风景无尽的对焦，都是这个表盘，被转动了。',
        '锐度本身是 f 数那一集剩下的主题——它的两堵墙在那里等待。',
    ],
]

PA = [
    [
        'ਐਫ-ਨੰਬਰ ਐਪੀਸੋਡ ਨੇ ਰੋਸ਼ਨੀ ਇਕੱਠੀ ਕਰਨ ਵਾਲੀ ਪੁਤਲੀ ਦਾ ਆਕਾਰ ਤੈਅ ਕੀਤਾ; ਇਹ ਐਪੀਸੋਡ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਆਕਾਰ ਡੂੰਘਾਈ ਵਿੱਚ ਤਿੱਖਾਪਨ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ — ਅਪਰਚਰ ਦੀ ਕੀਮਤ, ਫੋਕਸ ਵਿੱਚ ਅਦਾ ਕੀਤੀ, ਨੇੜੇ ਅਤੇ ਦੂਰ।',
        "ਫੋਕਸ ਇੱਕ ਤਲ ਹੈ — ਬਿਲਕੁਲ ਇੱਕ ਦੂਰੀ ਸੰਪੂਰਨ ਤੌਰ 'ਤੇ ਤਿੱਖੀ ਹੈ।",
        'ਇਸ ਦੇ ਸਾਹਮਣੇ ਅਤੇ ਇਸ ਦੇ ਪਿੱਛੇ, ਬਿੰਦੂ ਛੋਟੀਆਂ ਡਿਸਕਾਂ ਵਿੱਚ ਧੁੰਦਲੇ ਹੋ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਜਦੋਂ ਤੱਕ ਇੱਕ ਡਿਸਕ ਉਸ ਤੋਂ ਛੋਟੀ ਰਹਿੰਦੀ ਹੈ ਜੋ ਅੱਖ ਇੱਕ ਬਿੰਦੂ ਵਜੋਂ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ, ਤਸਵੀਰ ਅਜੇ ਵੀ ਤਿੱਖੀ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ।',
        'ਉਹ ਸਵੀਕਾਰ ਕੀਤਾ ਆਕਾਰ ਉਲਝਣ ਦਾ ਚੱਕਰ ਹੈ; ਦੂਰੀਆਂ ਦਾ ਉਹ ਫ਼ਾਸਲਾ ਜਿਨ੍ਹਾਂ ਦੀਆਂ ਡਿਸਕਾਂ ਇਸ ਦੇ ਹੇਠਾਂ ਰਹਿੰਦੀਆਂ ਹਨ ਉਹ ਖੇਤਰ ਦੀ ਡੂੰਘਾਈ ਹੈ।',
        'ਹੁਣ ਪੁਤਲੀ ਨੂੰ ਬੰਦ ਕਰੋ: ਇੱਕ ਤੰਗ ਖੁੱਲ੍ਹਣ ਹਰ ਬਿੰਦੂ ਤੋਂ ਰੋਸ਼ਨੀ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਪਤਲਾ ਸ਼ੰਕੂ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਪਤਲਾ ਸ਼ੰਕੂ ਫੋਕਸ ਤਲ ਦੇ ਦੋਵਾਂ ਪਾਸੇ ਲੰਬੇ ਰਸਤੇ ਤੱਕ ਤੰਗ ਰਹਿੰਦਾ ਹੈ — ਡਿਸਕਾਂ ਹੌਲੀ-ਹੌਲੀ ਵਧਦੀਆਂ ਹਨ, ਖੇਤਰ ਡੂੰਘਾ ਹੁੰਦਾ ਹੈ।',
        'ਐਫ/2 ਤੋਂ ਐਫ/16 ਤੱਕ ਰੁਕੋ, ਅਤੇ ਇੱਕ ਪੋਰਟਰੇਟ ਦੀ ਇੱਕੋ ਤਿੱਖੀ ਅੱਖ ਇੱਕ ਲੈਂਡਸਕੇਪ ਬਣ ਜਾਂਦੀ ਹੈ ਜੋ ਅਗਲੇ ਪੱਥਰਾਂ ਤੋਂ ਹੋਰਾਈਜ਼ਨ ਤੱਕ ਤਿੱਖਾ ਹੈ।',
        "ਐਫ-ਨੰਬਰ ਇਸ ਡਾਇਲ 'ਤੇ ਇਕੱਲਾ ਹੱਥ ਨਹੀਂ ਹੈ — ਲੰਬੀਆਂ ਫੋਕਲ ਲੰਬਾਈਆਂ ਅਤੇ ਨੇੜੇ ਦੇ ਵਿਸ਼ੇ ਖੇਤਰ ਨੂੰ ਪਤਲਾ ਕਰਦੇ ਹਨ, ਛੋਟੇ ਸੈਂਸਰ ਇਸ ਨੂੰ ਡੂੰਘਾ ਕਰਦੇ ਹਨ — ਪਰ ਇਹ ਇਕੱਲਾ ਹੈ ਜੋ ਫੋਟੋਗ੍ਰਾਫਰ ਬਿਨਾਂ ਹਿੱਲੇ ਹਿਲਾ ਸਕਦਾ ਹੈ।",
        'ਹਰ ਪੋਰਟਰੇਟ ਦਾ ਪਿਘਲਿਆ ਪਿਛੋਕੜ ਅਤੇ ਹਰ ਲੈਂਡਸਕੇਪ ਦਾ ਬੇਅੰਤ ਫੋਕਸ ਇਹੀ ਡਾਇਲ ਹੈ, ਘੁੰਮਿਆ ਹੋਇਆ।',
        'ਤਿੱਖਾਪਨ ਖੁਦ ਐਫ-ਨੰਬਰ ਐਪੀਸੋਡ ਦਾ ਬਾਕੀ ਵਿਸ਼ਾ ਹੈ — ਇਸ ਦੀਆਂ ਦੋ ਕੰਧਾਂ ਉੱਥੇ ਉਡੀਕ ਕਰਦੀਆਂ ਹਨ।',
    ],
]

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
        with open(os.path.join(SUBS, f"depth-of-field.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "depth-of-field.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Depth of Field: What the Aperture Does to Sharpness in Depth'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Depth of Field? ({NAMES[lang]})",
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
