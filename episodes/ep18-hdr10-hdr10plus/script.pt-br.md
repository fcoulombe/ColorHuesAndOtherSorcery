# What is HDR10 and HDR10+? — Português (Brasil)

Machine-draft subtitles text (sentence-aligned with the English narration). The recorded narration is English only; these are the published subtitle tracks.

## Beat 1 — The Open Baseline

O episódio HDR deixou dois nomes dividindo um único trecho: HDR10 e HDR10+.

Este episódio dá a eles um trecho próprio.

Comece pelo HDR10.

Em 2015, a Consumer Electronics Association — o órgão hoje chamado Consumer Technology Association — o anunciou — não uma tecnologia nova, mas um perfil: uma receita fixa montada com peças que esta série já conheceu.

A curva PQ, ST 2084, do episódio PQ.

A cor Rec. 2020.

Dez bits.

E um ingrediente novo: metadados — um pequeno bloco de números que viaja com a imagem e a descreve.

A receita era aberta, e gratuita para quem quisesse construir sobre ela.

Ela virou o piso de toda a indústria: a base obrigatória do Blu-ray Ultra HD — todo disco HDR o carrega, e todo reprodutor tem que reproduzi-lo — e o único formato HDR que todo display HDR deve reproduzir.

Seja o que mais uma tela suporte, ela suporta isto.

## Beat 2 — Metadata Steers the Curve

O ingrediente novo são os metadados, então vamos desmontá-los.

Eles vêm em duas partes.

A primeira, padronizada como ST 2086, descreve o display de masterização — a tela em que o filme foi finalizado: seus primários vermelho, verde e azul, seu ponto de branco, e a luz mais brilhante e mais escura que ele podia mostrar.

A segunda parte descreve o próprio filme: MaxCLL, o pixel mais brilhante de todo o filme, e MaxFALL, a média de quadro mais brilhante.

Agora o ponto-chave: nada disso toca os pixels.

Uma imagem PQ é absoluta — cada valor é um brilho real, até dez mil nits.

Sua televisão quase certamente não alcança o brilho que o master usou, então, antes de poder mostrar qualquer coisa, ela precisa replanejar a imagem para a sua própria faixa, menor.

Esse replanejamento é o tone mapping, e os metadados são a entrada dele.

Sabendo onde o display de masterização chegava, e onde o próprio filme realmente chega, a televisão desenha sua curva entre esses números e o seu próprio pico: fiel onde pode ser, com roll-off suave onde não pode.

Sem os metadados, ela estaria adivinhando — cortando tudo o que passa do seu próprio pico, ou esmagando a imagem inteira para baixo e deixando tudo mais escuro.

Os metadados não mudam nenhum pixel.

Eles orientam o cálculo pelo qual cada pixel passa.

## Beat 3 — Scene by Scene

Mas uma única descrição tem que servir ao filme inteiro, e filmes não são uniformes.

Imagine um filme masterizado a quatro mil nits por causa de uma única explosão, e iluminado a luz de velas no resto.

A curva estática é planejada em torno da explosão.

Cena após cena a luz de velas é então espremida no fundo de uma faixa que ela nunca usa — mais escura e mais plana do que foi masterizada.

A descrição é verdadeira.

Ela só é verdadeira sobre a cena errada.

Em 2017, Samsung, Panasonic e 20th Century Fox formaram uma aliança em torno da correção: HDR10+, seus metadados dinâmicos padronizados como ST 2094-40 — aberto e livre de royalties, como o próprio HDR10.

A correção é parar de descrever o filme uma vez só, e começar a descrevê-lo cena por cena.

Na masterização, cada cena é medida e recebe metadados próprios: seu pixel mais brilhante, seu brilho médio, como sua luz se distribui entre o escuro e o claro, e parâmetros para a própria curva de tons.

Os metadados agora se atualizam a cada corte, e o display redesenha sua curva para a cena que está realmente mostrando.

A cena a luz de velas é planejada como uma cena a luz de velas.

A explosão é planejada como uma explosão.

## Beat 4 — An Extra Layer

E aqui está a parte que o deixou se espalhar: HDR10+ é HDR10, mais uma camada.

Embaixo dos metadados dinâmicos está a mesma imagem PQ, com os mesmos metadados estáticos de sempre.

Um display que só fala HDR10 nunca vê a camada extra.

Ele lê os números estáticos e faz o tone mapping como sempre fez — o mesmo fluxo toca, corretamente, na tela mais antiga.

Um display que fala HDR10+ lê a camada também, e replaneja a cada cena.

Nada na imagem mudou.

O que mudou é quanto do plano viaja com ela: uma descrição para o filme inteiro, ou uma nova a cada corte.

Resta um sistema de metadados dinâmicos — o que veio antes de tudo isso, e o que não é aberto.

Esse é o próximo episódio.
