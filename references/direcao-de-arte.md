# Decisões de direção de arte

## Encontrar o que torna a referência reconhecível

Olhe a página inteira uma vez antes de escolher o nicho. Identifique onde o olho entra, onde desacelera e o que recebe espaço suficiente para ser examinado. Registre de dois a quatro traços observáveis e o que cada um faz. “Cinematográfico” sozinho não orienta a geração. “Retrato em meia-luz à direita, título serifado ocupando três linhas à esquerda e ombro iluminado atravessando a faixa clara” já determina enquadramento, escala de texto e emenda. Uma página clara e silenciosa pode pedir fotografia difusa e tipografia pequena. Siga a referência mesmo quando ela fugir ao estilo da última peça.

Dentro do nicho da referência ou de um vizinho, escolha a nova oferta pelo que ela permite **mostrar**. Se o produto original ganha credibilidade ao ser aberto em detalhe, encontre algo do novo negócio que possa ser examinado do mesmo modo. Um desenho técnico com medidas pode inspirar uma ficha de restauro com amostras de pigmento e anotações. Crie um objeto, conteúdo, pessoa e marca próprios. O visitante deve reconhecer o parentesco visual e entender imediatamente a nova oferta.

## Do mapa à decisão de corte

Faça este registro internamente, em uma linha por trecho. Use termos curtos. Uma sequência contínua pode ter várias artes e um único fundo.

| Trecho da referência | Geometria e conteúdo | Equivalente novo | Ponto de corte |
| --- | --- | --- | --- |
| Primeira dobra | Fundo escuro panorâmico, título em três linhas, silhueta invade o claro | Retrato e chamada originais, mesma relação de escala | Depois do fim da silhueta e de sua sombra |
| Miolo claro | Diagnóstico em três itens, intervalo amplo, explicação e produto aberto em detalhe | Três problemas próprios, solução explicada e demonstração legível | Entre diagnóstico e solução, no fundo claro |
| Oferta | Preço como maior elemento, condições próximas ao botão | Preço e condições coerentes do novo produto | Depois do conjunto da oferta |

Os exemplos descrevem uma composição possível. Para cada referência, preencha o mapa com os elementos efetivamente presentes. Quando a geometria estiver legível, registre altura do trecho dividida pela largura útil, posição das colunas e tamanho do título em relação ao corpo. Para capturas desconectadas, marque a estimativa como aproximada.

**Um teste para o miolo branco.** Imagine que a seção mostra três problemas, explica o método e abre o produto para o visitante ver por dentro. Se tudo virar três cards e uma miniatura ilegível, a página perdeu a demonstração. Gere uma faixa para os problemas e outra para explicação e produto aberto, com espaço para ler um exemplo real. Se a demonstração ainda ficar pequena, dê a ela uma faixa própria. Una as artes na mesma cor de fundo. A altura final pode mudar porque a nova oferta tem outra copy; a leitura ainda deve ter a mesma cadência. Aumentar o espaço vazio em torno de uma miniatura minúscula não recupera o detalhe.

## Briefing curto para cada imagem

Preencha só os campos que afetam a arte. Use a mesma ficha tanto no gerador integrado como ao entregar prompts a outro ambiente.

```text
Bloco [posição] · [função da seção] · [largura e altura ou proporção].
Identidade da nova página: [cores, famílias/contraste tipográfico, luz, material].
Do trecho [frame/página/faixa], adaptar [recurso distintivo e sua função].
Cena original: [sujeito/produto, gesto, recorte, direção da luz e fundo].
Grade: [limites laterais, alinhamentos, escala do assunto, espaço entre grupos].
Conteúdo em ordem de leitura: [título, corpo, prova visual, CTA ou condições].
Copy final: [texto exato a renderizar pelo gerador].
Componentes: [forma, cor, escala e relação entre CTA, cards e texto da referência].
Topo recebe [fundo/elemento]; base entrega [cor, textura e ponto de corte].
Arte plana frontal de landing desktop ou mobile, conforme a referência.
```

Em seções de conteúdo, fixe a copy antes da imagem. Confira se a geração resolveu imagem e layout juntos. Se houver um erro de caracteres ou valores, revise a menor área possível. Consulte os critérios da [exceção tipográfica](transicoes-e-copy.md#compor-texto-localmente-quando-necessário) antes de reservar espaço para texto separado. Em blocos sucessivos, leve adiante apenas o recorte anterior útil e as decisões de identidade. Isso reduz custo e evita repetir a primeira dobra inteira.

## Aprovar a entrega

- **Página inteira.** Compare as miniaturas com larguras iguais. Confira primeira dobra, peso visual do miolo, alternância de fundos e fechamento. A semelhança deve vir de escolhas visíveis de composição.
- **Leitura desktop ou mobile.** Siga a sequência com o mapa em mãos. O produto aberto, exemplo, comparação ou explicação que ancorava cada trecho ganhou um equivalente visível? Preço, parcelas e CTA fazem sentido juntos? Corrija lacunas localmente.
- **Emendas.** Amplie cada passagem. Procure cortes em mãos, sombras duplicadas, textura quebrada, cabeçalho repetido e degraus nas margens. Reposicione o corte antes de regenerar.
- **Entrega em lote.** Use nomes distintos ligados à linguagem visual, por exemplo “Grafite e papel recortado”. Varie nichos e modelos de negócio conforme o histórico disponível. Profissionais comuns podem reaparecer quando a pessoa, a proposta e a cena forem novas.
