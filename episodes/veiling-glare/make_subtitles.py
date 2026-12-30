"""Subtitles for the Veiling Glare episode — What is Veiling Glare?

Created Dec 20, 2026, with the episode (Ep56 of the 88-episode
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

Outputs: subtitles/contrast.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/veiling-glare.en.studio.srt (English, pre-shifted by the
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
 ["Une scène arrive portant un rapport : sa partie la plus lumineuse posée contre sa plus sombre, cent pour un, mille pour un, parfois plus.", "Ce rapport est le budget que le capteur espère dépenser — mais avant qu'il puisse en dépenser un seul cran, l'objectif se tient entre les deux."],
 ["Avant que le capteur puisse dépenser ce budget, l'objectif prend une part — pas de lumière, mais de rapport.", "L'épisode sur la réflexion a compté le péage : chaque surface de verre réfléchit quelques pour cent, et un objectif empile une douzaine de surfaces.", "La plupart de la lumière rebondie part ou est absorbée ; une part, rebondie deux fois et errante, atteint quand même le capteur — sans former l'image, étalée sur elle comme un lavage de lumière parasite, plus lumineuse là où la scène est la plus lumineuse.", "Son nom est l'éblouissement voilant, et l'addition est son arme.", "Un rapport se mesure depuis son plancher, et le lavage relève le plancher.", "Prenez une scène à mille pour un, et étalez sur elle un voile de lumière parasite valant un pour cent de sa partie la plus lumineuse.", "Les hautes lumières le remarquent à peine — mille devient mille dix.", "Les ombres se noient : un devient onze.", "Le rapport qui atteint le capteur n'est plus mille pour un mais sous cent pour un, et rien ne peut rendre le rapport manquant.", "C'est pourquoi les revêtements de l'épisode sur l'interférence comptent au-delà de la luminosité : couper la réflexion de chaque surface de quatre pour cent vers un affame le lavage à sa source.", "Un objectif peut être net — résoudre le détail fin — et perdre quand même ce combat ; le contraste et le détail sont des butins différents, et l'éblouissement prend le premier."],
]
ES = [
 ["Una escena llega cargando una relación: su parte más brillante puesta contra la más oscura, cien a uno, mil a uno, a veces más.", "Esa relación es el presupuesto que el sensor espera gastar — pero antes de que pueda gastar un solo paso de él, el objetivo se interpone."],
 ["Antes de que el sensor pueda gastar ese presupuesto, el objetivo se lleva una parte — no de luz, sino de relación.", "El episodio de la reflexión contó el peaje: cada superficie de vidrio refleja unos pocos por ciento, y un objetivo apila una docena de superficies.", "La mayor parte de la luz rebotada se va o se absorbe; alguna, rebotada dos veces y errante, llega al sensor de todos modos — sin formar la imagen, extendida sobre ella como un lavado de luz parásita, más brillante donde la escena es más brillante.", "Su nombre es deslumbramiento velador, y la suma es su arma.", "Una relación se mide desde su suelo, y el lavado levanta el suelo.", "Toma una escena a mil a uno, y extiende sobre ella un velo de luz parásita que vale un uno por ciento de su parte más brillante.", "Las altas luces apenas lo notan — mil se convierte en mil diez.", "Las sombras se ahogan: uno se convierte en once.", "La relación que llega al sensor ya no es mil a uno sino menos de cien a uno, y nada puede devolver la relación que falta.", "Por eso los recubrimientos del episodio de la interferencia importan más allá del brillo: cortar la reflexión de cada superficie de un cuatro por ciento hacia un uno mata de hambre el lavado en su origen.", "Un objetivo puede ser nítido — resolver el detalle fino — y aun así perder esta pelea; contraste y detalle son botines distintos, y el deslumbramiento se lleva el primero."],
]
IT = [
 ["Una scena arriva portando un rapporto: la sua parte più luminosa posta contro la più scura, cento a uno, mille a uno, a volte di più.", "Quel rapporto è il budget che il sensore spera di spendere — ma prima che possa spenderne un solo stop, l'obiettivo si frappone."],
 ["Prima che il sensore possa spendere quel budget, l'obiettivo prende una parte — non di luce, ma di rapporto.", "L'episodio sulla riflessione ha contato il pedaggio: ogni superficie di vetro riflette qualche per cento, e un obiettivo impila una dozzina di superfici.", "La maggior parte della luce rimbalzata esce o viene assorbita; una parte, rimbalzata due volte e vagante, raggiunge comunque il sensore — senza formare l'immagine, spalmata su di essa come un lavaggio di luce parassita, più luminosa dove la scena è più luminosa.", "Il suo nome è abbagliamento velante, e l'addizione è la sua arma.", "Un rapporto si misura dal suo pavimento, e il lavaggio alza il pavimento.", "Prendi una scena a mille a uno, e spalma su di essa un velo di luce parassita che vale l'uno per cento della sua parte più luminosa.", "Le alte luci se ne accorgono appena — mille diventa mille e dieci.", "Le ombre affogano: uno diventa undici.", "Il rapporto che raggiunge il sensore non è più mille a uno ma sotto cento a uno, e niente può restituire il rapporto mancante.", "Ecco perché i rivestimenti dell'episodio sull'interferenza contano oltre la luminosità: tagliare la riflessione di ogni superficie dal quattro per cento verso l'uno affama il lavaggio alla sua fonte.", "Un obiettivo può essere nitido — risolvere il dettaglio fine — e perdere comunque questa battaglia; contrasto e dettaglio sono bottini diversi, e l'abbagliamento prende il primo."],
]

PT_BR = [
 ["Uma cena chega carregando uma razão: sua parte mais brilhante posta contra a mais escura, cem para um, mil para um, às vezes mais.", "Essa razão é o orçamento que o sensor espera gastar — mas antes que ele possa gastar um único ponto dela, a lente se interpõe."],
 ["Antes de o sensor poder gastar esse orçamento, a lente leva uma parte — não de luz, mas de razão.", "O episódio da reflexão contou o pedágio: cada superfície de vidro reflete alguns por cento, e uma lente empilha uma dúzia de superfícies.", "A maior parte da luz rebatida sai ou é absorvida; alguma, rebatida duas vezes e vagando, chega ao sensor mesmo assim — sem formar a imagem, espalhada sobre ela como uma lavagem de luz parasita, mais brilhante onde a cena é mais brilhante.", "Seu nome é brilho velador, e a adição é sua arma.", "Uma razão é medida a partir do seu piso, e a lavagem levanta o piso.", "Pegue uma cena a mil para um, e espalhe sobre ela um véu de luz parasita valendo um por cento da sua parte mais brilhante.", "Os realces mal percebem — mil vira mil e dez.", "As sombras se afogam: um vira onze.", "A razão que alcança o sensor não é mais mil para um, mas menos de cem para um, e nada pode devolver a razão que falta.", "É por isso que os revestimentos do episódio da interferência importam além do brilho: cortar a reflexão de cada superfície de quatro por cento em direção a um priva a lavagem na sua fonte.", "Uma lente pode ser nítida — resolver detalhe fino — e ainda perder essa luta; contraste e detalhe são despojos diferentes, e o brilho leva o primeiro."],
]
PT_PT = [
 ["Uma cena chega carregando uma razão: a sua parte mais brilhante posta contra a mais escura, cem para um, mil para um, por vezes mais.", "Essa razão é o orçamento que o sensor espera gastar — mas antes que ele possa gastar um único ponto dela, a lente interpõe-se."],
 ["Antes de o sensor poder gastar esse orçamento, a lente leva uma parte — não de luz, mas de razão.", "O episódio da reflexão contou o pedágio: cada superfície de vidro reflete alguns por cento, e uma lente empilha uma dúzia de superfícies.", "A maior parte da luz rebatida sai ou é absorvida; alguma, rebatida duas vezes e vagando, chega ao sensor mesmo assim — sem formar a imagem, espalhada sobre ela como uma lavagem de luz parasita, mais brilhante onde a cena é mais brilhante.", "Seu nome é brilho velador, e a adição é sua arma.", "Uma razão é medida a partir do seu piso, e a lavagem levanta o piso.", "Pegue uma cena a mil para um, e espalhe sobre ela um véu de luz parasita valendo um por cento da sua parte mais brilhante.", "Os realces mal percebem — mil vira mil e dez.", "As sombras se afogam: um vira onze.", "A razão que alcança o sensor não é mais mil para um, mas menos de cem para um, e nada pode devolver a razão que falta.", "É por isso que os revestimentos do episódio da interferência importam além do brilho: cortar a reflexão de cada superfície de quatro por cento em direção a um priva a lavagem na sua fonte.", "Uma lente pode ser nítida — resolver detalhe fino — e ainda perder essa luta; contraste e detalhe são despojos diferentes, e o brilho leva o primeiro."],
]
ZH = [
 ["一个场景带着一个比率到达：它的最亮处对着最暗处，一百比一，一千比一，有时更多。", "这个比率是传感器希望花掉的预算——但在它能花掉哪怕一挡之前，镜头挡在中间。"],
 ["在传感器能花掉那笔预算之前，镜头先拿走一份——不是光，而是比率。", "反射那一集数过这笔过路费：每个玻璃表面都反射几个百分点，而一只镜头堆叠着十几个表面。", "大部分反射光离开或被吸收；有一些，反射两次、游荡着，最终还是到达传感器——不构成画面，而是像一层杂散光的洗涤铺展在画面上，在场景最亮处最亮。", "它的名字叫眩光，而加法是它的武器。", "比率是从它的地板测量的，而这层洗涤抬高了地板。", "取一个一千比一的场景，在它上面铺一层价值其最亮部分百分之一的杂散光面纱。", "高光几乎察觉不到——一千变成一千零十。", "阴影却被淹没：一变成十一。", "到达传感器的比率不再是一千比一，而是不到一百比一，没有什么能把缺失的比率还回来。", "这就是为什么干涉那一集的镀膜在亮度之外还重要：把每个表面的反射从百分之四压向百分之一，是在源头饿死这层洗涤。", "一只镜头可以很锐利——解析精细的细节——却仍然输掉这场战斗；对比度与细节是不同的战利品，眩光拿走前者。"],
]
PA = [
 ["ਇੱਕ ਸੀਨ ਇੱਕ ਅਨੁਪਾਤ ਲੈ ਕੇ ਆਉਂਦਾ ਹੈ: ਉਸਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਿੱਸਾ ਉਸਦੇ ਸਭ ਤੋਂ ਹਨੇਰੇ ਹਿੱਸੇ ਦੇ ਸਾਹਮਣੇ, ਇੱਕ ਸੌ ਤੋਂ ਇੱਕ, ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ, ਕਈ ਵਾਰ ਹੋਰ ਵੀ।", "ਉਹ ਅਨੁਪਾਤ ਉਹ ਬਜਟ ਹੈ ਜੋ ਸੈਂਸਰ ਖਰਚ ਕਰਨ ਦੀ ਉਮੀਦ ਕਰਦਾ ਹੈ — ਪਰ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਉਹ ਇਸਦਾ ਇੱਕ ਵੀ ਸਟਾਪ ਖਰਚ ਸਕੇ, ਲੈਂਜ਼ ਵਿਚਕਾਰ ਖੜ੍ਹਾ ਹੈ।"],
 ["ਸੈਂਸਰ ਉਸ ਬਜਟ ਨੂੰ ਖਰਚ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਲੈਂਜ਼ ਇੱਕ ਹਿੱਸਾ ਲੈਂਦਾ ਹੈ — ਰੋਸ਼ਨੀ ਦਾ ਨਹੀਂ, ਅਨੁਪਾਤ ਦਾ।", "ਪ੍ਰਤੀਬਿੰਬ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਟੋਲ ਗਿਣਿਆ: ਹਰ ਸ਼ੀਸ਼ੇ ਦੀ ਸਤਹ ਕੁਝ ਪ੍ਰਤੀਸ਼ਤ ਪ੍ਰਤੀਬਿੰਬਤ ਕਰਦੀ ਹੈ, ਅਤੇ ਇੱਕ ਲੈਂਜ਼ ਇੱਕ ਦਰਜਨ ਸਤਹਾਂ ਨੂੰ ਸਟੈਕ ਕਰਦਾ ਹੈ।", "ਜ਼ਿਆਦਾਤਰ ਉਛਲੀ ਰੋਸ਼ਨੀ ਬਾਹਰ ਨਿਕਲ ਜਾਂਦੀ ਹੈ ਜਾਂ ਸੋਖ ਲਈ ਜਾਂਦੀ ਹੈ; ਕੁਝ, ਦੋ ਵਾਰ ਉਛਲ ਕੇ ਅਤੇ ਭਟਕਦੀ ਹੋਈ, ਫਿਰ ਵੀ ਸੈਂਸਰ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ — ਤਸਵੀਰ ਨਹੀਂ ਬਣਾਉਂਦੀ, ਉਸ ਉੱਤੇ ਭਟਕੀ ਰੋਸ਼ਨੀ ਦੀ ਧੋਤੀ ਵਾਂਗ ਫੈਲੀ ਹੋਈ, ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਉੱਥੇ ਜਿੱਥੇ ਸੀਨ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹੈ।", "ਇਸਦਾ ਨਾਮ ਪਰਦਾ ਚਮਕ ਹੈ, ਅਤੇ ਜੋੜ ਇਸਦਾ ਹਥਿਆਰ ਹੈ।", "ਇੱਕ ਅਨੁਪਾਤ ਇਸਦੇ ਫਰਸ਼ ਤੋਂ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਧੋਤੀ ਫਰਸ਼ ਨੂੰ ਚੁੱਕਦੀ ਹੈ।", "ਇੱਕ ਸੀਨ ਨੂੰ ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ 'ਤੇ ਲਓ, ਅਤੇ ਉਸ ਉੱਤੇ ਭਟਕੀ ਰੋਸ਼ਨੀ ਦਾ ਇੱਕ ਪਰਦਾ ਫੈਲਾਓ ਜੋ ਉਸਦੇ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਿੱਸੇ ਦਾ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਹੈ।", "ਉੱਚੀਆਂ ਰੋਸ਼ਨੀਆਂ ਮੁਸ਼ਕਲ ਨਾਲ ਧਿਆਨ ਦਿੰਦੀਆਂ ਹਨ — ਇੱਕ ਹਜ਼ਾਰ ਇੱਕ ਹਜ਼ਾਰ ਦਸ ਬਣ ਜਾਂਦਾ ਹੈ।", "ਪਰਛਾਵੇਂ ਡੁੱਬ ਜਾਂਦੇ ਹਨ: ਇੱਕ ਗਿਆਰਾਂ ਬਣ ਜਾਂਦਾ ਹੈ।", "ਸੈਂਸਰ ਤੱਕ ਪਹੁੰਚਣ ਵਾਲਾ ਅਨੁਪਾਤ ਹੁਣ ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ ਨਹੀਂ ਸਗੋਂ ਇੱਕ ਸੌ ਤੋਂ ਇੱਕ ਤੋਂ ਘੱਟ ਹੈ, ਅਤੇ ਕੁਝ ਵੀ ਗੁਆਚਿਆ ਅਨੁਪਾਤ ਵਾਪਸ ਨਹੀਂ ਦੇ ਸਕਦਾ।", "ਇਸੇ ਲਈ ਦਖਲਅੰਦਾਜ਼ੀ ਵਾਲੇ ਐਪੀਸੋਡ ਦੀਆਂ ਪਰਤਾਂ ਚਮਕ ਤੋਂ ਪਰੇ ਮਾਇਨੇ ਰੱਖਦੀਆਂ ਹਨ: ਹਰ ਸਤਹ ਦੇ ਪ੍ਰਤੀਬਿੰਬ ਨੂੰ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਇੱਕ ਵੱਲ ਕੱਟਣਾ ਧੋਤੀ ਨੂੰ ਉਸਦੇ ਸਰੋਤ 'ਤੇ ਭੁੱਖਾ ਮਾਰਦਾ ਹੈ।", "ਇੱਕ ਲੈਂਜ਼ ਤਿੱਖਾ ਹੋ ਸਕਦਾ ਹੈ — ਬਾਰੀਕ ਵੇਰਵਾ ਸੁਲਝਾਉਂਦਾ ਹੋਇਆ — ਅਤੇ ਫਿਰ ਵੀ ਇਹ ਲੜਾਈ ਹਾਰ ਸਕਦਾ ਹੈ; ਕੰਟ੍ਰਾਸਟ ਅਤੇ ਵੇਰਵਾ ਵੱਖ-ਵੱਖ ਲੁੱਟਾਂ ਹਨ, ਅਤੇ ਚਮਕ ਪਹਿਲੀ ਲੈਂਦੀ ਹੈ।"],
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
        with open(os.path.join(SUBS, f"veiling-glare.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "veiling-glare.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Lens Stands in Between',
              2: 'The Lens Spends Contrast Before the Sensor Sees It'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Veiling Glare? ({NAMES[lang]})",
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
