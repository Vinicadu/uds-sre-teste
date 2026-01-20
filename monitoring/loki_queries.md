# Loki Queries – Investigação de Incidentes (uds-api)

Este documento reúne consultas Loki utilizadas para investigar incidentes de
disponibilidade, performance e falhas do serviço `uds-api`.

---

## Erros HTTP 5xx
Consulta para identificar respostas de erro que impactam diretamente os usuários.

```logql
{app="uds-api"} |= "5"
