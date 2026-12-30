"""Subtitles for the Total Internal Reflection episode — What is Total Internal Reflection?

Split off Dec 26, 2026 from What is Refraction? (Light and
Perception split): the former Refraction beat 4, verbatim. Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/total-internal-reflection.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/total-internal-reflection.en.studio.srt (English, pre-shifted by the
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




FR = [["Plier en s'éloignant de la normale a une limite, et au-delà, l'optique change de caractère.", "Envoyez de la lumière depuis l'intérieur du verre vers l'air, de plus en plus inclinée.", "Le rayon sortant plie de plus en plus loin de la normale — jusqu'à ce qu'à une inclinaison spéciale, il devrait partir le long de la surface elle-même, à quatre-vingt-dix degrés.", "Cette inclinaison est l'angle critique : pour le verre, environ quarante-deux degrés ; pour l'eau, environ quarante-neuf ; pour le diamant, à peine vingt-quatre.", "Arrivez plus incliné que cela et la loi de Snell n'a pas de réponse — il ne reste aucun angle vers lequel plier.", 'Alors la lumière ne sort pas du tout.', "Chaque parcelle d'elle se réfléchit à l'intérieur, parfaitement : la réflexion totale interne.", "Aucun miroir argenté n'est aussi bon ; rien n'est absorbé, rien ne fuit.", 'Les ingénieurs bâtissent dessus partout.', "Une fibre optique est un fil de verre dont la lumière ne peut jamais s'échapper par les parois, la faisant rebondir autour des courbes pendant des kilomètres.", "Les prismes à l'intérieur des jumelles replient le trajet de la lumière avec des faces réglées au-delà de l'angle critique, remplaçant carrément les miroirs.", 'Et le minuscule angle critique du diamant est son éclat : la lumière qui entre est piégée, renvoyée de facette en facette, et retournée à votre œil en éclairs.', 'Plier la lumière, piéger la lumière — voilà la boîte à outils que les épisodes sur les objectifs, à venir, vont dépenser.']]

ES = [['Doblarse alejándose de la normal tiene un límite, y más allá de él, la óptica cambia de carácter.', 'Envía luz desde dentro del vidrio hacia el aire, cada vez más inclinada.', 'El rayo que sale se dobla cada vez más lejos de la normal, hasta que, en una inclinación especial, tendría que salir a lo largo de la propia superficie, a noventa grados.', 'Esa inclinación es el ángulo crítico: para el vidrio, unos cuarenta y dos grados; para el agua, unos cuarenta y nueve; para el diamante, apenas veinticuatro.', 'Llega más inclinado que eso y la ley de Snell no tiene respuesta: no queda ningún ángulo hacia el que doblarse.', 'Así que la luz no sale en absoluto.', 'Cada pizca de ella se refleja de vuelta dentro, perfectamente: reflexión interna total.', 'Ningún espejo plateado es tan bueno; nada se absorbe, nada se escapa.', 'Los ingenieros construyen sobre ello en todas partes.', 'Una fibra óptica es un hilo de vidrio cuyas paredes la luz nunca puede escapar, rebotándola alrededor de curvas durante kilómetros.', 'Los prismas dentro de los prismáticos pliegan el camino de la luz con caras ajustadas más allá del ángulo crítico, sustituyendo a los espejos por completo.', 'Y el diminuto ángulo crítico del diamante es su brillo: la luz que entra queda atrapada, rebotada de faceta en faceta, y devuelta a tu ojo en destellos.', 'Doblar la luz, atrapar la luz: ese es el juego de herramientas que los próximos episodios sobre objetivos van a gastar.']]

IT = [["Piegarsi allontanandosi dalla normale ha un limite, e oltre di esso l'ottica cambia carattere.", "Manda luce dall'interno del vetro verso l'aria, sempre più inclinata.", 'Il raggio in uscita si piega sempre più lontano dalla normale — finché, a una speciale inclinazione, dovrebbe partire lungo la superficie stessa, a novanta gradi.', "Quell'inclinazione è l'angolo critico: per il vetro, circa quarantadue gradi; per l'acqua, circa quarantanove; per il diamante, appena ventiquattro.", 'Arriva più inclinato di così e la legge di Snell non ha risposta — non resta nessun angolo verso cui piegarsi.', 'Così la luce non esce affatto.', 'Ogni sua briciola si riflette di nuovo dentro, perfettamente: riflessione interna totale.', 'Nessuno specchio argentato è così buono; nulla viene assorbito, nulla sfugge.', 'Gli ingegneri ci costruiscono sopra ovunque.', 'Una fibra ottica è un filo di vetro dalle cui pareti la luce non può mai sfuggire, facendola rimbalzare intorno alle curve per chilometri.', "I prismi dentro i binocoli ripiegano il percorso della luce con facce impostate oltre l'angolo critico, sostituendo gli specchi del tutto.", 'E il minuscolo angolo critico del diamante è il suo scintillio: la luce che entra viene intrappolata, rimbalzata di faccetta in faccetta, e restituita al tuo occhio in lampi.', 'Piegare la luce, intrappolare la luce — ecco la cassetta degli attrezzi che i prossimi episodi sugli obiettivi spenderanno.']]

PT_BR = [['Dobrar-se para longe da normal tem um limite, e além dele a óptica muda de caráter.', 'Envie luz de dentro do vidro em direção ao ar, cada vez mais inclinada.', 'O raio que sai se dobra cada vez mais longe da normal — até que, em uma inclinação especial, ele teria de sair ao longo da própria superfície, a noventa graus.', 'Essa inclinação é o ângulo crítico: para o vidro, cerca de quarenta e dois graus; para a água, cerca de quarenta e nove; para o diamante, meros vinte e quatro.', 'Chegue mais inclinado do que isso e a lei de Snell não tem resposta — não resta ângulo algum para o qual se dobrar.', 'Então a luz não sai de jeito nenhum.', 'Cada pedacinho dela se reflete de volta para dentro, perfeitamente: reflexão interna total.', 'Nenhum espelho prateado é tão bom; nada é absorvido, nada vaza.', 'Os engenheiros constroem sobre isso em toda parte.', 'Uma fibra óptica é um fio de vidro de cujas paredes a luz nunca pode escapar, ricocheteando-a ao redor de curvas por quilômetros.', 'Os prismas dentro dos binóculos dobram o caminho da luz com faces ajustadas além do ângulo crítico, substituindo os espelhos de uma vez.', 'E o minúsculo ângulo crítico do diamante é o seu brilho: a luz que entra fica presa, ricocheteada de faceta em faceta, e devolvida ao seu olho em lampejos.', 'Dobrar a luz, prender a luz — esse é o kit de ferramentas que os episódios sobre lentes, adiante, vão gastar.']]

PT_PT = [['Dobrar-se para longe da normal tem um limite, e para lá dele a ótica muda de caráter.', 'Envie luz de dentro do vidro em direção ao ar, cada vez mais inclinada.', 'O raio que sai dobra-se cada vez mais longe da normal — até que, numa inclinação especial, teria de sair ao longo da própria superfície, a noventa graus.', 'Essa inclinação é o ângulo crítico: para o vidro, cerca de quarenta e dois graus; para a água, cerca de quarenta e nove; para o diamante, meros vinte e quatro.', 'Chegue mais inclinado do que isso e a lei de Snell não tem resposta — não resta ângulo algum para o qual se dobrar.', 'Então a luz não sai de todo.', 'Cada pedacinho dela reflete-se de volta para dentro, perfeitamente: reflexão interna total.', 'Nenhum espelho prateado é tão bom; nada é absorvido, nada escapa.', 'Os engenheiros constroem sobre isto em toda a parte.', 'Uma fibra ótica é um fio de vidro de cujas paredes a luz nunca pode escapar, fazendo-a ressaltar ao redor de curvas durante quilómetros.', 'Os prismas dentro dos binóculos dobram o caminho da luz com faces ajustadas para lá do ângulo crítico, substituindo os espelhos por completo.', 'E o minúsculo ângulo crítico do diamante é o seu brilho: a luz que entra fica presa, ressaltada de faceta em faceta, e devolvida ao seu olho em lampejos.', 'Dobrar a luz, prender a luz — esse é o kit de ferramentas que os episódios sobre objetivas, adiante, vão gastar.']]

ZH = [['远离法线弯曲有一个极限，超过它，光学的性质就变了。', '把光从玻璃内部射向空气，越来越陡。', '射出的光线离法线弯得越来越远——直到在某个特殊的陡度上，它将不得不沿着表面本身射出，成九十度。', '那个陡度就是临界角：对玻璃约四十二度；对水约四十九度；对钻石仅二十四度。', '比那更陡地到达，斯涅尔定律便无从回答——再没有剩下的角度可供弯曲。', '于是光根本不出去。', '它的每一分都完美地反射回内部：全内反射。', '没有任何镀银镜子有这么好；什么都不被吸收，什么都不泄漏。', '工程师们到处在此之上建造。', '光纤是一根玻璃丝，光永远无法从它的壁逃出，沿着弯道反弹数公里。', '双筒望远镜内部的棱镜用超过临界角的面折叠光路，彻底取代了镜子。', '而钻石微小的临界角正是它的闪耀：进入的光被困住，从一个刻面弹到另一个刻面，以闪光的形式返回你的眼睛。', '弯曲光，困住光——这就是接下来的镜头各集要花费的工具箱。']]

PA = [['ਨਾਰਮਲ ਤੋਂ ਦੂਰ ਮੁੜਨ ਦੀ ਇੱਕ ਸੀਮਾ ਹੈ, ਅਤੇ ਇਸ ਤੋਂ ਪਰੇ, ਪ੍ਰਕਾਸ਼ ਵਿਗਿਆਨ ਦਾ ਸੁਭਾਅ ਬਦਲ ਜਾਂਦਾ ਹੈ।', 'ਸ਼ੀਸ਼ੇ ਦੇ ਅੰਦਰੋਂ ਹਵਾ ਵੱਲ ਰੋਸ਼ਨੀ ਭੇਜੋ, ਹੋਰ ਤੇ ਹੋਰ ਝੁਕੀ ਹੋਈ।', "ਨਿਕਲਣ ਵਾਲੀ ਕਿਰਨ ਨਾਰਮਲ ਤੋਂ ਹੋਰ ਤੇ ਹੋਰ ਦੂਰ ਮੁੜਦੀ ਹੈ — ਜਦੋਂ ਤੱਕ, ਇੱਕ ਖਾਸ ਝੁਕਾਅ 'ਤੇ, ਇਸ ਨੂੰ ਸਤਹ ਦੇ ਨਾਲ-ਨਾਲ ਹੀ ਨਿਕਲਣਾ ਪਵੇਗਾ, ਨੱਬੇ ਡਿਗਰੀ 'ਤੇ।", 'ਉਹ ਝੁਕਾਅ ਨਾਜ਼ੁਕ ਕੋਣ ਹੈ: ਸ਼ੀਸ਼ੇ ਲਈ, ਲਗਭਗ ਬਿਆਲੀ ਡਿਗਰੀ; ਪਾਣੀ ਲਈ, ਲਗਭਗ ਉਣੰਜਾ; ਹੀਰੇ ਲਈ, ਸਿਰਫ਼ ਚੌਵੀ।', 'ਇਸ ਤੋਂ ਵੱਧ ਝੁਕ ਕੇ ਪਹੁੰਚੋ ਅਤੇ ਸਨੈੱਲ ਦੇ ਨਿਯਮ ਕੋਲ ਕੋਈ ਜਵਾਬ ਨਹੀਂ ਹੈ — ਮੁੜਨ ਲਈ ਕੋਈ ਕੋਣ ਬਾਕੀ ਨਹੀਂ ਬਚਦਾ।', 'ਇਸ ਲਈ ਰੋਸ਼ਨੀ ਬਾਹਰ ਨਿਕਲਦੀ ਹੀ ਨਹੀਂ।', 'ਇਸ ਦਾ ਹਰ ਕਣ ਅੰਦਰ ਵਾਪਸ ਪਰਾਵਰਤਿਤ ਹੋ ਜਾਂਦਾ ਹੈ, ਪੂਰੀ ਤਰ੍ਹਾਂ: ਕੁੱਲ ਅੰਦਰੂਨੀ ਪਰਾਵਰਤਨ।', 'ਕੋਈ ਚਾਂਦੀ-ਚੜ੍ਹਿਆ ਸ਼ੀਸ਼ਾ ਏਨਾ ਚੰਗਾ ਨਹੀਂ ਹੈ; ਕੁਝ ਵੀ ਸੋਖਿਆ ਨਹੀਂ ਜਾਂਦਾ, ਕੁਝ ਵੀ ਬਾਹਰ ਨਹੀਂ ਨਿਕਲਦਾ।', "ਇੰਜੀਨੀਅਰ ਹਰ ਥਾਂ ਇਸ 'ਤੇ ਉਸਾਰੀ ਕਰਦੇ ਹਨ।", 'ਇੱਕ ਆਪਟੀਕਲ ਫਾਈਬਰ ਸ਼ੀਸ਼ੇ ਦਾ ਇੱਕ ਧਾਗਾ ਹੈ ਜਿਸ ਦੀਆਂ ਕੰਧਾਂ ਤੋਂ ਰੋਸ਼ਨੀ ਕਦੇ ਬਚ ਨਹੀਂ ਸਕਦੀ, ਇਸ ਨੂੰ ਕਿਲੋਮੀਟਰਾਂ ਤੱਕ ਮੋੜਾਂ ਦੁਆਲੇ ਉਛਾਲਦੀ ਹੋਈ।', 'ਦੂਰਬੀਨਾਂ ਦੇ ਅੰਦਰਲੇ ਪ੍ਰਿਜ਼ਮ ਰੋਸ਼ਨੀ ਦੇ ਰਸਤੇ ਨੂੰ ਨਾਜ਼ੁਕ ਕੋਣ ਤੋਂ ਪਰੇ ਰੱਖੀਆਂ ਸਤਹਾਂ ਨਾਲ ਮੋੜਦੇ ਹਨ, ਸ਼ੀਸ਼ਿਆਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਦਲ ਦਿੰਦੇ ਹਨ।', 'ਅਤੇ ਹੀਰੇ ਦਾ ਛੋਟਾ ਜਿਹਾ ਨਾਜ਼ੁਕ ਕੋਣ ਇਸ ਦੀ ਚਮਕ ਹੈ: ਜੋ ਰੋਸ਼ਨੀ ਅੰਦਰ ਜਾਂਦੀ ਹੈ ਉਹ ਫਸ ਜਾਂਦੀ ਹੈ, ਇੱਕ ਪਹਿਲੂ ਤੋਂ ਦੂਜੇ ਪਹਿਲੂ ਤੱਕ ਉਛਾਲੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਚਮਕਾਂ ਵਿੱਚ ਤੁਹਾਡੀ ਅੱਖ ਨੂੰ ਵਾਪਸ ਮਿਲਦੀ ਹੈ।', 'ਰੋਸ਼ਨੀ ਨੂੰ ਮੋੜੋ, ਰੋਸ਼ਨੀ ਨੂੰ ਫਸਾਓ — ਇਹੀ ਉਹ ਸੰਦ-ਪੇਟੀ ਹੈ ਜੋ ਅੱਗੇ ਆਉਣ ਵਾਲੇ ਲੈਂਜ਼ ਐਪੀਸੋਡ ਖਰਚ ਕਰਨਗੇ।']]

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
        with open(os.path.join(SUBS, f"total-internal-reflection.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "total-internal-reflection.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Total Internal Reflection: The Bend That Gives Up'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is the Critical Angle? ({NAMES[lang]})",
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
