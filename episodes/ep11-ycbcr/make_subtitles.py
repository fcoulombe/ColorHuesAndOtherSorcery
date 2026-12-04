#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 11 — What is YCbCr?, 7 languages.

English sentences come from panels.DISPLAY. Translations are sentence-aligned
1:1 with the English (same sentences, same order, same beat structure), using
i18n/glossary.md renderings for core terms (color space) and keeping Y′CbCr,
BT.601, 4:4:4 / 4:2:2 / 4:2:0 and FourCC symbolic in every language. Timing:
within each beat, every sentence gets a share of the beat's final segment
duration proportional to its word count (character count for zh) — the
word-share method of panels.write_ass, one cue per sentence. Beat offsets are
cumulative segment durations from the plain episode build.

Outputs: script.<lang>.md for fr/es/it/pt/zh/pa and
subtitles/ep11-ycbcr.<lang>.srt for all 7 languages (en included).

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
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
ATEMPO = 0.92


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    ["Le RGB stocke la luminosité trois fois, une fois dans chaque canal.",
     "Pour la vidéo, c'est du gaspillage.",
     "Le Y′CbCr est une famille d'espaces de couleur utilisés dans les pipelines vidéo et photo, dans le JPEG, le MPEG, le DVB et le Blu-ray.",
     "Il sépare la luminosité de la couleur, en un canal de luminosité et deux canaux de couleur.",
     "Une fois séparés, la couleur peut être stockée à moindre coût, et l'image reste fidèle."],
    ["Le Y′CbCr n'a pas été inventé pour les ordinateurs.",
     "Il a été inventé pour la télévision, et la télévision avait un problème.",
     "Des millions de postes noir et blanc étaient déjà dans les foyers, et les nouvelles émissions en couleur devaient quand même fonctionner dessus.",
     "Les ingénieurs ont donc divisé l'image en deux : un signal portant la luminosité seule, que les anciens postes pouvaient afficher, et un second signal, beaucoup plus étroit, ne portant que la couleur.",
     "Les ondes étaient précieuses, et l'œil se soucie bien plus des détails de luminosité que des détails de couleur, donc la couleur a eu les restes.",
     "Le PAL a appelé sa division YUV.",
     "Le NTSC a appelé la sienne YIQ.",
     "Quand la vidéo est devenue numérique, cette même division a été numérisée.",
     "C'est le Y′CbCr."],
    ["Alors, pourquoi cette transformation permet-elle une telle économie ?",
     "En RGB, les trois canaux sont fortement corrélés : l'essentiel de ce que dit le vert, le rouge et le bleu le disent déjà.",
     "La luminosité est stockée trois fois, et cette répétition, c'est la redondance.",
     "La transformation dépense les bits de façon inégale.",
     "La luminosité est concentrée dans Y prime, une seule fois, à pleine précision, et Cb et Cr ne portent que ce qui reste : les différences de couleur.",
     "C'est dans le détail des couleurs que se cache l'économie.",
     "L'œil ne peut pas séparer le détail fin des couleurs, ni les coins extrêmes saturés sur lesquels le RGB dépensait ses codes.",
     "Reconvertissez en RGB, et l'aller-retour ne montre son coût qu'à un seul endroit : les bords entre les couleurs.",
     "Vingt-quatre bits par pixel deviennent environ douze.",
     "La prochaine fois, nous démonterons la conversion elle-même."],
]

ES = [
    ["El RGB almacena el brillo tres veces, una en cada canal.",
     "Para el vídeo, eso es un desperdicio.",
     "Y′CbCr es una familia de espacios de color usados en las cadenas de vídeo y fotografía, en JPEG, MPEG, DVB y Blu-ray.",
     "Separa el brillo del color, en un canal de brillo y dos canales de color.",
     "Una vez separados, el color puede almacenarse más barato, y la imagen sigue viéndose bien."],
    ["Y′CbCr no se inventó para los ordenadores.",
     "Se inventó para la televisión, y la televisión tenía un problema.",
     "Millones de aparatos en blanco y negro ya estaban en los hogares, y las nuevas emisiones en color aún tenían que funcionar en ellos.",
     "Así que los ingenieros dividieron la imagen en dos: una señal que llevaba solo el brillo, que los aparatos antiguos podían mostrar, y una segunda señal, mucho más estrecha, que llevaba solo el color.",
     "Las ondas eran preciosas, y el ojo se preocupa mucho más por el detalle de brillo que por el detalle de color, así que el color se quedó con las sobras.",
     "PAL llamó a su división YUV.",
     "NTSC llamó a la suya YIQ.",
     "Cuando el vídeo se hizo digital, esa misma división se digitalizó.",
     "Eso es Y′CbCr."],
    ["¿Y por qué ahorra algo esta transformación?",
     "En RGB, los tres canales están fuertemente correlacionados: casi todo lo que dice el verde, el rojo y el azul ya lo están diciendo.",
     "El brillo se almacena tres veces, y esa repetición es la redundancia.",
     "La transformación gasta los bits de forma desigual.",
     "El brillo se concentra en la Y prima, una sola vez, con precisión completa, y Cb y Cr llevan solo lo que queda: las diferencias de color.",
     "El detalle de color es donde se esconde el ahorro.",
     "El ojo no puede separar el detalle fino de color, ni las esquinas extremas saturadas en las que RGB gastaba códigos.",
     "Convierte de vuelta a RGB, y el viaje de ida y vuelta muestra su coste en un solo lugar: los bordes entre colores.",
     "Veinticuatro bits por píxel se convierten en unos doce.",
     "La próxima vez, desarmaremos la conversión misma."],
]

IT = [
    ["L'RGB memorizza la luminosità tre volte, una per ogni canale.",
     "Per il video, è uno spreco.",
     "Y′CbCr è una famiglia di spazi colore usati nelle pipeline video e fotografiche, in JPEG, MPEG, DVB e Blu-ray.",
     "Separa la luminosità dal colore, in un canale di luminosità e due canali di colore.",
     "Una volta separati, il colore può essere memorizzato a minor costo, e l'immagine resta corretta."],
    ["Y′CbCr non è stato inventato per i computer.",
     "È stato inventato per la televisione, e la televisione aveva un problema.",
     "Milioni di apparecchi in bianco e nero erano già nelle case, e le nuove trasmissioni a colori dovevano comunque funzionare su di essi.",
     "Così gli ingegneri hanno diviso l'immagine in due: un segnale che portava solo la luminosità, che i vecchi apparecchi potevano mostrare, e un secondo segnale, molto più stretto, che portava solo il colore.",
     "Le onde radio erano preziose, e l'occhio tiene molto più ai dettagli di luminosità che ai dettagli di colore, quindi il colore ha avuto gli scarti.",
     "Il PAL ha chiamato la sua divisione YUV.",
     "L'NTSC ha chiamato la sua YIQ.",
     "Quando il video è diventato digitale, quella stessa divisione è stata digitalizzata.",
     "Quello è Y′CbCr."],
    ["Allora, perché questa rimappatura permette un simile risparmio?",
     "In RGB, i tre canali sono fortemente correlati: quasi tutto ciò che dice il verde, il rosso e il blu lo stanno già dicendo.",
     "La luminosità viene memorizzata tre volte, e quella ripetizione è la ridondanza.",
     "La rimappatura spende i bit in modo diseguale.",
     "La luminosità viene concentrata nella Y primo, una sola volta, a piena precisione, e Cb e Cr portano solo ciò che resta: le differenze di colore.",
     "È nel dettaglio del colore che si nasconde il risparmio.",
     "L'occhio non può separare il dettaglio fine del colore, né gli angoli estremi saturi su cui l'RGB spendeva i suoi codici.",
     "Riconverti in RGB, e il viaggio di andata e ritorno mostra il suo costo in un solo punto: i bordi tra i colori.",
     "Ventiquattro bit per pixel diventano circa dodici.",
     "La prossima volta, smonteremo la conversione stessa."],
]

PT = [
    ["O RGB guarda o brilho três vezes, uma em cada canal.",
     "Para vídeo, isso é um desperdício.",
     "Y′CbCr é uma família de espaços de cor usados nas cadeias de vídeo e fotografia, em JPEG, MPEG, DVB e Blu-ray.",
     "Ele separa o brilho da cor, num canal de brilho e dois canais de cor.",
     "Depois de separados, a cor pode ser guardada de forma mais barata, e a imagem continua correta."],
    ["O Y′CbCr não foi inventado para os computadores.",
     "Foi inventado para a televisão, e a televisão tinha um problema.",
     "Milhões de aparelhos a preto e branco já estavam nas casas das pessoas, e as novas emissões a cores ainda tinham de funcionar neles.",
     "Por isso, os engenheiros dividiram a imagem em duas: um sinal que transportava apenas o brilho, que os aparelhos antigos podiam mostrar, e um segundo sinal, muito mais estreito, que transportava apenas a cor.",
     "As ondas eram preciosas, e o olho preocupa-se muito mais com o detalhe de brilho do que com o detalhe de cor, por isso a cor ficou com as sobras.",
     "O PAL chamou à sua divisão YUV.",
     "O NTSC chamou à sua YIQ.",
     "Quando o vídeo se tornou digital, essa mesma divisão foi digitalizada.",
     "Isso é o Y′CbCr."],
    ["Então, porque é que esta remapeação poupa tanto?",
     "Em RGB, os três canais estão fortemente correlacionados: quase tudo o que o verde diz, o vermelho e o azul já o estão a dizer.",
     "O brilho é guardado três vezes, e essa repetição é a redundância.",
     "A remapeação gasta os bits de forma desigual.",
     "O brilho é concentrado no Y prima, uma só vez, com precisão total, e Cb e Cr transportam apenas o que resta: as diferenças de cor.",
     "É no detalhe da cor que se esconde a poupança.",
     "O olho não consegue separar o detalhe fino da cor, nem os cantos extremos saturados onde o RGB gastava códigos.",
     "Converta de volta para RGB, e a ida e volta mostra o seu custo num só lugar: as fronteiras entre as cores.",
     "Vinte e quatro bits por pixel tornam-se cerca de doze.",
     "Da próxima vez, vamos desmontar a própria conversão."],
]

ZH = [
    ["RGB 把亮度存了三遍，每个通道存一遍。",
     "对于视频来说，这很浪费。",
     "Y′CbCr 是一个色彩空间家族，用于视频和摄影流水线中，包括 JPEG、MPEG、DVB 和蓝光。",
     "它把亮度和颜色分开，分成一个亮度通道和两个颜色通道。",
     "一旦分开，颜色就可以用更低的成本存储，而画面看起来仍然正确。"],
    ["Y′CbCr 不是为计算机发明的。",
     "它是为电视发明的，而电视遇到了一个问题。",
     "数以百万计的黑白电视机已经进入了人们的家中，而新的彩色广播仍然必须能在它们上面播放。",
     "于是工程师们把画面分成了两部分：一路信号只承载亮度，旧电视机可以显示它；另一路信号窄得多，只承载颜色。",
     "电波非常宝贵，而人眼远比颜色细节更在意亮度细节，所以颜色只分到了残余。",
     "PAL 把它的分法叫做 YUV。",
     "NTSC 把它的叫做 YIQ。",
     "当视频变成数字格式时，同样的分法被数字化了。",
     "那就是 Y′CbCr。"],
    ["那么，为什么这种重映射能省下这么多？",
     "在 RGB 中，三个通道高度相关：绿色所说的大部分内容，红色和蓝色已经在说了。",
     "亮度被存了三遍，而这种重复就是冗余。",
     "重映射把比特花得不均匀。",
     "亮度被一次集中进 Y′，以完整精度保存，而 Cb 和 Cr 只携带剩下的部分：颜色差异。",
     "节省就藏在颜色细节里。",
     "人眼无法分辨精细的颜色细节，也无法分辨 RGB 曾为之花费编码的极端饱和角落。",
     "转换回 RGB，往返的代价只出现在一处：颜色之间的边缘。",
     "每像素二十四比特变成了大约十二比特。",
     "下一次，我们将把转换本身拆开来看。"],
]

PA = [
    ["RGB ਚਮਕ ਨੂੰ ਤਿੰਨ ਵਾਰ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਹਰ ਚੈਨਲ ਵਿੱਚ ਇੱਕ ਵਾਰ।",
     "ਵੀਡੀਓ ਲਈ, ਇਹ ਫ਼ਜ਼ੂਲ ਹੈ।",
     "Y′CbCr ਰੰਗ ਸਪੇਸਾਂ ਦਾ ਇੱਕ ਪਰਿਵਾਰ ਹੈ ਜੋ ਵੀਡੀਓ ਅਤੇ ਫੋਟੋ ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, JPEG, MPEG, DVB ਅਤੇ Blu-ray ਵਿੱਚ।",
     "ਇਹ ਚਮਕ ਨੂੰ ਰੰਗ ਤੋਂ ਵੱਖ ਕਰਦਾ ਹੈ, ਇੱਕ ਚਮਕ ਚੈਨਲ ਅਤੇ ਦੋ ਰੰਗ ਚੈਨਲਾਂ ਵਿੱਚ।",
     "ਇੱਕ ਵਾਰ ਵੱਖ ਹੋ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਰੰਗ ਨੂੰ ਸਸਤੇ ਢੰਗ ਨਾਲ ਸਟੋਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਫਿਰ ਵੀ ਸਹੀ ਦਿਖਦੀ ਹੈ।"],
    ["Y′CbCr ਕੰਪਿਊਟਰਾਂ ਲਈ ਨਹੀਂ ਬਣਾਇਆ ਗਿਆ ਸੀ।",
     "ਇਹ ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਅਤੇ ਟੈਲੀਵਿਜ਼ਨ ਅੱਗੇ ਇੱਕ ਸਮੱਸਿਆ ਸੀ।",
     "ਲੱਖਾਂ ਕਾਲੇ-ਚਿੱਟੇ ਸੈੱਟ ਪਹਿਲਾਂ ਹੀ ਲੋਕਾਂ ਦੇ ਘਰਾਂ ਵਿੱਚ ਸਨ, ਅਤੇ ਨਵੇਂ ਰੰਗੀਨ ਪ੍ਰਸਾਰਣਾਂ ਨੂੰ ਫਿਰ ਵੀ ਉਹਨਾਂ 'ਤੇ ਚੱਲਣਾ ਸੀ।",
     "ਇਸ ਲਈ ਇੰਜੀਨੀਅਰਾਂ ਨੇ ਤਸਵੀਰ ਨੂੰ ਦੋ ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡਿਆ: ਇੱਕ ਸਿਗਨਲ ਸਿਰਫ਼ ਚਮਕ ਲੈ ਕੇ ਜਾਂਦਾ ਸੀ, ਜੋ ਪੁਰਾਣੇ ਸੈੱਟ ਦਿਖਾ ਸਕਦੇ ਸਨ, ਅਤੇ ਦੂਜਾ, ਬਹੁਤ ਤੰਗ ਸਿਗਨਲ, ਸਿਰਫ਼ ਰੰਗ ਲੈ ਕੇ ਜਾਂਦਾ ਸੀ।",
     "ਹਵਾਈ ਤਰੰਗਾਂ ਕੀਮਤੀ ਸਨ, ਅਤੇ ਅੱਖ ਰੰਗ ਦੇ ਵੇਰਵੇ ਨਾਲੋਂ ਚਮਕ ਦੇ ਵੇਰਵੇ ਦੀ ਕਿਤੇ ਵੱਧ ਪਰਵਾਹ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ ਰੰਗ ਨੂੰ ਬਚਿਆ-ਖੁਚਿਆ ਹਿੱਸਾ ਮਿਲਿਆ।",
     "PAL ਨੇ ਆਪਣੀ ਵੰਡ ਨੂੰ YUV ਕਿਹਾ।",
     "NTSC ਨੇ ਆਪਣੀ ਨੂੰ YIQ ਕਿਹਾ।",
     "ਜਦੋਂ ਵੀਡੀਓ ਡਿਜੀਟਲ ਹੋਇਆ, ਉਹੀ ਵੰਡ ਡਿਜੀਟਾਈਜ਼ ਹੋ ਗਈ।",
     "ਇਹੀ Y′CbCr ਹੈ।"],
    ["ਤਾਂ ਇਹ ਰੀਮੈਪ ਇੰਨੀ ਬੱਚਤ ਕਿਉਂ ਕਰਦਾ ਹੈ?",
     "RGB ਵਿੱਚ, ਤਿੰਨੋਂ ਚੈਨਲ ਮਜ਼ਬੂਤੀ ਨਾਲ ਸੰਬੰਧਿਤ ਹਨ: ਜੋ ਕੁਝ ਹਰਾ ਕਹਿੰਦਾ ਹੈ, ਉਸ ਦਾ ਵੱਡਾ ਹਿੱਸਾ ਲਾਲ ਅਤੇ ਨੀਲਾ ਪਹਿਲਾਂ ਹੀ ਕਹਿ ਰਹੇ ਹਨ।",
     "ਚਮਕ ਤਿੰਨ ਵਾਰ ਸਟੋਰ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਉਹ ਦੁਹਰਾਅ ਹੀ ਰਿਡੰਡੈਂਸੀ ਹੈ।",
     "ਰੀਮੈਪ ਬਿੱਟਾਂ ਨੂੰ ਅਸਮਾਨ ਢੰਗ ਨਾਲ ਖਰਚ ਕਰਦਾ ਹੈ।",
     "ਚਮਕ ਨੂੰ Y ਪ੍ਰਾਈਮ ਵਿੱਚ ਇੱਕੋ ਵਾਰ, ਪੂਰੀ ਸ਼ੁੱਧਤਾ ਨਾਲ ਕੇਂਦਰਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ Cb ਅਤੇ Cr ਸਿਰਫ਼ ਉਹੀ ਲੈ ਕੇ ਜਾਂਦੇ ਹਨ ਜੋ ਬਚਦਾ ਹੈ: ਰੰਗਾਂ ਦੇ ਫ਼ਰਕ।",
     "ਬੱਚਤ ਰੰਗ ਦੇ ਵੇਰਵੇ ਵਿੱਚ ਛੁਪੀ ਹੈ।",
     "ਅੱਖ ਰੰਗ ਦੇ ਬਾਰੀਕ ਵੇਰਵੇ ਨੂੰ ਵੱਖ ਨਹੀਂ ਕਰ ਸਕਦੀ, ਨਾ ਹੀ ਉਹਨਾਂ ਅਤਿ ਸੰਤ੍ਰਿਪਤ ਕੋਨਿਆਂ ਨੂੰ ਜਿਨ੍ਹਾਂ 'ਤੇ RGB ਕੋਡ ਖਰਚ ਕਰਦਾ ਸੀ।",
     "RGB ਵਿੱਚ ਵਾਪਸ ਬਦਲੋ, ਅਤੇ ਇਹ ਆਉਣ-ਜਾਣ ਆਪਣੀ ਕੀਮਤ ਸਿਰਫ਼ ਇੱਕੋ ਥਾਂ ਦਿਖਾਉਂਦਾ ਹੈ: ਰੰਗਾਂ ਵਿਚਕਾਰਲੇ ਕਿਨਾਰਿਆਂ 'ਤੇ।",
     "ਚੌਵੀ ਬਿੱਟ ਪ੍ਰਤੀ ਪਿਕਸਲ ਲਗਭਗ ਬਾਰਾਂ ਬਣ ਜਾਂਦੇ ਹਨ।",
     "ਅਗਲੀ ਵਾਰ, ਅਸੀਂ ਖੁਦ ਇਸ ਤਬਦੀਲੀ ਨੂੰ ਖੋਲ੍ਹ ਕੇ ਦੇਖਾਂਗੇ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano",
              "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def seg_durs():
    ds = []
    for b in range(1, 4):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        if os.path.exists(seg):
            ds.append(dur(seg))
        else:
            ds.append(dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds


def weight(s):
    return len(s.split()) if " " in s else len(s)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks)
        t = offset
        for c in chunks:
            sd = d * weight(c) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"ep11-ycbcr.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 11 — What is YCbCr? — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {titles[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return path


def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 3, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)} sentences"
        p, n = write_srt(lang, beats, ds)
        counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en":
            print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)


if __name__ == "__main__":
    main()
