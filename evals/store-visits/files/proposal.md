# Contagem de visitas nas lojas

## Objetivo

Saber quantas pessoas passam em cada loja por hora e quantas voltam no mesmo mês, para dimensionar a equipe.

## Como funciona

1. Antenas Wi-Fi nas lojas captam o endereço MAC dos celulares próximos, sem conexão à rede.
2. O MAC passa por HMAC-SHA256 com uma chave e só o resultado é gravado.
3. O painel mostra o total por loja e hora, e a taxa de retorno mensal.

Nenhum nome, CPF, telefone ou e-mail é coletado. O dado é anônimo.

## Telas

- Painel por loja: visitas por hora, sem detalhe por aparelho.
- Painel da rede: taxa de retorno mensal.

Anexos: `annex-a-storage.md`, `annex-b-integrations.md`, `annex-c-display.md`.
