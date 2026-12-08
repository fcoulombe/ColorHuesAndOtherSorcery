# What is HDR10 and HDR10+? — Français

Machine-draft subtitles text (sentence-aligned with the English narration). The recorded narration is English only; these are the published subtitle tracks.

## Beat 1 — The Open Baseline

L'épisode HDR a laissé deux noms se partager un seul passage : HDR10 et HDR10+.

Cet épisode leur donne le leur.

Commençons par HDR10.

En 2015, la Consumer Electronics Association — l'organisme aujourd'hui appelé Consumer Technology Association — l'a annoncé — pas une technologie nouvelle, mais un profil : une recette fixe assemblée à partir d'éléments que cette série a déjà rencontrés.

La courbe PQ, ST 2084, de l'épisode PQ.

La couleur Rec. 2020.

Dix bits.

Et un ingrédient nouveau : les métadonnées — un petit bloc de chiffres qui voyage avec l'image et la décrit.

La recette était ouverte, et libre pour quiconque voulait construire dessus.

Elle est devenue le plancher de toute l'industrie : la base obligatoire du Blu-ray Ultra HD — chaque disque HDR le transporte, et chaque lecteur doit le lire — et le seul format HDR que chaque écran HDR est censé lire.

Quoi d'autre qu'un écran prenne en charge, il prend en charge celui-ci.

## Beat 2 — Metadata Steers the Curve

Le nouvel ingrédient, ce sont les métadonnées — alors démontons-les.

Elles viennent en deux parties.

La première, normalisée sous le nom de ST 2086, décrit l'écran de mastering — l'écran sur lequel le film a été finalisé : ses primaires rouge, verte et bleue, son point blanc, et la lumière la plus forte et la plus faible qu'il pouvait montrer.

La seconde partie décrit le film lui-même : MaxCLL, le pixel le plus lumineux de tout le film, et MaxFALL, la moyenne d'image la plus lumineuse.

Maintenant, le point clé : rien de tout cela ne touche les pixels.

Une image PQ est absolue — chaque valeur est une luminosité réelle, jusqu'à dix mille nits.

Votre téléviseur ne peut presque certainement pas atteindre la luminosité du master, alors avant de pouvoir montrer quoi que ce soit, il doit replanifier l'image pour sa propre plage, plus petite.

Cette replanification, c'est le tone mapping, et les métadonnées en sont l'entrée.

Sachant où l'écran de mastering plafonnait, et où le film lui-même plafonne vraiment, le téléviseur trace sa courbe entre ces chiffres et son propre pic : fidèle là où il peut l'être, en atténuation douce là où il ne peut pas.

Sans les métadonnées, il devinerait — écrêtant tout ce qui dépasse son propre pic, ou écrasant toute l'image vers le bas en rendant tout plus sombre.

Les métadonnées ne changent aucun pixel.

Elles orientent le calcul que traverse chaque pixel.

## Beat 3 — Scene by Scene

Mais une seule description doit servir tout le film, et les films ne sont pas uniformes.

Imaginez un film masterisé à quatre mille nits pour une seule explosion, et éclairé à la bougie partout ailleurs.

La courbe statique est planifiée autour de l'explosion.

Scène après scène à la bougie se retrouve alors comprimée dans le bas d'une plage qu'elle n'utilise jamais — plus sombre et plus plate qu'au mastering.

La description est vraie.

Elle est juste vraie pour la mauvaise scène.

En 2017, Samsung, Panasonic et 20th Century Fox ont formé une alliance autour de la solution : HDR10+, ses métadonnées dynamiques normalisées sous le nom de ST 2094-40 — ouvert et libre de redevances, comme HDR10 lui-même.

La solution : arrêter de décrire le film une seule fois, et commencer à le décrire scène par scène.

Au mastering, chaque scène est mesurée et reçoit ses propres métadonnées : son pixel le plus lumineux, sa luminosité moyenne, la façon dont sa lumière se répartit entre le sombre et le clair, et des paramètres pour la courbe de tonalité elle-même.

Les métadonnées se mettent maintenant à jour à chaque changement de plan, et l'écran retrace sa courbe pour la scène qu'il montre réellement.

La scène à la bougie est planifiée comme une scène à la bougie.

L'explosion est planifiée comme une explosion.

## Beat 4 — An Extra Layer

Et voici ce qui lui a permis de se répandre : HDR10+, c'est HDR10, plus une couche.

Sous les métadonnées dynamiques se trouve la même image PQ, portant les mêmes métadonnées statiques que toujours.

Un écran qui ne parle que HDR10 ne voit jamais la couche supplémentaire.

Il lit les chiffres statiques et fait son tone mapping comme il l'a toujours fait — le même flux se lit, correctement, sur l'écran plus ancien.

Un écran qui parle HDR10+ lit aussi la couche, et replanifie à chaque scène.

Rien dans l'image n'a changé.

Ce qui a changé, c'est la part du plan qui voyage avec elle : une description pour tout le film, ou une nouvelle à chaque changement de plan.

Il reste un système à métadonnées dynamiques — celui qui est venu avant tout cela, et celui qui n'est pas ouvert.

C'est le prochain épisode.
