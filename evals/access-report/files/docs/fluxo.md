# Pedido de acesso

1. A pessoa pede pela conta, já autenticada com segundo fator.
2. Um atendente confere o pedido e muda o estado para `validated`.
3. O relatório é montado com as fontes de `config/sources.yaml` e revisado por amostragem.
4. A pessoa recebe um link que expira em 24 horas e exige nova autenticação.

Notas fiscais aparecem no relatório e não são apagadas neste fluxo.
