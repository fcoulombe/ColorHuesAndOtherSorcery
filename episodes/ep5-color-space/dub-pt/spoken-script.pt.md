# Episode 5 — What is a Color Space? — spoken script (Português, dub)

Voice: Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k),
Portuguese audition #6 — the only candidate whose audition fit
(0.947) sat inside the comfort band; the pick was delegated by the
owner (Nov 30, 2026 — see ep1-intro/dub-pt/casting-pt.md). Adapted
from script.pt.md to spoken form, following the dub-es/dub-fr
conventions exactly: acronyms as spaced letter names ("S R G B",
"R G B", "H S V", "L M S", "X Y Z", "C I E"), em dashes turned
into colons/commas, numbers in words (1931 as "mil novecentos e
trinta e um"; D65/D50 as "D sessenta e cinco" / "D cinquenta").
Brazilian Portuguese, você register, as in the source script.

## Beat 1 — Model vs space
"Um modelo de cor é apenas uma ideia: uma forma de escrever uma cor como uma tupla de números. Três números para R G B. Mas os números sozinhos não dizem a uma tela o que mostrar. Um espaço de cor fixa esse modelo. Ele define os primários exatos, e o branco exato, para que os mesmos números signifiquem a mesma cor em um dispositivo real, todas as vezes. Alguns espaços são até físicos: um livro de amostras impressas, cada uma com um nome e um número, que você compara a olho."

## Beat 2 — Color Gamut
"Depois que um espaço é definido, ele só pode alcançar algumas cores, não todas. Esse conjunto alcançável é o seu gamut. Para um sistema de três primários, desenhamos o gamut como um triângulo. Cada ponto dentro do triângulo é uma cor que o espaço pode reproduzir, misturando seus três primários em quantidades diferentes. Cada ponto fora está fora de alcance. Duas coordenadas bastam para localizar qualquer cor contida no triângulo: o seu x e o seu y no diagrama."

## Beat 3 — The chromaticity diagram
"Agora conheça o mapa por baixo de cada gamut: o diagrama de cromaticidade. Cada cor que um olho humano pode ver tem o seu lugar nele, fixado por duas coordenadas: o seu x e o seu y. Trace todas elas, e elas preenchem essa estranha forma de calçadeira. A sua borda curva é o lócus espectral: luz espectral pura, um comprimento de onda por vez. A borda reta é a linha dos roxos: as duas pontas misturadas, que nenhum comprimento de onda único pode produzir. Cada triângulo de gamut vive dentro dessa calçadeira, e nenhum pode jamais preenchê-la."

## Beat 4 — Primary Colors
"Os primários são os ingredientes: as três luzes, ou corantes, a partir dos quais tudo o resto é misturado. Mude um primário, e você muda o triângulo inteiro. S R G B e Adobe R G B usam o mesmo modelo R G B, e compartilham seus primários vermelho e azul. Mas o Adobe R G B escolhe um primário verde mais verde, mais saturado. Esse único canto se estica para fora, o triângulo cresce, e o espaço pode reproduzir verdes e cianos vivos que o S R G B simplesmente não consegue alcançar."

## Beat 5 — Remapping is geometry
"Mover uma cor de um espaço de cor para outro soa abstrato, mas imagine isso como geometria. Uma cor é um ponto em um espaço tridimensional, e um gamut é um volume: em um diagrama de cromaticidade, a sua sombra é um triângulo. O remapeamento levanta o volume inteiro e o carrega para o novo espaço: esticado, girado, cisalhado. Entre dois espaços R G B, esse movimento é uma matriz de três por três. Os pontos que caem fora do novo volume não têm casa: são cortados, ou comprimidos de volta para dentro. E há uma armadilha quando o novo gamut é maior. Seus valores de código são uma grade: a oito bits, duzentos e cinquenta e seis passos por eixo. Espalhe essa grade sobre um volume maior, e cada passo cobre mais cor. As cores do espaço menor acabam usando apenas uma fração dos códigos: efetivamente menos bits por cor, uma quantização mais grosseira, um banding mais perto do que você pensa. É por isso que as conversões para gamut amplo pertencem aos dezesseis bits, ou ao ponto flutuante."

## Beat 6 — White points: white is a definition
"O branco parece óbvio, até você precisar defini-lo. Em um espaço de cor, o branco é um ponto escolhido, não um fato da natureza. D sessenta e cinco significa um branco como a luz do dia média, a seis mil e quinhentos kelvin. D cinquenta é mais quente, a cinco mil kelvin. Esses números são temperaturas de cor: a cor de um corpo negro aquecido até brilhar. Escolha a luz do dia como seu branco, depois corrija uma foto tirada sob luz interna laranja, e a imagem inteira briga com você. Branco errado, cores erradas."

## Beat 7 — Transfer function
"Por fim, um espaço precisa de uma função de transferência: como a luz vira um sinal, e de volta. Na câmera, a O E T F, a função de transferência optoeletrônica, transforma a luz da cena em um sinal de imagem. Na tela, a E O T F faz o inverso, transformando o sinal de volta em luz. Junte as duas e você obtém a O O T F, da luz da cena até a luz exibida, geralmente não linear por projeto. Da próxima vez, vamos nos aprofundar nas funções de transferência."
