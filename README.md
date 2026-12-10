# Azure Vision OCR HR Lab

Desafio de reconhecimento de texto da formação Microsoft Azure AI-900 Fundamentals da DIO. O laboratório extrai texto em português de três avisos fictícios de RH e compara o Azure Vision com o Tesseract.

## Resultados

Em 10/12/2026, as três chamadas ao Azure Vision retornaram HTTP 200. A API Image Analysis 4.0 Read (`2024-02-01`) informou o modelo `2023-10-01` em todas as respostas. A referência local são as saídas do Tesseract 5.5.0 incluídas no ZIP original, com idioma `por` e segmentação `--psm 6`. O avaliador foi reexecutado sobre as duas séries de saídas. [Registro do Azure](output/azure/run.json) · [Configuração do Tesseract](output/local/run.json)

| Caso | Caracteres / palavras de referência | Azure CER | Azure WER | Tesseract CER | Tesseract WER |
|---|---:|---:|---:|---:|---:|
| 01 · Treinamento | 153 / 22 | 0,00% | 0,00% | 0,00% | 0,00% |
| 02 · Turno | 130 / 21 | 0,00% | 0,00% | 4,62% | 19,05% |
| 03 · Segurança | 153 / 22 | 0,00% | 0,00% | 0,00% | 0,00% |
| **Total ponderado** | **436 / 65** | **0,00%** | **0,00%** | **1,38%** | **6,15%** |

## Dados e método

| Caso | Condição | Imagem | Referência |
|---|---|---|---|
| 01 | Alto contraste, 1200 × 720 | [PNG](inputs/01-treinamento.png) | [Texto](reference/01-treinamento.txt) |
| 02 | Rotação de 7° | [PNG](inputs/02-turno.png) | [Texto](reference/02-turno.txt) |
| 03 | Contraste reduzido, desfoque, 600 × 360 | [PNG](inputs/03-seguranca.png) | [Texto](reference/03-seguranca.txt) |

As transcrições de referência foram definidas antes da execução e representam apenas avisos sintéticos. O CER e o WER dividem a distância de edição de Levenshtein pelo comprimento da referência em caracteres ou palavras. A normalização usa NFC, unifica espaços e quebras de linha e preserva acentos, pontuação e maiúsculas. O total ponderado divide a soma das edições pela soma das unidades de referência. [Métricas do Azure](output/azure/metrics.json) · [Métricas do Tesseract](output/local/metrics.json)

## Reprodução

1. No Portal Azure, crie um recurso **Computer Vision** na camada **Free F0** em um grupo dedicado. Esta execução usou o recurso `vision-dio-ocr-gsasr`, grupo `rg-dio-vision-ocr-hr`, região East US. Confirme F0 antes de enviar as imagens.
2. Configure `VISION_ENDPOINT` e `VISION_KEY` como variáveis de ambiente da sessão local. Mantenha a chave fora dos arquivos e das capturas.
3. Na raiz do projeto, rode `python scripts/run_azure.py`. O script envia os PNGs por HTTPS com `features=read` e salva os JSONs da API, as transcrições e as métricas em `output/azure/`.
4. Para reproduzir o OCR local, instale Tesseract 5 com o idioma `por`, coloque o executável no PATH e rode `python scripts/run_local.py`. As imagens já estão em `inputs/`.
5. Para recalcular as métricas a partir dos arquivos publicados, rode `python scripts/evaluate.py azure` e `python scripts/evaluate.py local`. Esses comandos dispensam chamadas ao Azure.

## Evidências

Plano gratuito selecionado no Portal Azure.

![F0 Free selecionado no Portal Azure](docs/evidencias/01-recurso-f0.jpg)

Painel local da chamada à API com as três respostas HTTP observadas.

![Execução real de OCR no Azure](docs/evidencias/02-execucao-azure.jpg)

A documentação de evidências aponta para as três respostas completas e as transcrições. [Evidências da execução](docs/evidencias.md)

## Insights e limitações

No aviso rotacionado, o Tesseract leu `AVISO` como `ANISO` e `fictícia` como `ptícia`, além de trocar a inicial de `Pausa` e `Vigência` por minúscula. O Azure preservou esses quatro termos. Nos outros dois casos, os dois motores coincidiram com a referência após a normalização.

Cada condição foi testada com um texto diferente. A amostra tem três imagens sintéticas e uma única configuração do Tesseract. Para medir o efeito da rotação ou do desfoque, seria necessário aplicar cada transformação à mesma imagem e ampliar o conjunto de teste. O OCR pode apoiar busca em comunicados e indexação de materiais de treinamento com revisão humana.

A Microsoft prevê aposentar o Image Analysis 4.0 em 25/09/2028. [Visão geral do Image Analysis](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)

## Fontes

- [Laboratório Microsoft Learn sobre reconhecimento óptico de caracteres](https://microsoftlearning.github.io/AI-900-AIFundamentals/instructions/03d-read-text-computer-vision.html)
- [Guia da API Azure Vision Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/how-to/call-analyze-image-40)
- [Camadas de preço do Azure Vision](https://azure.microsoft.com/en-us/pricing/details/computer-vision/)