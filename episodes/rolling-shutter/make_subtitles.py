"""Subtitles for the Shutter Speed episode — What is Rolling Shutter?

Created Dec 20, 2026, with the episode (Ep53 of the 88-episode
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

Outputs: subtitles/rolling-shutter.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/rolling-shutter.en.studio.srt (English, pre-shifted by the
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




FR = [["Le marché de l'obturateur était une durée.",
  "Mais aucun cadre n'est exposé tout d'un coup.",
  "À l'intérieur de ce temps, le capteur est lu ligne par ligne, le haut avant le bas.",
  "Tout ce qui bouge est pris en plein balayage — et le balayage s'écrit dans l'image."],
 ["Une photographie donne l'impression d'un instant.",
  "Mécaniquement, c'est un balayage — et le balayage laisse des empreintes.",
  'Lisez un capteur ligne par ligne et le haut du cadre est enregistré avant le bas.',
  'Tout ce qui bouge latéralement atterrit à des endroits différents sur des lignes différentes : les '
  "poteaux penchent, une voiture de course s'incline, et une hélice, balayant la lecture, se plie en des "
  "formes qu'aucune hélice n'a jamais eues.",
  "C'est l'obturateur roulant — le pire là où la lecture est la plus lente, l'obturateur électronique — "
  "tandis que la fente des rideaux commet le crime en quelques millisecondes et s'en tire.",
  'Le flou de mouvement est cette vérité sous un visage plus aimable.',
  'Pendant que le cadre est ouvert, un sujet en mouvement traîne son image sur le capteur, enregistrée comme '
  'une traînée dont la longueur est la distance parcourue.',
  'Gelez un colibri et vous avez ses ailes ; étalez-le et vous avez sa vitesse.',
  "Le cinéma a réglé le débat il y a longtemps avec l'obturateur à cent quatre-vingts degrés : un disque "
  "rotatif ouvert la moitié d'un cadre — à vingt-quatre images par seconde, un quarante-huitième de seconde "
  '— juste assez de flou pour que le mouvement se lise comme du mouvement.',
  "Rétrécissez l'angle et l'action devient saccadée et dure.",
  "Le flou n'a jamais été l'erreur.",
  "C'était l'information."],
 ["Ensuite, l'autre commande honnête a droit à sa propre visite : l'ouverture, la partenaire de "
  "l'obturateur."]]
ES = [['El trato del obturador era una duración.',
  'Pero ningún encuadre se expone todo a la vez.',
  'Dentro de ese tiempo, el sensor se lee línea por línea, la parte superior antes que la inferior.',
  'Todo lo que se mueve queda atrapado en pleno barrido — y el barrido se escribe en la imagen.'],
 ['Una fotografía se siente como un instante.',
  'Mecánicamente, es un barrido — y el barrido deja huellas.',
  'Lee un sensor línea por línea y la parte superior del encuadre se registra antes que la inferior.',
  'Todo lo que se mueve lateralmente cae en lugares distintos en líneas distintas: los postes se inclinan, '
  'un coche de carreras se tuerce, y una hélice, barriendo la lectura, se dobla en formas que ninguna hélice '
  'tuvo jamás.',
  'Eso es el obturador rodante — peor donde la lectura es más lenta, el obturador electrónico — mientras que '
  'la rendija de cortinillas comete el crimen en unos milisegundos y se sale con la suya.',
  'El desenfoque de movimiento es esa verdad con una cara más amable.',
  'Mientras el encuadre está abierto, un sujeto en movimiento arrastra su imagen por el sensor, registrada '
  'como una mancha cuya longitud es la distancia recorrida.',
  'Congela un colibrí y tienes sus alas; embórralo y tienes su velocidad.',
  'El cine zanjó el debate hace mucho con el obturador de ciento ochenta grados: un disco giratorio abierto '
  'medio fotograma — a veinticuatro fotogramas por segundo, un cuarentaiochoavo de segundo — el desenfoque '
  'justo para que el movimiento se lea como movimiento.',
  'Estrecha el ángulo y la acción se vuelve entrecortada y dura.',
  'El desenfoque nunca fue el error.',
  'Era la información.'],
 ['Después, el otro control honesto se gana su propia visita: la apertura, la socia del obturador.']]
IT = [["Il patto dell'otturatore era una durata.",
  'Ma nessuna inquadratura è esposta tutta in una volta.',
  'Dentro quel tempo, il sensore è letto riga per riga, la parte alta prima di quella bassa.',
  "Tutto ciò che si muove è colto in piena spazzata — e la spazzata si scrive nell'immagine."],
 ['Una fotografia sembra un istante.',
  'Meccanicamente, è una spazzata — e la spazzata lascia impronte.',
  "Leggi un sensore riga per riga e la parte alta dell'inquadratura è registrata prima di quella bassa.",
  'Tutto ciò che si muove lateralmente atterra in posti diversi su righe diverse: i pali si inclinano, '
  "un'auto da corsa si storce, e un'elica, spazzando la lettura, si piega in forme che nessuna elica ha mai "
  'avuto.',
  "È l'otturatore rotante — peggiore dove la lettura è più lenta, l'otturatore elettronico — mentre la "
  'fessura a tendine commette il crimine in pochi millisecondi e la fa franca.',
  'La sfocatura da movimento è quella verità con un volto più gentile.',
  "Mentre l'inquadratura è aperta, un soggetto in movimento trascina la sua immagine sul sensore, registrata "
  'come una striscia la cui lunghezza è la distanza percorsa.',
  'Congela un colibrì e hai le sue ali; striscialo e hai la sua velocità.',
  "Il cinema ha chiuso il dibattito molto tempo fa con l'otturatore a centottanta gradi: un disco rotante "
  'aperto per metà fotogramma — a ventiquattro fotogrammi al secondo, un quarantottesimo di secondo — '
  'abbastanza sfocatura perché il movimento si legga come movimento.',
  "Restringi l'angolo e l'azione diventa scattosa e dura.",
  "La sfocatura non è mai stata l'errore.",
  "Era l'informazione."],
 ["Poi, l'altro controllo onesto si merita una visita tutta sua: il diaframma, il socio dell'otturatore."]]

PT_BR = [['A barganha do obturador era uma duração.',
  'Mas nenhum quadro é exposto todo de uma vez.',
  'Dentro desse tempo, o sensor é lido linha por linha, o topo antes da base.',
  'Tudo o que se move é pego em plena varredura — e a varredura se escreve na imagem.'],
 ['Uma fotografia parece um instante.',
  'Mecanicamente, é uma varredura — e a varredura deixa impressões digitais.',
  'Leia um sensor linha por linha e o topo do quadro é registrado antes da base.',
  'Tudo o que se move lateralmente pousa em lugares diferentes em linhas diferentes: postes inclinam, um '
  'carro de corrida entorta, e uma hélice, varrendo a leitura, se dobra em formas que nenhuma hélice jamais '
  'teve.',
  'Isso é o obturador rolante — pior onde a leitura é mais lenta, o obturador eletrônico — enquanto a fenda '
  'de cortina comete o crime em poucos milissegundos e sai impune.',
  'O borrão de movimento é essa verdade com um rosto mais amigável.',
  'Enquanto o quadro está aberto, um sujeito em movimento arrasta sua imagem pelo sensor, registrada como um '
  'borrão cujo comprimento é a distância percorrida.',
  'Congele um beija-flor e você tem suas asas; borre-o e você tem sua velocidade.',
  'O cinema encerrou o debate há muito tempo com o obturador de cento e oitenta graus: um disco giratório '
  'aberto por meio quadro — a vinte e quatro quadros por segundo, um quarenta e oito avos de segundo — '
  'borrão suficiente para o movimento ser lido como movimento.',
  'Estreite o ângulo e a ação fica entrecortada e dura.',
  'O borrão nunca foi o erro.',
  'Era a informação.'],
 ['Depois, o outro controle honesto ganha uma visita só dele: a abertura, a parceira do obturador.']]
PT_PT = [[s.replace("eletrônicos", "eletrónicos").replace("eletrônico", "eletrónico").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
ZH = [['快门的交易是一段时间长度。', '但没有任何一帧是同时曝光的。', '在这段时间之内，传感器被逐行读出，先上后下。', '任何移动的东西都在扫掠途中被抓住——而扫掠把自己写进了画面。'],
 ['一张照片感觉像一个瞬间。',
  '从机械上说，它是一次扫掠——而扫掠会留下指纹。',
  '逐行读出传感器，画面的顶部先于底部被记录。',
  '任何横向移动的东西都会落在不同行的不同位置：杆子倾斜，赛车歪斜，而螺旋桨扫过读出过程，弯成螺旋桨从未有过的形状。',
  '那就是滚动快门——在读出最慢的电子快门处最严重——而焦平面狭缝在几毫秒里犯下同样的罪行却逍遥法外。',
  '运动模糊是同一真相更友善的一面。',
  '画面敞开期间，移动的主体把它的影像拖过传感器，记录成一道长度等于所行距离的拖影。',
  '冻住一只蜂鸟，你得到它的翅膀；把它拖糊，你得到它的速度。',
  '电影很早就用一百八十度快门终结了争论：一块旋转圆盘，每帧敞开一半——在每秒二十四帧时是四十八分之一秒——刚好足够的模糊，让运动读起来像运动。',
  '收窄角度，动作就变得断断续续、生硬。',
  '模糊从来不是错误。',
  '它就是信息。'],
 ['接下来，另一个诚实的控制将单独成集：光圈，快门的伙伴。']]
PA = [['ਸ਼ਟਰ ਦਾ ਸੌਦਾ ਸਮੇਂ ਦੀ ਲੰਬਾਈ ਸੀ।',
  'ਪਰ ਕੋਈ ਵੀ ਫਰੇਮ ਇੱਕੋ ਵਾਰ ਐਕਸਪੋਜ਼ ਨਹੀਂ ਹੁੰਦਾ।',
  'ਉਸ ਸਮੇਂ ਦੇ ਅੰਦਰ, ਸੈੰਸਰ ਲਾਈਨ-ਦਰ-ਲਾਈਨ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ, ਉੱਪਰ ਹੇਠਾਂ ਤੋੰ ਪਹਿਲਾਂ।',
  'ਜੋ ਵੀ ਹਿੱਲਦਾ ਹੈ ਉਹ ਸਵੀਪ ਦੇ ਵਿਚਕਾਰ ਫੜਿਆ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਸਵੀਪ ਆਪਣੇ ਆਪ ਨੂੰ ਤਸਵੀਰ ਵਿੱਚ ਲਿਖਦਾ ਹੈ।'],
 ['ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ ਇੱਕ ਪਲ ਵਰਗੀ ਲੱਗਦੀ ਹੈ।',
  "ਮਕੈਨੀਕਲ ਤੌਰ 'ਤੇ, ਇਹ ਇੱਕ ਸਵੀਪ ਹੈ — ਅਤੇ ਸਵੀਪ ਉਂਗਲਾਂ ਦੇ ਨਿਸ਼ਾਨ ਛੱਡਦੀ ਹੈ।",
  'ਸੈਂਸਰ ਨੂੰ ਲਾਈਨ-ਦਰ-ਲਾਈਨ ਪੜ੍ਹੋ ਅਤੇ ਫਰੇਮ ਦਾ ਉੱਪਰਲਾ ਹਿੱਸਾ ਹੇਠਲੇ ਤੋਂ ਪਹਿਲਾਂ ਰਿਕਾਰਡ ਹੁੰਦਾ ਹੈ।',
  "ਪਾਸੇ ਵੱਲ ਚੱਲਦੀ ਕੋਈ ਵੀ ਚੀਜ਼ ਵੱਖ-ਵੱਖ ਲਾਈਨਾਂ 'ਤੇ ਵੱਖ-ਵੱਖ ਥਾਵਾਂ 'ਤੇ ਪੈਂਦੀ ਹੈ: ਖੰਭੇ ਝੁਕਦੇ ਹਨ, ਇੱਕ ਰੇਸਿੰਗ ਕਾਰ "
  'ਤਿਰਛੀ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਇੱਕ ਪ੍ਰੋਪੈਲਰ, ਰੀਡਆਊਟ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੋਇਆ, ਉਹਨਾਂ ਆਕਾਰਾਂ ਵਿੱਚ ਮੁੜ ਜਾਂਦਾ ਹੈ ਜੋ ਕਿਸੇ '
  'ਪ੍ਰੋਪੈਲਰ ਦੇ ਕਦੇ ਨਹੀਂ ਸਨ।',
  'ਇਹ ਰੋਲਿੰਗ ਸ਼ਟਰ ਹੈ — ਸਭ ਤੋਂ ਮਾੜਾ ਉੱਥੇ ਜਿੱਥੇ ਰੀਡਆਊਟ ਸਭ ਤੋਂ ਹੌਲੀ ਹੈ, ਇਲੈਕਟ੍ਰਾਨਿਕ ਸ਼ਟਰ — ਜਦੋਂ ਕਿ ਫੋਕਲ-ਪਲੇਨ '
  'ਝੀਤ ਕੁਝ ਮਿਲੀਸਕਿੰਟਾਂ ਵਿੱਚ ਜੁਰਮ ਕਰਦੀ ਹੈ ਅਤੇ ਬਚ ਨਿਕਲਦੀ ਹੈ।',
  'ਮੋਸ਼ਨ ਬਲਰ ਉਹੀ ਸੱਚਾਈ ਦੋਸਤਾਨਾ ਚਿਹਰੇ ਵਿੱਚ ਹੈ।',
  "ਜਦੋਂ ਫਰੇਮ ਖੁੱਲ੍ਹਾ ਹੁੰਦਾ ਹੈ, ਇੱਕ ਚਲਦਾ ਵਿਸ਼ਾ ਆਪਣੀ ਤਸਵੀਰ ਸੈਂਸਰ 'ਤੇ ਘਸੀਟਦਾ ਹੈ, ਇੱਕ ਧੱਬੇ ਵਜੋਂ ਰਿਕਾਰਡ ਹੁੰਦਾ ਹੈ "
  'ਜਿਸਦੀ ਲੰਬਾਈ ਤੈਅ ਕੀਤੀ ਦੂਰੀ ਹੈ।',
  'ਇੱਕ ਹਮਿੰਗਬਰਡ ਨੂੰ ਫਰੀਜ਼ ਕਰੋ ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਉਸਦੇ ਖੰਭ ਹਨ; ਉਸਨੂੰ ਫੈਲਾਓ ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਉਸਦੀ ਗਤੀ ਹੈ।',
  'ਸਿਨੇਮਾ ਨੇ ਬਹਿਸ ਬਹੁਤ ਪਹਿਲਾਂ ਇੱਕ ਸੌ ਅੱਸੀ ਡਿਗਰੀ ਸ਼ਟਰ ਨਾਲ ਨਿਪਟਾ ਦਿੱਤੀ: ਇੱਕ ਘੁੰਮਦੀ ਡਿਸਕ ਜੋ ਅੱਧੇ ਫਰੇਮ ਲਈ '
  "ਖੁੱਲ੍ਹੀ ਰਹਿੰਦੀ ਹੈ — ਚੌਵੀ ਫਰੇਮ ਪ੍ਰਤੀ ਸਕਿੰਟ 'ਤੇ, ਇੱਕ ਅਠਤਾਲੀਵਾਂ ਸਕਿੰਟ — ਇੰਨਾ ਬਲਰ ਕਿ ਗਤੀ ਗਤੀ ਵਜੋਂ ਪੜ੍ਹੀ ਜਾਵੇ।",
  'ਕੋਣ ਨੂੰ ਤੰਗ ਕਰੋ ਅਤੇ ਐਕਸ਼ਨ ਝਟਕੇਦਾਰ ਅਤੇ ਸਖ਼ਤ ਹੋ ਜਾਂਦਾ ਹੈ।',
  'ਬਲਰ ਕਦੇ ਗਲਤੀ ਨਹੀਂ ਸੀ।',
  'ਇਹ ਜਾਣਕਾਰੀ ਸੀ।'],
 ['ਅੱਗੇ, ਦੂਜਾ ਇਮਾਨਦਾਰ ਕੰਟਰੋਲ ਆਪਣੀ ਵੱਖਰੀ ਫੇਰੀ ਹਾਸਲ ਕਰਦਾ ਹੈ: ਅਪਰਚਰ, ਸ਼ਟਰ ਦਾ ਸਾਥੀ।']]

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
        with open(os.path.join(SUBS, f"rolling-shutter.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "rolling-shutter.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Inside the Time',
              2: 'The Frame Is Not an Instant',
              3: 'The Other Honest Control'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Rolling Shutter? ({NAMES[lang]})",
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
