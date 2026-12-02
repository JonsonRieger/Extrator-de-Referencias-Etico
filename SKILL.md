---
name: criar-landing-video-pdf
description: Cria uma landing page visual original em PDF vertical contínuo a partir de vídeo de rolagem, capturas ou PDF. Use para referências de web design cinematográfico, reprodução do espaçamento desktop e montagem de blocos gerados por IA, como no acervo Cinema LAND-IA.
---

# Criar landing visual a partir de vídeo

Receba o vídeo de rolagem, as capturas ordenadas ou um PDF. Use os frames existentes ou renderize o PDF quando a referência já estiver em um desses formatos. Entregue uma nova landing visual em PDF contínuo de uma página. Use geração de imagem para a arte e reserve código para extrair, alinhar, recortar e exportar. Execute diretamente quando os recursos estiverem disponíveis. Consulte [execucao.md](references/execucao.md) para comandos ou para continuar em ambientes com recursos limitados.

## Ler a página pela rolagem

1. Use `scripts/extrair.py` para amostrar o vídeo. Confira a folha de contato e a montagem temporária de cima a baixo. Use os timestamps para recuperar detalhes só quando necessário. Prefira frames nítidos com sobreposição e compare estados antes e depois se houver transições. Confira saltos, frames duplicados, cabeçalhos fixos e cortes. Quando houver lacunas, avalie as capturas dos dois lados. A montagem serve de referência interna.
2. Defina brevemente a paleta, a família tipográfica, os recortes, a luz, a densidade e o ritmo. Identifique também **dois a quatro recursos concretos que distinguem aquela página**, com o frame ou trecho onde aparecem. Observe a lógica de navegação entre seções, estratificação, composição das fotos, relação entre imagem e texto e efeitos revelados pela rolagem. Priorize o que muda a leitura ou a maneira de demonstrar o serviço.
3. Mapeie cada recurso para uma aplicação no novo negócio. Exemplo: os retratos sobrepostos, os arcos dourados e os recortes chanfrados de uma arquiteta podem aparecer numa consultoria de imagem com outro retrato e outra pose. O antes e depois de interiores pode virar uma galeria escalonada de uma camisa em três ocasiões. O checklist dos materiais entregues pode virar um guia de estilo fotografado ao lado de um lookbook. Preserve a função visual e construa suas próprias cenas, textos e ativos. Evite substituir esses recursos por uma sequência automática de hero, benefícios e cards.

## Preservar o espaçamento desktop

- Em referências desktop, meça as bordas internas em duas ou três seções representativas. Ignore as bordas do navegador. Use as posições relativas à largura útil para alinhar texto, CTAs, cards e colunas. Preserve assimetrias e variações intencionais. Em referências mobile, respeite a proporção e a densidade observadas.
- Observe o hero por conta própria. Identifique até onde se estendem o fundo, a navegação, o título e a imagem principal. Preserve a escala de uma dobra desktop e a separação entre fundo panorâmico e conteúdo contido quando a referência usar ambos. Trate faixas, fundos, fotos e elementos decorativos que atravessam a tela conforme a seção original.
- Passe os limites medidos em porcentagens ao gerador e confira os blocos renderizados com a mesma largura de visualização. Use [layout-desktop.md](references/layout-desktop.md) para medir a referência, orientar a geração e, quando as laterais forem só fundo, corrigir o alinhamento em `montar.py` sem regenerar a arte.

## Escolher conceito e blocos

- Crie um negócio, uma oferta e uma identidade próprios. Alterne entre serviços locais, profissionais independentes, produtos físicos, negócios digitais e B2B. Uma profissão pode voltar com outra pessoa, especialidade, composição e proposta. Use o histórico disponível para variar os casos. Em chat novo, escolha autonomamente um nicho apropriado diferente do da referência, salvo pedido contrário.
- Preserve proximidade de paleta, tipografia, contraste, intensidade, ritmo e acabamento. Adapte a lógica de seções e os tipos de elementos que fazem sentido para o novo negócio. Redesenhe a composição concreta. Crie outras marcas, fisionomias, cenas, produtos e textos. Use propostas fictícias identificáveis e deixe de fora depoimentos, certificações ou resultados inventados. O PDF deve usar somente a arte nova.
- Defina a ordem antes de gerar. Use blocos verticais com uma a três seções cada. Três a cinco é uma estimativa, sem teto fixo. Acrescente blocos quando uma demonstração, composição ou texto precisar de mais espaço. Economize cortando conteúdo redundante e evitando versões paralelas da mesma arte.
- Escolha largura e proporção consistentes, defina margens, escala dos títulos, cor do fundo e forma das transições. Reserve uma faixa lisa nas duas bordas de encaixe. Mantenha texto, rostos e produtos fora dessas faixas.

## Adaptar a oferta

- Quando a referência tiver uma seção de oferta, preserve seu papel visual na sequência. Observe o tamanho e a posição do preço, a disposição das condições e dos bônus, o cartão de garantia, o CTA e elementos como selos, faixas, comparativos ou mockups. Adapte os elementos relevantes à nova marca.
- Crie uma promessa e uma oferta fictícias para o novo conceito, com preço, parcelamento, condições de acesso, bônus ou garantia conforme o formato da referência. Escreva uma promessa específica ligada ao que o produto ensina, entrega ou ajuda a alcançar. Use exemplos conceituais para ilustrar entregáveis. Repita no prompt os textos e valores exatos que precisam aparecer, mantendo a hierarquia do preço e a oferta legível na grade desktop.
- Confira os preços e as condições na renderização, incluindo o total das parcelas quando exibido, e mantenha a identificação de projeto conceitual no PDF. Ajuste apenas o bloco afetado se o gerador alterar algum dado.

## Gerar e conferir

1. Gere o primeiro bloco. Use o trecho correspondente do vídeo como referência visual e explicite quais recursos serão adaptados. Peça uma imagem plana e frontal da seção, em português brasileiro por padrão, com copy curta, tipografia legível e resolução útil para PDF. Evite mockups de navegador, marca-d'água e ornamentos que não servem à composição.
2. Use o primeiro bloco como referência de continuidade para os próximos, junto dos recortes pertinentes da landing original. Declare o número do bloco, as seções, a copy exata, o novo enquadramento e as bordas de encaixe. Repita as características de identidade, escala e tom que devem passar entre blocos. Mostre cada seção uma vez.
3. Confira o conjunto lado a lado com a referência. Os recursos identificados devem ser perceptíveis no resultado. Se houver uma composição genérica, uma mudança de identidade, texto ilegível ou um defeito de emenda, ajuste somente o trecho afetado. Use a resolução nativa das imagens geradas.
4. Use `scripts/montar.py` na ordem escolhida. Recorte só o excedente de encaixe, preserve a proporção da arte e exporte em uma única página contínua. Faça o fundo de cada seção chegar às bordas da página. Renderize o PDF para verificar as emendas, a leitura, a hierarquia, o respiro lateral e o rodapé.

Entregue o link do PDF final, o nome do conceito e a contagem real de blocos e regenerações. Informe créditos somente se houver medição real. Mantenha a comunicação curta. Se faltar um gerador de imagem ou o chat não expuser vídeo ao executor, use o fluxo de continuação em [execucao.md](references/execucao.md).
