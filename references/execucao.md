# Execução portátil

Execute a partir da pasta extraída da skill. Use Python 3.10 ou superior. Instale só as dependências ausentes, se o ambiente permitir. `extrair.py` usa `opencv-python-headless`, `numpy` e `Pillow`. `montar.py` usa `Pillow` e `reportlab`. A prévia renderizada usa `pymupdf` opcional. Os scripts processam arquivos locais e não chamam serviços de imagem.

```sh
python -m pip install opencv-python-headless numpy Pillow reportlab
python scripts/extrair.py "video.mp4" --saida "analise"
python scripts/montar.py --saida "Landing-Original.pdf" --titulo "Nome do conceito" "01.png" "02.png" "03.png"
```

- Abra `analise/contato.jpg` para ver os timestamps, `analise/referencia.jpg` para ver os trechos alinhados e `analise/frames.json` para localizar capturas e interrupções. A ferramenta salva os frames aproveitados em `analise/frames/`. Ignore bandas cinzas de interrupção. Ajuste `--passo` para rolagem rápida e `--corte ESQUERDA TOPO DIREITA BASE` em pixels para retirar a interface do navegador. Preserve o respiro lateral que já pertence ao site. Se precisar de capturas pontuais adicionais, use outro diretório com `--tempos 0 0.8 4.1 8.2`.
- Para retirar espaço de encaixe, passe `--cortes 0:18 20:6 15:0 --` imediatamente antes dos nomes das imagens. Forneça um par `TOPO:BASE` por bloco. O PDF conserva a proporção e os pixels úteis sem redimensionar os arquivos de origem.
- Para verificar o PDF renderizado, instale `pymupdf` e acrescente `--previa "previa.png"`, ou use um renderizador de PDF disponível. Confira a miniatura e amplie emendas e textos. A prévia é para revisão interna.

## Continuação quando o chat tem recursos limitados

- Se o chat não aceitar MP4 ou não conseguir ler o arquivo, execute `extrair.py` localmente e anexe a folha de contato e os frames relevantes em PNG ou JPG. Se não houver Python disponível, capture manualmente os pontos-chave da rolagem e envie-os em ordem. Use esses frames para continuar a análise. Encaminhe somente componentes necessários, com resolução suficiente para ler hierarquia e elementos.
- Se houver um gerador de imagens disponível e autorizado, use-o. Se não houver, entregue um briefing curto, os prompts numerados prontos para colar e identifique os frames correspondentes. Peça que o usuário gere os blocos no gerador de sua escolha e devolva os arquivos numerados na resolução nativa. Quando voltarem ao chat, retome o encaixe pelo script. Nunca peça chaves de API no chat e não envie a referência a um serviço externo por conta própria.
- Se o chat não puder exportar, execute o comando de montagem local com os blocos gerados ou transfira os blocos para um chat com execução de código. Se receber blocos já gerados, prossiga para a revisão e a montagem sem repetir gerações.

Para carregar como anexo quando o chat aceitar ZIP e disponibilizar seu conteúdo ao executor, peça que ele abra a pasta e execute o `SKILL.md` com o vídeo. Em instalação nativa, importe o ZIP em Personalizar → Habilidades no Claude, ou coloque a pasta extraída sob `.agents/skills/` no Codex local ou `.claude/skills/` no Claude Code. A habilidade organiza as ferramentas disponíveis no ambiente.
