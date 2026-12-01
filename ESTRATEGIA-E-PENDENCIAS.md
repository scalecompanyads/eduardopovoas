# LP – Dr. Eduardo Póvoas Alves | Estratégia e pendências

## 1. Estratégia e promessa central
- **Promessa:** "Entenda seus direitos antes de decidir." O foco é dar clareza e segurança ao trabalhador. Nada de promessa de resultado (Provimento OAB 205/2021).
- **Gancho:** espelha o anúncio ("Advogado Trabalhista em SP" + "Foi demitido, enfrenta problemas no trabalho...") para manter a coerência anúncio → página.
- **Conversão única:** formulário → WhatsApp. Todos os CTAs ("Falar com um advogado trabalhista") e o botão flutuante abrem o formulário (modal), nunca o WhatsApp direto, para que o lead seja sempre capturado.

## 2. Estrutura (ordem das seções)
1. Topbar branca flutuante: logo, selo OAB/SP e CTA
2. Hero azul-marinho: chamada "Advogado Trabalhista em SP", H1, subtítulo, CTA, foto recortada e faixa animada com as áreas
3. Situações: carrossel com 9 cards (demissão/verbas, rescisão indireta, horas extras, intervalo, sem carteira, insalubridade/periculosidade, assédio moral, acidente, doença do trabalho). Os 4 novos foram pedidos pelo cliente em 01/12/2026.
4. Comparativo (preto): pedir demissão sem orientação × com orientação, que responde à objeção "medo de perder direitos"
5. Na avaliação inicial: 3 colunas (análise, irregularidades, caminhos)
6. Como funciona: 3 passos
7. Prazos: 2 anos / 5 anos / provas
8. Sobre o Dr. Eduardo: foto, OAB SP/PB, 10+ anos
9. Diferenciais (preto): 4 itens do briefing
10. Onde atende: online, escritório em Tatuí, cidades da campanha e mapa
11. FAQ com as 8 objeções do briefing
12. CTA final com formulário fixo na página
13. Rodapé: contato, endereço, OAB e aviso ético

## 3. Visual
- Mesma linguagem da LP v2 da JRFB: DM Serif Display + Montserrat, títulos editoriais em caixa alta, topbar branca flutuante, botões verdes em pílula, carrossel de situações, comparativo em preto, prazos em números grandes e FAQ com coluna fixa.
- O vermelho da JRFB virou o azul-marinho (#0f2233) e o dourado (#c9a25a) da logo do Dr. Eduardo.
- No hero, a foto do Dr. Eduardo tem o fundo recortado.
- Para editar: altere `src.html` e rode `python build.py`, que gera o `index.html` (FAQ + ícones).

## 4. Técnico
- HTML estático único (`index.html` + `/img`), sem dependências. Pode ser hospedado em qualquer servidor.
- Redirect: `wa.me/5515991110449` com mensagem pré-preenchida (nome, cidade e situação).
- Captura UTMs/gclid/fbclid e dispara `dataLayer.push({event:"generate_lead"})`. Fica pronto caso o GTM seja instalado depois (o briefing diz "não").
- `CONFIG.webhook` no script permite enviar o lead a um CRM, Make ou planilha antes do redirect (fica vazio por padrão).

## 5. Pendências (confirmar com o cliente)
- [ ] **Bio/trajetória, formação e especializações:** o briefing pede, mas não foram enviadas. O texto atual usa apenas dados públicos do site (10+ anos, OAB/SP 547765, OAB/PB 23.807).
- [ ] **WhatsApp de destino:** confirmar se é (15) 99111-0449, número tirado do site de referência.
- [ ] **Salvar leads:** os leads devem ficar registrados em algum lugar (CRM/planilha)? Hoje vão só para o WhatsApp. Se o usuário fechar antes de enviar a mensagem, o lead se perde.
- [ ] **Endereço:** confirmar se "R. Chiquinha Rodrigues, 47, Sala 4 – Tatuí/SP" deve aparecer, já que a campanha é para SP capital e região.
- [ ] **Depoimentos/provas sociais:** não foram enviados, então não foram incluídos (atenção às regras da OAB caso sejam enviados).
- [ ] **Domínio/subdomínio** de publicação da LP.
- [ ] **Política de privacidade:** criar a página e linkar no rodapé/consentimento.
- [x] Carrossel de situações com fotos reais de banco (Freepik/Magnific, sem IA). Originais em `stock-src/`. Banco usado pelo plano pago da conta Magnific: confirmar se a licença cobre o uso na LP sem atribuição.
- [ ] A segunda foto ("Imagem do ChatGPT…") é gerada por IA: confirmar se o cliente aprova o uso público das duas fotos.
