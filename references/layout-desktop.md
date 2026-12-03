# Espaçamento desktop

## Medir e gerar

1. Isole a área útil da página. Em dois ou três frames em que as seções internas estejam estabilizadas, anote a largura útil `L` e as coordenadas esquerda e direita do conteúdo principal. Use títulos, limites dos cards e bordas das colunas. Calcule `esquerda/L` e `direita/L`. Por exemplo, em uma captura de 1162 px com limites em 227 e 938 px, o conteúdo ocupa cerca de 61% da largura. Esse valor pertence à captura de exemplo. Use a medida de cada nova referência.
2. Mapeie o hero separadamente. Observe a altura da primeira dobra, o tamanho relativo da manchete, a posição da navegação e dos CTAs, a largura do retrato ou produto e as áreas de respiro. Escolha o enquadramento de cada bloco pela largura da página e pela altura das seções que ele contém. Use blocos horizontais quando precisar representar uma dobra ampla.
3. No prompt, descreva a página como uma captura frontal em viewport desktop. Declare os limites do conteúdo, quais elementos podem cruzá-los e quanto espaço vertical a seção pede. Exemplo para a medição acima. “Fundo até as duas bordas. Entre 19,5% e 80,7% da largura, alinhe o título à esquerda e três cartões abaixo. Reserve as laterais para a cor de fundo. A faixa panorâmica pode ocupar a largura inteira.” Adapte a frase para cada enquadramento e conserve o tamanho relativo da tipografia.
4. Confira em escala semelhante à referência. Se o gerador preencher demais a tela, faça o ajuste descrito a seguir em faixas com fundo lateral uniforme ou de baixa variação. Se as laterais contiverem pessoas, fotos detalhadas, texturas direcionais ou elementos que possam deformar na emenda, ajuste o prompt e regenere só a faixa afetada.

## Corrigir a largura na montagem

Use `--layout-desktop` somente nas faixas que precisam de correção. O plano JSON permite combinar seções contidas com faixas panorâmicas dentro de um mesmo bloco. A arte central muda de escala proporcionalmente. Apenas os dois trechos laterais de fundo se alongam para preencher a página. A montagem embute os pixels das imagens sem redimensionar os arquivos de origem.

```json
{
  "janela": [0.195, 0.807],
  "faixas": [
    {"bloco": 2, "linhas": [0, 447], "conteudo": [241, 1295], "limites": [150, 1386]},
    {"bloco": 3, "conteudo": [206, 1338], "limites": [150, 1386]},
    {"bloco": 4, "linhas": [270, 1024], "conteudo": [237, 1300], "limites": [150, 1386]}
  ]
}
```

- `janela` são as duas posições relativas medidas na referência, entre 0 e 1. Uma faixa pode declarar sua própria `janela` quando a referência usar outra largura ou alinhamento.
- `bloco` é a posição da imagem na sequência, começando em 1. Meça os demais campos em pixels da imagem de arte gerada, após aplicar eventuais cortes de topo e base. `linhas` é o intervalo vertical da faixa, com topo incluído e base excluída. Omitir `linhas` aplica o ajuste ao bloco inteiro.
- `conteudo` são os limites horizontais atuais dos elementos que devem alinhar com a janela. `limites` são as duas linhas verticais onde começará o ajuste do fundo. Posicione-as fora de títulos, cards, contornos e sombras, dentro de áreas de transição suaves. Ao omitir `limites`, o script usa a metade de cada respiro lateral. Confira visualmente se esses pontos ficam sobre o fundo.
- As partes que o plano não listar conservam a largura original. No exemplo, o hero continua panorâmico e uma faixa decorativa no topo do bloco 4 ocupa a tela toda.

```sh
python scripts/montar.py --saida "Landing-Desktop.pdf" --titulo "Nome do conceito" --layout-desktop "layout.json" --previa "previa.png" -- "01.png" "02.png" "03.png" "04.png"
```

Confira no PDF final o alinhamento das bordas do conteúdo, a continuidade dos fundos nas emendas, a escala da manchete no hero em relação ao miolo e a legibilidade das legendas. Quando a arte gerada já se alinhar à referência, monte diretamente sem o plano de correção.
