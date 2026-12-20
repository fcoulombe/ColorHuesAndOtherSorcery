# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — spoken script (Português (Portugal), dub)

Voice: Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k),
the settled Portuguese voice (Nov 30, 2026 — see ep1-intro/dub-pt/casting-pt.md).
European Portuguese (pt-PT) track, created Dec 2, 2026 per the owner's
decision to split Portuguese into separate Brazilian and European
tracks for every episode. Adapted from script.pt-pt.md to spoken
form, following the dub-pt conventions of Episodes 1–5 exactly:
acronyms as spaced letter names ("S D R", "C R T"), BT.1886 spoken
in full ("B T mil oitocentos e oitenta e seis"), em dashes turned
into colons/commas, all other numbers already in words in the
source. European Portuguese register preserved as in the source
script (estar a + infinitive, European clitic placement, nós forms,
AO90 spellings) — not Brazilianized.

## Beat 1 — Dynamic range: count in stops
"O alcance dinâmico é uma razão: o maior valor que um sistema consegue tratar, dividido pelo menor. Para a luz, costumamos contá-lo em stops. Um stop é uma duplicação da luz. Dois stops, quatro vezes mais. Dez stops, cerca de mil vezes mais. Uma cena real ao pôr do sol pode conter catorze stops ou mais, da sombra profunda ao céu brilhante. Essa distância, entre o mais brilhante e o mais escuro, é o intervalo onde tudo o resto tem de caber."

## Beat 2 — The squeeze
"Aqui está o problema. As câmaras podem capturar tudo isso, e os ficheiros podem guardá-lo, mas um ecrã S D R não pode mostrar tudo isso. Um bom ecrã S D R chega, no máximo, a oito ou nove stops. A cena tem catorze. Então, em algum ponto entre o mundo e o ecrã, o intervalo tem de encolher. Esse encolhimento chama-se compressão de alcance dinâmico. Mal feita, as sombras esmagam para o preto e os realces estouram para o branco. Bem feita, tudo sobrevive, apenas mais próximo."

## Beat 3 — Gamma: a deliberate bend
"A ferramenta mais antiga para essa compressão é o gama. O gama é uma lei de potência: V saída igual a A vezes V entrada, elevado à potência gama. Com A igual a um, a entrada e a saída vivem ambas entre zero e um. Aumente a potência e os tons médios e as sombras sobem ou descem, enquanto o preto continua preto e o branco continua branco. O gama não é um defeito dos ecrãs antigos. É uma curvatura deliberada, aplicada de propósito."

## Beat 4 — Why gamma works: your eyes
"Porque curvar o sinal, afinal? Porque os nossos olhos fazem algo parecido. A perceção humana do brilho segue aproximadamente uma função de potência. Somos muito mais sensíveis a pequenas diferenças no escuro do que no claro. Na sombra, um passo minúsculo é óbvio. Em luz brilhante, o mesmo passo é invisível. Então a codificação gama gasta os bits limitados onde os nossos olhos reparam, e poupa-os onde não reparam. Sem ela, os realces acumulam bits que ninguém consegue ver, e as sombras desfazem-se em bandas visíveis."

## Beat 5 — BT.1886: gamma as transfer function
"No episódio anterior, conhecemos as funções de transferência que transformam luz em números e de volta. O gama é a função de transferência do mundo S D R. O padrão de exibição de referência, B T mil oitocentos e oitenta e seis, define o lado do ecrã como uma lei de potência pura, com um gama de dois vírgula quatro. Esse número não é um acidente: ele aproxima a resposta dos antigos tubos C R T em torno dos quais cada ecrã inicial foi construído. Cada ecrã S D R é calibrado em relação a ele."

## Beat 6 — Tone mapping
"O mapeamento tonal é a compressão moderna, mais inteligente. Em vez de uma curva fixa para tudo, ele mapeia uma cena de alto alcance dinâmico para o intervalo limitado de um ecrã, cena por cena. O objetivo não é apenas fazer caber os números. É preservar o detalhe e a aparência da cor do original: textura nas nuvens, rostos na sombra. E ele protege a margem dos realces, a parte mais brilhante da cena, ao suavizá-la em vez de a cortar plana para o branco."

## Beat 7 — The toe and the shoulder
"Essa suavização delicada tem um nome, e a sua gémea de baixo também. As curvas fílmicas tomam a sua anatomia do filme. A extremidade alta da curva é o ombro: em vez de correr reta até ao teto e cortar, ela dobra-se e comprime os realces mais brilhantes. A extremidade baixa é o pé: ele achata-se gradualmente e comprime as sombras mais profundas em vez de as deixar cair de um penhasco. O meio permanece reto, então os tons médios mantêm o seu contraste normal. E é assim que se alcançam mais stops. Os stops além do intervalo do ecrã não são deitados fora: são comprimidos para dentro do pé e do ombro, vários stops de realce dobrados na suavização. Eles carregam menos separação do que os tons médios, mas sobrevivem. O suave vence o perdido."
