# Casa Aurora: do Pix à sua cota

Jogo de navegador, de cerca de 8 minutos, para quem nunca investiu fora do país. O jogador faz o seu primeiro investimento internacional numa simulação: paga com Pix em reais, vê o dinheiro virar euro, pega a sua cota de uma casa em Lisboa e enfrenta aluguel, mercado, câmbio e a hora de vender. No fim, um quiz e uma comparação antes e depois mostram o que ele aprendeu.

Projeto para o desafio **D-1 · Meu primeiro investimento internacional** do Hacklab Glina 2026.

**Demo:** https://github.com/vitticlais/casa-aurora

## Como testar
1. Abra o link da demo no celular ou no computador. Não precisa instalar nada, criar conta nem fazer login.
2. O nome é opcional. Toque em **Começar**.
3. Para ir mais rápido na etapa "Pegue a sua parte", use **Pegar todas de uma vez**.
4. No fim, **Enviar meu resultado** abre o compartilhamento do celular ou copia o resultado em texto.

Para rodar localmente, basta abrir `index.html` no navegador.

## O que o jogo ensina

| Etapa | O que o jogador faz | Conceito |
|---|---|---|
| Ponto de partida | Autoavaliação de 1 a 5 em seis temas e 3 perguntas de diagnóstico, com opção "Não sei" | Medição inicial |
| Valor | Escolhe R$ 50, R$ 200 ou R$ 500 e vê quantas cotas leva | Cota é uma fração proporcional |
| Pix e câmbio | Segura o botão para pagar e vê os reais virarem euros | Investir fora envolve câmbio e custos (spread, IOF, taxas) |
| Cota | Arrasta o dedo para pegar os seus quadradinhos | Cota não dá direito de morar nem de decidir sozinho |
| Token | Tokeniza a cota e recebe o cartão do token | O token é o comprovante digital. O custodiante guarda o bem |
| Registro | Registra uma venda entre dois donos | O registro prova a posse, não o valor |
| Carteira | Decora a própria chave ou depende de um custodiante fora do ar | Autocustódia e custodiante têm riscos diferentes |
| Aluguel | Recebe 3 meses, um com a casa vazia | Rendimento proporcional e não garantido |
| Três anos | Aposta e gira 3 anos. Um deles é sempre de câmbio | Risco de mercado e de câmbio |
| Venda | Vende com desconto ou espera um comprador | Risco de liquidez |
| Quiz | 9 perguntas com tempo e pontos | Verificação do aprendizado |
| Depois | Repete a autoavaliação e vê o resultado | Comparação antes e depois |

## Como o aprendizado é medido
- **Diagnóstico e quiz nos mesmos conceitos.** Três ideias (cota, token e risco) aparecem antes do jogo, sem feedback e com "Não sei", e de novo no quiz. O resultado mostra, por exemplo, "0/3 → 3/3".
- **Autoavaliação antes e depois**, de 1 a 5, em seis temas: cota, token, carteira e custodiante, registro, riscos e investir no exterior.
- **Quiz de 9 perguntas**, com explicação de cada erro.
- **Resultado em texto**, que o jogador pode mandar por WhatsApp ou e-mail. É assim que coletamos a evidência dos testes com pessoas. O jogo não envia nada sozinho.

## Tecnologias
- Um único arquivo HTML, com CSS e JavaScript puros, sem bibliotecas e sem servidor
- Sons gerados no navegador com a Web Audio API
- Fontes do próprio sistema. O jogo não faz nenhuma requisição externa
- Funciona no celular e no computador, em modo claro e escuro. Respeita a preferência por menos movimento e tem botão para desligar o som

## Testes realizados
- **Teste automatizado da jornada** (`tests/jornada_test.py`, com Playwright): joga do início ao fim no formato de celular (iPhone 13) e de computador, pelos dois caminhos da carteira. Confere as contas do câmbio, a presença de um ano de câmbio, o resultado antes e depois, o recomeço da partida, a ausência de erros no console e a ausência de requisições externas. Também confere que um nome com HTML não é interpretado como código.
- **Perfis simulados** (`tests/perfis_simulados.py`): três jogadores automáticos com comportamentos diferentes (iniciante no iPhone SE, investidor de renda fixa no computador e jovem que usa cripto no Pixel 7). Eles cobrem R$ 50, R$ 200 e R$ 500, chave certa e errada, custodiante, espera pelo comprador, respostas erradas e tempo esgotado no quiz. Esse teste revelou que o topo da tela quebrava em celulares pequenos, o que foi corrigido. **São testes automáticos de usabilidade, não testes com pessoas.**
- **Testes com pessoas:** ver `TESTES.md`.

Para rodar o teste automatizado:
```
pip install playwright && playwright install chromium
python3 tests/jornada_test.py "$(pwd)/index.html" capturas mobile self
python3 tests/jornada_test.py "$(pwd)/index.html" capturas desktop cust
```

## Dados fictícios e limitações
- A casa, os donos, o câmbio (R$ 6,25 por euro), o aluguel (0,5% ao mês) e os eventos de mercado são fictícios. Para caber na tela, a casa vale € 280 e tem 70 cotas de € 4.
- Spread, IOF, impostos e taxas são citados, mas não entram nas contas.
- O token, a carteira e o registro são representações visuais. Não há blockchain nem dinheiro de verdade.
- Os anos de mercado e o comprador são sorteados, então cada partida tem um resultado diferente.
- A autoavaliação é subjetiva e o diagnóstico tem só 3 perguntas. São indícios de aprendizado, não uma prova estatística.
- O jogo não recomenda nenhum investimento real.

## Componentes de terceiros
- **Jogo:** nenhum. Sem bibliotecas, fontes ou imagens externas.
- **Teste automatizado (só desenvolvimento, não vai para a demo):** Playwright para Python, licença Apache 2.0.

## Uso de inteligência artificial
Ver a declaração na página do projeto e em `TEXTOS_INSCRICAO.md`.

## Direitos
Código publicado para avaliação no Hacklab Glina 2026. Os direitos seguem o item 13 do edital do evento.
