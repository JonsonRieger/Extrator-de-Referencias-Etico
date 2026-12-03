# Planejar a emenda e a copy juntas

Para cada passagem marcante, observe o quadro anterior, a travessia e o quadro seguinte. Anote o elemento que atravessa, sua posição relativa à página, a ordem de sobreposição, o fundo exposto e o lugar em que o olhar reencontra o texto. Distinga o que se move na tela do que permanece preso à página. Escolha um estado estático legível quando houver animação. Adapte o recurso ao novo tema. Um rasgo pode virar a aba de um envelope, uma silhueta pode avançar sobre a próxima cor, um traço pode percorrer vários perfis.

## Escolher a montagem

- **Prolongar a primeira arte.** Gere nela a passagem inteira e um trecho do fundo seguinte. Faça o corte só depois da sombra, do objeto ou do relevo, em uma área de cor e textura compatíveis.
- **Unir duas seções.** Use uma única geração quando o texto couber na grade e na escala de leitura observadas. Reserve a altura de ambas no arquivo final. Quando faltarem pixels para o corpo de texto, preserve a arte e componha a copy exata em uma camada tipográfica, ou divida o conteúdo depois da passagem.
- **Compor em camadas.** Para uma silhueta que invade outra seção ou vários blocos sobre o mesmo cenário, gere o fundo uma vez e posicione os elementos em um mesmo sistema de coordenadas. Use PNG com alfa real para cada recorte. Acrescente uma terceira camada quando for preciso ocultar parte do primeiro plano, passar um elemento por trás de outro ou pôr a copy à frente. Um fundo único pode cobrir uma sequência ou a página inteira, de acordo com a referência. Preserve-o na posição original durante toda a montagem. Para um fundo muito longo, use arte na resolução necessária para seus detalhes e mantenha texto e fotografias em primeiro plano na escala nativa. Se precisar dividir a exportação, recorte faixas contíguas da composição já pronta.

No plano de composição, declare largura, altura, ordem das camadas e posições em pixels, com origem no canto superior esquerdo. Defina a largura de uma camada para redimensioná-la proporcionalmente. Use a chave opcional `cor` para o fundo sob as camadas, por exemplo `"#f3f2ef"`. O padrão é branco. Para exportar somente o primeiro plano com transparência, use `"#00000000"`. Os caminhos são relativos à pasta do plano. Exemplo para um retrato que atravessa uma emenda a 1.000 px:

```json
{"largura":1200,"altura":1600,"camadas":[
  {"imagem":"fundo-continuo.png","x":0,"y":0,"largura":1200},
  {"imagem":"retrato.png","x":680,"y":680,"largura":420,"recorte":true}
]}
```

Execute `python scripts/compor.py plano.json --saida faixa-pronta.png` e monte a faixa com `scripts/montar.py`. Para preservar texto selecionável, posicione a camada tipográfica sobre a arte nas mesmas coordenadas durante a exportação do PDF. Evite corrigir separadamente a largura de faixas que compartilham uma figura ou um fundo direcionado. Confira as silhuetas sobre claro e escuro, os halos, as sombras duplicadas, os trechos encobertos e a continuidade no PDF renderizado. Corrija só a camada afetada.

## Calibrar o volume de informação

Compare as seções no mesmo tamanho de desktop. Conte títulos, parágrafos, linhas de corpo, itens de listas, linhas dos comparativos e detalhes das ofertas. Para um trecho denso, estime também as palavras por seção ou por cartão usando alguns frames únicos. Desconte repetições da rolagem. Use isso como pauta para escrever texto novo com volume e hierarquia próximos. Preserve as explicações, os exemplos e as condições que dão significado às listas. Se enxugar a redação, confira que a coluna ainda tenha peso e leitura semelhantes. Abra espaço vertical ou use uma camada de texto revisável quando o bloco ficar apertado. Confira a leitura em tamanho de desktop e amplie a emenda antes da entrega.
