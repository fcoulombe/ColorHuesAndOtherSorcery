# Episode 11 — What is DCI-P3? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Pointer's gamut
"Cet épisode parle de P3 — le grand triangle dans lequel les films sont conditionnés. Mais pourquoi ce triangle a-t-il exactement cette taille? Il n'a pas été choisi au hasard. En 1980, Michael Pointer a mesuré les couleurs que les surfaces réelles reflètent — peintures, tissus, peau, feuilles — sous une lumière diffuse. Cet ensemble mesuré, le gamut de Pointer, remplit 47,9 % du diagramme xy CIE 1931. Et depuis, c'est l'étalon auquel chaque espace de couleur est noté : quelle part du gamut de Pointer votre triangle peut-il couvrir? sRGB en couvre 69,4 %. P3 en couvre 86,9 %. Le Rec. 2020 en couvre 99,9 %. Alors quand cet épisode appelle P3 l'étalon du large gamut, il s'appuie sur une mesure."

## Beat 2 — DCI-P3
"DCI-P3 est un gamut de couleurs né au cinéma. Il a été introduit en 2005 par Digital Cinema Initiatives, dans le cadre de la spécification DCDM qui définit comment les films sont conditionnés pour la distribution en salles. Sur le diagramme de chromaticité, son triangle s'étend bien au-delà de sRGB."

## Beat 3 — Display P3
"Display P3 reprend ces mêmes primaires et les reconditionne en un espace d'affichage RGB ordinaire. Le point blanc passe à D65, le blanc standard des écrans du quotidien, et la courbe de transfert est la familière courbe sRGB. Apple l'a introduit en 2015, sur l'iMac et l'iPhone, et il est décrit dans le document SMPTE EG 432-1. Quand un téléphone ou un moniteur se vante de P3 aujourd'hui, c'est de ce P3-là qu'il s'agit."

## Beat 4 — Same triangle, different white
"Tracez les deux espaces, et les deux triangles se superposent exactement — mêmes primaires, même contour. Les vraies différences se cachent dans les détails. D'abord, le point blanc. DCI-P3 vise un blanc de salle spécial, nettement plus vert que la lumière du jour, tandis que Display P3 utilise le simple D65. Ensuite, le transfert. La version cinéma est un gamma pur de 2,6, masterisée pour une salle obscure à 48 candelas par mètre carré, et les films voyagent dans un DCP en X′Y′Z′ 12 bits. Display P3 fonctionne à la luminosité normale d'un écran, avec la courbe sRGB. Confondez les deux — étalonnez dans l'un, affichez-le comme l'autre — et les blancs dérivent, et les tons moyens changent de contraste. C'est le même P3, et ce n'est pas la même image."

## Beat 5 — The wide-gamut yardstick
"Et vous avez déjà rencontré P3 dans cette série, comme étalon du large gamut. Il se situe entre les deux triangles que vous connaissez déjà : un bon cran plus large que sRGB, et toujours bien à l'intérieur du Rec. 2020. Quand quoi que ce soit se vante de couleurs larges, P3 est la barre à laquelle il est mesuré."
