# Anexo A: armazenamento

| Item | Detalhe |
| --- | --- |
| Tabela `sightings` | `device_hash`, `store_id`, `antenna_id`, `seen_at` (segundo), `signal` |
| Chave do HMAC | Uma por ambiente, guardada no cofre. Não muda, para permitir comparar meses |
| Retenção de `sightings` | Sem prazo definido, útil para estudos futuros |
| Tabela `hourly_totals` | `store_id`, `hour`, `devices`. Mantida por 24 meses |
| Acesso | Equipe de dados e administradores da plataforma |
