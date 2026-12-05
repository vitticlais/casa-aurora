# Casa Aurora: textos para a página do projeto

Desafio: **D-1 · Meu primeiro investimento internacional**

---

## Nome do projeto
Casa Aurora: do Pix à sua cota

---

## Resumo do projeto
A Casa Aurora é um jogo de cerca de 8 minutos, no celular ou no computador, para quem nunca investiu fora do país. Em vez de ler sobre cota, token e custodiante, o jogador faz o seu primeiro investimento internacional numa simulação. Ele paga com Pix em reais, vê o dinheiro virar euro e pega com o dedo a sua parte de uma casa em Lisboa. Depois recebe o token, registra uma venda entre donos, decide quem guarda a chave da carteira, recebe aluguel, atravessa 3 anos de mercado e câmbio e tenta vender a sua parte.

Antes de começar, o jogador diz quanto entende de cada tema e responde a 3 perguntas, com a opção "Não sei". No fim, faz um quiz de 9 perguntas e repete a autoavaliação. O jogo mostra o que mudou e gera um resultado em texto que ele pode compartilhar. Tudo roda no navegador, sem instalar nada, sem cadastro e sem dinheiro de verdade.

---

## Detalhes do projeto (documentação técnica)

**Problema.** Investir no exterior ficou acessível: com R$ 50 já dá para ter uma fração de um imóvel em outro país. Mas palavras como cota, token, custodiante e carteira soam como golpe ou como coisa de milionário. E quem entra sem entender confunde o token com a casa, ou o registro com uma garantia de lucro.

**Público.** Pessoas que já usam Pix no celular, mas nunca investiram fora do país. Partimos do que elas conhecem, o Pix, para chegar ao que é novo.

**O que a solução faz.** A casa é desenhada em 70 quadradinhos, e cada um é uma cota. Tudo o que acontece com o dinheiro do jogador aparece na casa, no saldo e no som.

| Etapa | O que o jogador faz | O que aprende |
|---|---|---|
| Ponto de partida | Autoavaliação e 3 perguntas de diagnóstico | Medição inicial |
| Valor | Escolhe R$ 50, R$ 200 ou R$ 500 | Cota é uma fração proporcional |
| Pix e câmbio | Paga segurando o botão e vê os reais virarem euros | Investir fora envolve câmbio e custos |
| Cota | Arrasta o dedo para pegar os seus quadradinhos | Cota não dá direito de morar nem de decidir sozinho |
| Token | Tokeniza a cota | O token é o comprovante digital. O custodiante guarda o bem |
| Registro | Registra uma venda entre dois donos | O registro prova a posse, não o valor |
| Carteira | Decora a própria chave ou enfrenta o custodiante fora do ar | Autocustódia e custodiante têm riscos diferentes |
| Aluguel | Recebe 3 meses, um com a casa vazia | O rendimento é proporcional e não é garantido |
| Três anos | Aposta e gira 3 anos, um deles sempre de câmbio | Risco de mercado e de câmbio |
| Venda | Vende com desconto ou espera um comprador | Risco de liquidez |
| Quiz e resultado | 9 perguntas, autoavaliação final e comparação | O que aprendeu e o que deve revisar |

**Como medimos o aprendizado.** Três ideias (cota, token e risco) são perguntadas antes do jogo, sem resposta certa revelada e com a opção "Não sei", e de novo no quiz. A autoavaliação de 1 a 5 em seis temas é feita antes e depois. O resultado mostra as duas comparações e explica cada erro.

**Como testar.** Abra o link da demo. O nome é opcional. Na etapa da cota, o botão "Pegar todas de uma vez" acelera o teste.

**Tecnologias.** Um único arquivo HTML, com CSS e JavaScript puros, sem bibliotecas, sem servidor e sem nenhuma requisição externa. Os sons são gerados no navegador. Funciona em modo claro e escuro, respeita a preferência por menos movimento e tem botão para desligar o som.

**Testes realizados.**
- Teste automatizado (Playwright) que joga do início ao fim em formato de celular e de computador, pelos dois caminhos da carteira. Confere as contas, o resultado antes e depois, a ausência de erros e de requisições externas.
- Testes com pessoas: Testamos com 3 pessoas reais (20, 22 e 24 anos): 2 já tinham investido e 1 já investiu no exterior. Duas relataram que conseguiram entender os conceitos (uma delas não os conhecia antes) e uma achou a dinâmica boa, mas sugeriu uma versão mais curta. Os relatos estão em TESTES.md..

**Limitações.** É uma simulação. A casa, os valores, o câmbio (R$ 6,25 por euro) e os eventos de mercado são fictícios. Spread, IOF e taxas são explicados, mas não entram nas contas. Token, carteira e registro são representações visuais, sem blockchain. A autoavaliação é subjetiva e o diagnóstico tem 3 perguntas, então os resultados são indícios de aprendizado, não prova estatística. O jogo não recomenda nenhum investimento real.

**Dados fictícios.** Todos os dados do jogo são fictícios. O jogo não coleta nem envia dados. O resultado só sai do aparelho se o jogador decidir compartilhá-lo.

**Componentes de terceiros.** O jogo não usa nenhum. O teste automatizado usa o Playwright para Python (licença Apache 2.0), apenas no desenvolvimento.

---

## Declaração de uso de inteligência artificial
Usamos o Claude, assistente de IA da Anthropic, como apoio na programação, nos textos e nos testes. A ideia, o conteúdo educativo e a decisão final sobre cada tela foram da equipe. O jogo não usa IA durante a partida.
