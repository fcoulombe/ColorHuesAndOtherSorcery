# Episode 5 — What is a Color Space? — spoken script (Português (Portugal), dub)

Voice: Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k),
European Portuguese (pt-PT) track created per the owner's Dec 2, 2026
decision to split Portuguese into separate Brazilian and European
tracks. Adapted from script.pt-pt.md to spoken form, mirroring the
Brazilian dub-pt spoken script's beat segmentation and conventions:
acronyms as spaced letter names ("S R G B",
"R G B", "H S V", "L M S", "X Y Z", "C I E"), em dashes turned into colons/commas, numbers in words
(1931 as "mil novecentos e trinta e um"; D65/D50 as "D sessenta e
cinco" / "D cinquenta"). European Portuguese register of
script.pt-pt.md kept (estar a + infinitive forms where present,
clitic placement, tu/nós forms, AO90 spellings) — not Brazilianized.

## Beat 1 — Model vs space
"Um modelo de cor é apenas uma ideia: uma forma de escrever uma cor como um tuplo de números. Três números para R G B. Mas os números sozinhos não dizem a um ecrã o que mostrar. Um espaço de cor fixa esse modelo. Ele define os primários exatos, e o branco exato, para que os mesmos números signifiquem a mesma cor num dispositivo real, todas as vezes. Alguns espaços são até físicos: um livro de amostras impressas, cada uma com um nome e um número, que se compara a olho."

## Beat 2 — Color Gamut
"Depois de um espaço ser definido, ele só pode alcançar algumas cores, não todas. Esse conjunto alcançável é o seu gamut. Para um sistema de três primários, desenhamos o gamut como um triângulo. Cada ponto dentro do triângulo é uma cor que o espaço pode reproduzir, misturando os seus três primários em quantidades diferentes. Cada ponto fora está fora de alcance. Duas coordenadas bastam para localizar qualquer cor contida no triângulo: o seu x e o seu y no diagrama."

## Beat 3 — The chromaticity diagram
"Agora conheça o mapa por baixo de cada gamut: o diagrama de cromaticidade. Cada cor que um olho humano pode ver tem o seu lugar nele, fixado por duas coordenadas: o seu x e o seu y. Trace-as todas, e preenchem essa estranha forma de calçadeira. A sua borda curva é o lócus espectral: luz espectral pura, um comprimento de onda por vez. A borda reta é a linha dos roxos: as duas pontas misturadas, que nenhum comprimento de onda único pode produzir. Cada triângulo de gamut vive dentro dessa calçadeira, e nenhum pode jamais preenchê-la."

## Beat 4 — Primary Colors
"Os primários são os ingredientes: as três luzes, ou corantes, a partir dos quais tudo o resto é misturado. Mude-se um primário, e o triângulo inteiro muda. S R G B e Adobe R G B usam o mesmo modelo R G B, e partilham os seus primários vermelho e azul. Mas o Adobe R G B escolhe um primário verde mais verde, mais saturado. Esse único canto estica-se para fora, o triângulo cresce, e o espaço pode reproduzir verdes e cianos vivos que o S R G B simplesmente não consegue alcançar."

## Beat 5 — Remapping is geometry
"Mover uma cor de um espaço de cor para outro soa abstrato, mas imagine isto como geometria. Uma cor é um ponto num espaço tridimensional, e um gamut é um volume: num diagrama de cromaticidade, a sua sombra é um triângulo. O remapeamento levanta o volume inteiro e transporta-o para o novo espaço: esticado, girado, cisalhado. Entre dois espaços R G B, esse movimento é uma matriz de três por três. Os pontos que caem fora do novo volume não têm casa: são cortados, ou comprimidos de volta para dentro. E há uma armadilha quando o novo gamut é maior. Os seus valores de código são uma grelha: a oito bits, duzentos e cinquenta e seis passos por eixo. Espalhe essa grelha sobre um volume maior, e cada passo cobre mais cor. As cores do espaço menor acabam por usar apenas uma fração dos códigos: efetivamente menos bits por cor, uma quantização mais grosseira, um banding mais perto do que se pensa. É por isso que as conversões para gamut amplo pertencem aos dezesseis bits, ou ao ponto flutuante."

## Beat 6 — White points: white is a definition
"O branco parece óbvio, até ser preciso defini-lo. Num espaço de cor, o branco é um ponto escolhido, não um facto da natureza. D sessenta e cinco significa um branco como a luz do dia média, a seis mil e quinhentos kelvin. D cinquenta é mais quente, a cinco mil kelvin. Esses números são temperaturas de cor: a cor de um corpo negro aquecido até brilhar. Escolha a luz do dia como branco, depois corrija uma foto tirada sob luz interior laranja, e a imagem inteira entra em conflito consigo. Branco errado, cores erradas."

## Beat 7 — Transfer function
"Por fim, um espaço precisa de uma função de transferência: como a luz se transforma num sinal, e de volta. Na câmara, a O E T F, a função de transferência optoeletrónica, transforma a luz da cena num sinal de imagem. No ecrã, a E O T F faz o inverso, transformando o sinal de volta em luz. Juntem-se as duas e obtém-se a O O T F, da luz da cena até à luz exibida, geralmente não linear por projeto. Da próxima vez, vamos aprofundar-nos nas funções de transferência."

