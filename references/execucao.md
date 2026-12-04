# Como começar, gerar e exportar

**No ChatGPT**, anexe o ZIP e a referência em uma conversa com leitura de arquivos, execução de código e geração de imagens. Se a interface não aceitar o ZIP, extraia a pasta e forneça o `SKILL.md` e os guias e scripts necessários ao ambiente de execução. Use este pedido:

> Abra o SKILL.md e aplique o método à referência anexa. Escolha um conceito original. Entregue uma landing em um PDF estático de página única. Preserve a direção de arte, o respiro desktop, a densidade de conteúdo e as transições.

**No Claude Code**, extraia a pasta de modo que o arquivo principal fique em `.claude/skills/criar-landing-video-pdf/SKILL.md` no projeto. Salve a referência no projeto e invoque, por exemplo, `/criar-landing-video-pdf referencias/landing.mp4`. Para uso pessoal entre projetos, a pasta também pode ficar em `~/.claude/skills/`. No Codex local, use `.agents/skills/criar-landing-video-pdf/` no projeto e invoque `$criar-landing-video-pdf`. A geração depende de uma ferramenta de imagem disponível no ambiente. Abaixo há uma forma de dividir a execução entre o chat e um gerador.

Execute os comandos a partir da pasta extraída da skill, com caminhos absolutos para arquivos que estiverem em outro diretório. Use Python 3.10 ou superior. Instale só as dependências ausentes, se o ambiente permitir. `extrair.py` usa `opencv-python-headless`, `numpy` e `Pillow`. `montar.py` usa `Pillow` e `reportlab`. A leitura de PDFs e a prévia renderizada usam `pymupdf`. Para instalar o conjunto completo, execute `python -m pip install -r requirements.txt`. Os scripts processam arquivos locais e não chamam serviços de imagem.

```sh
python scripts/extrair.py "video.mp4" --saida "analise"
python scripts/montar.py --saida "Landing-Original.pdf" --titulo "Nome do conceito" "01.png" "02.png" "03.png"
```

- Abra `analise/contato.jpg` para ver os timestamps, `analise/referencia.jpg` para ver os trechos alinhados e `analise/frames.json` para localizar capturas e interrupções. A ferramenta salva os frames aproveitados em `analise/frames/`. Ignore bandas cinzas de interrupção. Ajuste `--passo` para rolagem rápida e `--corte ESQUERDA TOPO DIREITA BASE` em pixels para retirar a interface do navegador. Preserve o respiro lateral que já pertence ao site. Se precisar de capturas pontuais adicionais, use outro diretório com `--tempos 0 0.8 4.1 8.2`.
- Para retirar espaço de encaixe, passe `--cortes 0:18 20:6 15:0 --` imediatamente antes dos nomes das imagens. Forneça um par `TOPO:BASE` por bloco. O PDF conserva a proporção e os pixels úteis sem redimensionar os arquivos de origem.
- Para verificar o PDF renderizado, instale `pymupdf` e acrescente `--previa "previa.png"`, ou use um renderizador de PDF disponível. Confira a miniatura e amplie emendas e textos. A prévia é para revisão interna.

## Se a referência já vier em PDF

Use o leitor visual do ambiente ou rode o primeiro comando a seguir. Ele gera uma miniatura por página com o enquadramento completo. Uma referência muito longa pode ter letras pequenas na miniatura. Para ler um detalhe, peça uma faixa em resolução de trabalho. O segundo exemplo recorta de 30% a 48% da altura da primeira página. Use diretórios de saída distintos.

```sh
python scripts/ler_pdf.py "referencia.pdf" --saida "analise-pdf"
python scripts/ler_pdf.py "referencia.pdf" --pagina 1 --faixa 0.30 0.48 --largura 1400 --saida "detalhe"
```

Em PDF paginado, examine a primeira e a última linha útil das páginas vizinhas. Reconstrua a sequência de leitura, descontando somente bordas de impressão ou cabeçalhos repetidos identificáveis. Preserve os espaços brancos que pertencem ao layout.

## Se a rolagem tiver saltos ou animações

Reduza o intervalo apenas no trecho duvidoso. Se não houver OpenCV, um frame pontual também pode ser obtido com `ffmpeg -ss 2.4 -i "video.mp4" -frames:v 1 "detalhe.png"`. Compare dois estados com um mesmo título ou cartão visível para estimar a distância real. Um vídeo com rolagem suave, sobreposição e uma breve pausa ao fim das animações facilita a leitura. Trabalhe também com velocidade variável. Em parallax ou seção fixa durante a rolagem, conte uma vez a área estática e selecione o estado que melhor explica o conteúdo.

## Continuação quando o chat tem recursos limitados

- Se o chat não aceitar MP4 ou não conseguir ler o arquivo, execute `extrair.py` localmente e anexe a folha de contato e os frames relevantes em PNG ou JPG. Se não houver Python disponível, capture manualmente os pontos-chave da rolagem e envie-os em ordem. Use esses frames para continuar a análise. Encaminhe somente componentes necessários, com resolução suficiente para ler hierarquia e elementos.
- Se houver um gerador de imagens disponível e autorizado, use-o para criar os blocos completos, com seus elementos visuais e tipografia. Se não houver, entregue um briefing curto, os prompts numerados prontos para colar e identifique os frames correspondentes. Peça que o usuário gere os blocos no gerador de sua escolha e devolva os arquivos numerados na resolução nativa. Quando voltarem ao chat, retome o encaixe pelo script. Nunca peça chaves de API no chat e não envie a referência a um serviço externo por conta própria.
- Se o chat não puder exportar, execute o comando de montagem local com os blocos gerados ou transfira os blocos para um chat com execução de código. Se receber blocos já gerados, prossiga para a revisão e a montagem sem repetir gerações.
