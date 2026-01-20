# Exercicio - Seguranca e Redes

## Parte 1: Security Group (analise)
Considere o trecho (simulado) abaixo e indique:
- quais riscos voce enxerga
- quais mudancas faria
- como validaria que nao quebrou trafego legitimo

```
Inbound rules:
- TCP 22 (SSH) 0.0.0.0/0
- TCP 5432 (PostgreSQL) 0.0.0.0/0
- TCP 80  0.0.0.0/0
- TCP 443 0.0.0.0/0

Outbound rules:
- All traffic 0.0.0.0/0
```

## Parte 2: IAM least privilege (CI/CD)
Crie uma proposta de policy IAM para o pipeline (GitLab Runner) considerando:
- escrever e ler artefatos no bucket S3 de artifacts
- (opcional) listar repositorios no ECR e puxar imagens
- negar operacoes perigosas (ex.: S3 DeleteBucket, IAM *)
Explique como voce aplicaria o principio de menor privilegio e como faria auditoria (CloudTrail, Access Analyzer).

Entregar:
- um JSON de policy (pode ser parcial, mas consistente) e justificativas.
