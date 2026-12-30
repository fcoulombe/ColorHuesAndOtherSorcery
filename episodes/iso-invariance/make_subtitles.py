"""Subtitles for the ISO Invariance episode — What is ISO Invariance?

Created Dec 20, 2026, with the episode (Ep55 of the 88-episode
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

Outputs: subtitles/iso.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/iso.en.studio.srt (English, pre-shifted by the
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
 ["La sensibilité d'un capteur ne change elle-même jamais.", "Les photons sont comptés d'abord, par l'ouverture et l'obturateur ; le cadran I S O parle après : c'est simplement du gain, une amplification appliquée après le comptage, éclaircissant un signal déjà fixé.", "Et le bruit dans ce signal appartient à la lumière qui l'a fait, non au cadran."],
 ["Suivez cette logique et une étrange affirmation en tombe — vraie, pour l'essentiel.", "Si le bruit de l'appareil est assez petit, alors passé un certain réglage le cadran cesse d'importer : photographiez à I S O huit cents et éclaircissez le fichier après coup, ou photographiez à six mille quatre cents — les ombres sortent pareilles, parce que les deux fichiers contiennent les mêmes photons et le même vacillement, amplifiés à des endroits différents.", "C'est l'invariance I S O.", "Tenez-la précisément, car elle est débattue pour une raison : c'est une propriété de la conception de lecture d'un capteur, pas une loi de la nature.", "Elle ne tient pas à l'I S O de base sur beaucoup d'appareils, où le gain interne gagne, et l'endroit où un capteur bascule est une mesure, pas une promesse.", "Certains capteurs refusent de choisir : le double I S O natif construit deux circuits de lecture, chacun avec son gain propre — les deux natifs d'une caméra de cinéma siègent à huit cents et à cinq mille — de sorte que la voie haute redémarre au lieu d'amplifier le bruit de la voie basse.", "Et le monde du cinéma réétiquette le cadran honnêtement : E I, l'indice d'exposition — une cote que vous choisissez, disant au posemètre et au moniteur où placer l'exposition autour d'une sensibilité qui ne change jamais.", "Les photographes de film ont inventé cette honnêteté aussi : coter le rouleau à un nombre que la boîte n'a jamais revendiqué, et régler la différence dans le révélateur."],
]
ES = [
 ['La sensibilidad de un sensor nunca cambia en sí misma.', 'Los fotones se cuentan primero, por la apertura y el obturador; el dial I S O habla después: es simplemente ganancia, amplificación aplicada tras el conteo, aclarando una señal ya fijada.', 'Y el ruido en esa señal pertenece a la luz que la hizo, no al dial.'],
 ['Sigue esa lógica y cae una afirmación extraña — en su mayor parte verdadera.', 'Si el ruido de la cámara es lo bastante pequeño, pasado cierto ajuste el dial deja de importar: dispara a I S O ochocientos y aclara el archivo después, o dispara a seis mil cuatrocientos — las sombras salen iguales, porque ambos archivos contienen los mismos fotones y la misma oscilación, amplificados en lugares distintos.', 'Eso es la invariancia I S O.', 'Sostenla con precisión, porque se discute por una razón: es una propiedad del diseño de lectura de un sensor, no una ley de la naturaleza.', 'No se sostiene en el I S O base en muchas cámaras, donde gana la ganancia interna, y dónde cruza un sensor es una medición, no una promesa.', 'Algunos sensores se niegan a elegir: el doble I S O nativo construye dos circuitos de lectura, cada uno con su ganancia limpia — los dos nativos de una cámara de cine están en ochocientos y cinco mil — de modo que el camino alto reinicia en lugar de amplificar el ruido del camino bajo.', 'Y el mundo del cine reetiqueta el dial con honestidad: E I, índice de exposición — una clasificación que eliges, que dice al fotómetro y al monitor dónde colocar la exposición alrededor de una sensibilidad que nunca cambia.', 'Los fotógrafos de película inventaron esa honestidad también: clasificar el rollo con un número que la caja nunca reclamó, y saldar la diferencia en el revelador.'],
]
IT = [
 ['La sensibilità di un sensore non cambia mai in sé.', 'I fotoni sono contati prima, da diaframma e otturatore; il quadrante I S O parla dopo: è semplicemente guadagno, amplificazione applicata dopo il conteggio, che schiarisce un segnale già fissato.', "E il rumore in quel segnale appartiene alla luce che l'ha fatto, non al quadrante."],
 ["Segui quella logica e ne cade un'affermazione strana — vera, per lo più.", 'Se il rumore della fotocamera è abbastanza piccolo, allora oltre una certa impostazione il quadrante smette di contare: scatta a I S O ottocento e schiarisci il file dopo, o scatta a seimilaquattrocento — le ombre escono uguali, perché entrambi i file contengono gli stessi fotoni e la stessa oscillazione, amplificati in posti diversi.', "È l'invarianza I S O.", 'Tienila con precisione, perché se ne discute per una ragione: è una proprietà del progetto di lettura di un sensore, non una legge di natura.', "Non vale all'I S O base su molte fotocamere, dove vince il guadagno interno, e dove un sensore attraversa è una misura, non una promessa.", 'Alcuni sensori rifiutano di scegliere: il doppio I S O nativo costruisce due circuiti di lettura, ciascuno con il suo guadagno pulito — i due nativi di una cinepresa stanno a ottocento e cinquemila — così la via alta riparte invece di amplificare il rumore della via bassa.', "E il mondo del cinema rietichetta il quadrante onestamente: E I, indice di esposizione — una classificazione che scegli, che dice all'esposimetro e al monitor dove piazzare l'esposizione intorno a una sensibilità che non cambia mai.", "Anche i fotografi su pellicola hanno inventato quell'onestà: classificare il rullino a un numero che la scatola non ha mai rivendicato, e saldare la differenza nello sviluppo."],
]

PT_BR = [
 ['A sensibilidade de um sensor nunca muda em si mesma.', 'Os fótons são contados primeiro, pela abertura e pelo obturador; o seletor ISO fala depois: é simplesmente ganho, amplificação aplicada depois da contagem, clareando um sinal já fixado.', 'E o ruído nesse sinal pertence à luz que o fez, não ao seletor.'],
 ['Siga essa lógica e cai uma afirmação estranha — verdadeira, na maior parte.', 'Se o ruído da câmera for pequeno o bastante, então além de certo ajuste o seletor para de importar: fotografe em ISO oitocentos e clareie o arquivo depois, ou fotografe em seis mil e quatrocentos — as sombras saem iguais, porque ambos os arquivos contêm os mesmos fótons e a mesma oscilação, amplificados em lugares diferentes.', 'Isso é a invariância ISO.', 'Segure-a com precisão, porque ela é debatida por um motivo: é uma propriedade do projeto de leitura de um sensor, não uma lei da natureza.', 'Ela não se sustenta no ISO base em muitas câmeras, onde o ganho interno vence, e onde um sensor cruza é uma medição, não uma promessa.', 'Alguns sensores se recusam a escolher: o ISO nativo duplo constrói dois circuitos de leitura, cada um com seu ganho limpo — os dois nativos de uma câmera de cinema ficam em oitocentos e cinco mil — de modo que o caminho alto reinicia em vez de amplificar o ruído do caminho baixo.', 'E o mundo do cinema reetiqueta o seletor com honestidade: EI, índice de exposição — uma classificação que você escolhe, dizendo ao fotômetro e ao monitor onde colocar a exposição em torno de uma sensibilidade que nunca muda.', 'Os fotógrafos de filme inventaram essa honestidade também: classificar o rolo com um número que a caixa nunca reivindicou, e acertar a diferença no revelador.'],
]
PT_PT = [[s.replace("elétrons", "eletrões").replace("eletrón", "eletrão").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
ZH = [
 ['传感器的灵敏度本身永不改变。', '光子先被计数，由光圈与快门决定；ISO 刻度盘随后才说话：它只是增益，是在计数之后施加的放大，把一个已经固定的信号提亮。', '而那个信号中的噪声属于制造它的光，不属于刻度盘。'],
 ['顺着这个逻辑，一个奇怪的论断掉落出来——大体上是真的。', '如果相机的噪声足够小，那么超过某个设置，刻度盘就不再重要：在 ISO 八百拍摄并在后期把文件提亮，或在六千四百拍摄——阴影出来是一样的，因为两个文件包含相同的光子和相同的摆动，只是在不同位置被放大。', '那就是 ISO 不变性。', '请精确地持有它，因为它被争论是有原因的：它是传感器读出设计的一种属性，而不是一条自然定律。', '它在许多相机的基础 ISO 处并不成立，那里机内增益胜出，而一个传感器在哪里跨越是一个测量，不是一个承诺。', '有些传感器拒绝选择：双原生 ISO 构建了两套读出电路，各有其干净的增益——一台电影机的两个原生值在八百和五千——于是高路重新开始，而不是放大低路的噪声。', '而电影界诚实地重新标记这个刻度盘：EI，曝光指数——一个你选择的评级，告诉测光表和监视器把曝光放在一个永不改变的灵敏度周围的什么位置。', '胶片摄影师也发明了这种诚实：给胶卷定一个盒子从未声称的数字，并在显影液里结清差额。'],
]
PA = [
 ['ਸੈਂਸਰ ਦੀ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਆਪ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ।', 'ਫੋਟੋਨ ਪਹਿਲਾਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਅਪਰਚਰ ਅਤੇ ਸ਼ਟਰ ਦੁਆਰਾ; ISO ਡਾਇਲ ਬਾਅਦ ਵਿੱਚ ਬੋਲਦਾ ਹੈ: ਇਹ ਸਿਰਫ਼ ਗੇਨ ਹੈ, ਗਿਣਤੀ ਤੋਂ ਬਾਅਦ ਲਗਾਈ ਗਈ ਵਾਧਾ-ਸ਼ਕਤੀ, ਇੱਕ ਪਹਿਲਾਂ ਤੋਂ ਨਿਸ਼ਚਿਤ ਸਿਗਨਲ ਨੂੰ ਚਮਕਾਉਂਦੀ ਹੈ।', 'ਅਤੇ ਉਸ ਸਿਗਨਲ ਵਿੱਚ ਸ਼ੋਰ ਉਸ ਰੋਸ਼ਨੀ ਦਾ ਹੈ ਜਿਸਨੇ ਉਸਨੂੰ ਬਣਾਇਆ, ਡਾਇਲ ਦਾ ਨਹੀਂ।'],
 ['ਉਸ ਤਰਕ ਦਾ ਪਿੱਛਾ ਕਰੋ ਅਤੇ ਇੱਕ ਅਜੀਬ ਦਾਅਵਾ ਡਿੱਗਦਾ ਹੈ — ਜ਼ਿਆਦਾਤਰ ਸੱਚ।', "ਜੇ ਕੈਮਰੇ ਦਾ ਸ਼ੋਰ ਕਾਫ਼ੀ ਛੋਟਾ ਹੈ, ਤਾਂ ਕਿਸੇ ਸੈਟਿੰਗ ਤੋਂ ਬਾਅਦ ਡਾਇਲ ਮਾਇਨੇ ਰੱਖਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ: ISO ਅੱਠ ਸੌ 'ਤੇ ਸ਼ੂਟ ਕਰੋ ਅਤੇ ਫਾਈਲ ਨੂੰ ਬਾਅਦ ਵਿੱਚ ਚਮਕਾਓ, ਜਾਂ ਛੇ ਹਜ਼ਾਰ ਚਾਰ ਸੌ 'ਤੇ ਸ਼ੂਟ ਕਰੋ — ਪਰਛਾਵੇਂ ਇੱਕੋ ਜਿਹੇ ਨਿਕਲਦੇ ਹਨ, ਕਿਉਂਕਿ ਦੋਵੇਂ ਫਾਈਲਾਂ ਵਿੱਚ ਇੱਕੋ ਫੋਟੋਨ ਅਤੇ ਇੱਕੋ ਹਿੱਲਣਾ ਹੈ, ਵੱਖ-ਵੱਖ ਥਾਵਾਂ 'ਤੇ ਵਧਾਇਆ ਹੋਇਆ।", 'ਇਹ ISO ਅਸਥਿਰਤਾ-ਰਹਿਤਤਾ ਹੈ।', "ਇਸਨੂੰ ਸਟੀਕਤਾ ਨਾਲ ਫੜੋ, ਕਿਉਂਕਿ ਇਸ 'ਤੇ ਇੱਕ ਕਾਰਨ ਕਰਕੇ ਬਹਿਸ ਹੁੰਦੀ ਹੈ: ਇਹ ਸੈਂਸਰ ਦੇ ਰੀਡਆਊਟ ਡਿਜ਼ਾਈਨ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ, ਕੁਦਰਤ ਦਾ ਨਿਯਮ ਨਹੀਂ।", "ਇਹ ਬਹੁਤ ਸਾਰੇ ਕੈਮਰਿਆਂ 'ਤੇ ਬੇਸ ISO 'ਤੇ ਨਹੀਂ ਟਿਕਦਾ, ਜਿੱਥੇ ਕੈਮਰੇ ਦੇ ਅੰਦਰ ਦਾ ਗੇਨ ਜਿੱਤਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਸੈਂਸਰ ਕਿੱਥੇ ਪਾਰ ਕਰਦਾ ਹੈ ਇਹ ਇੱਕ ਮਾਪ ਹੈ, ਵਾਅਦਾ ਨਹੀਂ।", "ਕੁਝ ਸੈਂਸਰ ਚੁਣਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦੇ ਹਨ: ਦੋਹਰਾ ਨੇਟਿਵ ISO ਦੋ ਰੀਡਆਊਟ ਸਰਕਟ ਬਣਾਉਂਦਾ ਹੈ, ਹਰ ਇੱਕ ਆਪਣੇ ਸਾਫ਼ ਗੇਨ ਨਾਲ — ਇੱਕ ਸਿਨੇਮਾ ਕੈਮਰੇ ਦੇ ਦੋ ਨੇਟਿਵ ਅੱਠ ਸੌ ਅਤੇ ਪੰਜ ਹਜ਼ਾਰ 'ਤੇ ਬੈਠਦੇ ਹਨ — ਇਸ ਲਈ ਉੱਚਾ ਰਸਤਾ ਹੇਠਲੇ ਰਸਤੇ ਦੇ ਸ਼ੋਰ ਨੂੰ ਵਧਾਉਣ ਦੀ ਬਜਾਏ ਮੁੜ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।", 'ਅਤੇ ਸਿਨੇਮਾ ਸੰਸਾਰ ਡਾਇਲ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਮੁੜ ਲੇਬਲ ਕਰਦਾ ਹੈ: EI, ਐਕਸਪੋਜ਼ਰ ਇੰਡੈਕਸ — ਇੱਕ ਰੇਟਿੰਗ ਜੋ ਤੁਸੀਂ ਚੁਣਦੇ ਹੋ, ਮੀਟਰ ਅਤੇ ਮਾਨੀਟਰ ਨੂੰ ਦੱਸਦੀ ਹੈ ਕਿ ਐਕਸਪੋਜ਼ਰ ਨੂੰ ਇੱਕ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਕਿੱਥੇ ਰੱਖਣਾ ਹੈ ਜੋ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ।', "ਫਿਲਮ ਸ਼ੂਟਰਾਂ ਨੇ ਉਹ ਇਮਾਨਦਾਰੀ ਵੀ ਕੱਢੀ: ਰੋਲ ਨੂੰ ਉਸ ਅੰਕ 'ਤੇ ਰੇਟ ਕਰੋ ਜਿਸਦਾ ਡੱਬੇ ਨੇ ਕਦੇ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ, ਅਤੇ ਫਰਕ ਡਿਵੈਲਪਰ ਵਿੱਚ ਨਿਪਟਾਓ।"],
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
        with open(os.path.join(SUBS, f"iso-invariance.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "iso-invariance.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Facts the Claim Stands On',
              2: 'Invariance, Second Natives, and the Honest Relabel'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is ISO Invariance? ({NAMES[lang]})",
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
