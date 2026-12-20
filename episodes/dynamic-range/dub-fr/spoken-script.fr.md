# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — spoken script (Français, dub)

Voice: Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k),
the owner's pick for the French dub (Nov 27, 2026 — see
ep1-intro/dub-fr/casting-fr.md). Adapted from script.fr.md to spoken
form, following the Ep1–Ep5 dub-fr conventions exactly: acronyms as
spaced letter names ("S D R", "C R T"), the standard's name written as
words ("B T mille huit cent quatre-vingt-six"), em dashes turned into
colons/commas; all other numbers were already in words in the source.
Seven beats, aligned 1:1 with the English audio-umbrella beat1–beat7
files. Beat 2 carries the SDR-qualified wording of the corrected
English narration (Nov 29, 2026).

## Beat 1 — Dynamic range: count in stops
"La plage dynamique est un rapport : la plus grande valeur qu'un système peut traiter, divisée par la plus petite. Pour la lumière, on la compte habituellement en stops. Un stop, c'est un doublement de la lumière. Deux stops, quatre fois plus. Dix stops, environ mille fois plus. Une scène réelle au coucher du soleil peut contenir quatorze stops ou plus, de l'ombre profonde au ciel éclatant. Cet écart, entre le plus lumineux et le plus sombre, c'est la plage dans laquelle tout le reste doit entrer."

## Beat 2 — The squeeze
"Voici le problème. Les appareils photo peuvent tout capturer, et les fichiers peuvent tout conserver : mais un écran S D R ne peut pas tout afficher. Un bon écran S D R arrive à peine à huit ou neuf stops. La scène en a quatorze. Donc, quelque part entre le monde et votre écran, la plage doit rétrécir. Ce rétrécissement s'appelle la compression de plage dynamique. Mal faite, les ombres s'écrasent vers le noir et les hautes lumières brûlent vers le blanc. Bien faite, tout survit, simplement plus rapproché."

## Beat 3 — Gamma: a deliberate bend
"L'outil le plus ancien pour cette compression, c'est le gamma. Le gamma est une loi de puissance : V sortie égale A fois V entrée, élevé à la puissance gamma. Avec A égal à un, l'entrée et la sortie vivent toutes deux entre zéro et un. Augmentez la puissance, et les tons moyens et les ombres montent ou descendent, pendant que le noir reste noir et le blanc reste blanc. Le gamma n'est pas un défaut des anciens écrans. C'est une courbure délibérée, appliquée exprès."

## Beat 4 — Why gamma works: your eyes
"Pourquoi courber le signal, au fond ? Parce que vos yeux font quelque chose de semblable. La perception humaine de la luminosité suit à peu près une fonction de puissance. Vous êtes bien plus sensible aux petites différences dans le noir que dans le clair. Dans l'ombre, un pas minuscule est évident. En pleine lumière, le même pas est invisible. L'encodage gamma dépense donc les bits limités là où vos yeux remarquent, et les économise là où ils ne remarquent pas. Sans lui, les hautes lumières accaparent des bits que personne ne peut voir, et les ombres se désagrègent en bandes visibles."

## Beat 5 — BT.1886: gamma as transfer function
"Dans l'épisode précédent, nous avons rencontré les fonctions de transfert qui font passer la lumière en nombres, puis en sens inverse. Le gamma est la fonction de transfert du monde S D R. La norme d'affichage de référence, B T mille huit cent quatre-vingt-six, définit le côté écran comme une loi de puissance pure, avec un gamma de deux virgule quatre. Ce nombre n'est pas un hasard : il approxime la réponse des anciens tubes C R T autour desquels tous les premiers écrans ont été construits. Chaque écran S D R que vous possédez est étalonné par rapport à elle."

## Beat 6 — Tone mapping
"Le tone mapping est la compression moderne, plus intelligente. Au lieu d'une seule courbe fixe pour tout, il fait correspondre une scène à grande plage dynamique à la plage limitée d'un écran, scène par scène. Le but n'est pas seulement de faire entrer les nombres. C'est de préserver le détail et l'apparence des couleurs de l'original : la texture dans les nuages, les visages dans l'ombre. Et il protège la marge des hautes lumières, la partie la plus lumineuse de la scène, en l'arrondissant en douceur au lieu de l'écrêter à plat vers le blanc."

## Beat 7 — The toe and the shoulder
"Ce roulement en douceur a un nom, et son jumeau du bas aussi. Les courbes filmiques empruntent leur anatomie au film. L'extrémité haute de la courbe, c'est l'épaule : au lieu de filer droit vers le plafond et d'écrêter, elle s'incurve et comprime les hautes lumières les plus éclatantes. L'extrémité basse, c'est le pied : il s'aplatit graduellement et comprime les ombres les plus profondes au lieu de les faire tomber d'une falaise. Le milieu reste droit, donc les tons moyens gardent leur contraste normal. Et c'est ainsi qu'on atteint plus de stops. Les stops au-delà de la plage de l'écran ne sont pas jetés : ils sont compressés dans le pied et dans l'épaule, plusieurs stops de hautes lumières pliés dans le roulement. Ils gardent moins de séparation que les tons moyens, mais ils survivent. La douceur plutôt que la disparition."
