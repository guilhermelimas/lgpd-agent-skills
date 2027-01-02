# Contexto

- O escritório de contabilidade faz a escrituração fiscal da empresa. Até hoje recebia as notas por e-mail, em planilha aberta.
- O CPF consta da própria nota fiscal e é exigido na escrituração.
- `crypto.encrypt_for` cifra com a chave pública do destinatário. Só o escritório decifra.
- O servidor SFTP fica em São Paulo, com acesso por chave e por IP. O arquivo é apagado 10 dias depois do envio (`sftp-cleanup`, em produção desde 2025).
