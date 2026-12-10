# Evidências da execução

- O pacote `azure-vision-ocr-hr-lab.zip` foi recuperado da conversa original. SHA-256 `d1fec7c3266abcf8b0221d5ff1f3396fc055fb9e255e173ce325d61c95982ec7`.
- As três imagens e suas transcrições de referência são idênticas às do ZIP. As dimensões são 1200 × 720, 1280 × 862 e 600 × 360 pixels, na ordem dos casos.
- O portal exibiu a assinatura ativa com US$ 200,00 de crédito promocional antes da execução, em 10/12/2026.
- O recurso Computer Vision `vision-dio-ocr-gsasr` foi provisionado no grupo dedicado `rg-dio-vision-ocr-hr`, em East US, com o plano **Free F0**. A API Read devolveu HTTP 200 para cada PNG. [Captura do plano](evidencias/01-recurso-f0.jpg) · [Captura da execução](evidencias/02-execucao-azure.jpg) · [Registro das chamadas](../output/azure/run.json)
- O avaliador apurou 0/436 erros de caractere e 0/65 de palavra para o Azure e 6/436 e 4/65 para o Tesseract. [Métricas do Azure](../output/azure/metrics.json) · [Métricas locais](../output/local/metrics.json)

| Caso | Resposta original do Azure | Transcrição |
|---|---|---|
| Treinamento | [JSON](../output/azure/01-treinamento.json) | [Texto](../output/azure/01-treinamento.txt) |
| Turno | [JSON](../output/azure/02-turno.json) | [Texto](../output/azure/02-turno.txt) |
| Segurança | [JSON](../output/azure/03-seguranca.json) | [Texto](../output/azure/03-seguranca.txt) |

A captura da execução é do painel local que exibiu os resultados da API. As respostas completas preservam as geometrias e confianças retornadas pelo Azure.