## 1. RCA – Incidente uds-api

### Linha do Tempo (Timeline)
- **10:01** – Início do aumento de latência percebido pelos usuários.
- **10:04** – Elevação da taxa de erros HTTP 5xx no serviço `uds-api`.
- **10:06** – Pods entram em estado `CrashLoopBackOff`.
- **10:08** – Eventos do Kubernetes indicam encerramento por OOMKilled.
- **10:15** – Serviço apresenta instabilidade intermitente devido aos restarts.
- **10:22** – Serviço estabiliza após reinício automático dos pods.

### Sintomas Observados
- Lentidão e indisponibilidade parcial da API.
- Erros HTTP 5xx intermitentes.
- Reinício frequente dos pods do serviço.

### Hipóteses Avaliadas
1. Saturação de CPU.
2. Estouro de memória (OOM).
3. Falha em dependência externa.

### Evidências
- `kubectl describe pod` aponta encerramento por **OOMKilled**.
- Métricas mostram uso de memória próximo ou acima do limite configurado.
- Logs da aplicação são interrompidos abruptamente, sem shutdown gracioso.
- CPU não apresentou saturação relevante, descartando gargalo de processamento.

### Causa Raiz
A causa raiz do incidente foi o **dimensionamento inadequado de requests e limits de memória**, resultando em encerramento do container por OOMKilled durante picos de carga.

### Fatores Contribuintes
- Ausência de HPA para absorver variações de tráfego.
- Falta de alertas preventivos de uso de memória.
- Estratégia de rollout sem proteções adicionais.
- Aplicação sem tratamento adequado de shutdown.

### Mitigação Imediata (0–2h)
- Reinício controlado dos pods afetados.
- Aumento temporário dos limits de memória.
- Monitoramento manual da estabilidade do serviço.

### Correções Definitivas (até 7 dias)
- Ajuste adequado de requests e limits de CPU/memória.
- Implementação de HPA baseado em métricas.
- Criação de alertas de uso de memória e taxa de erro.
- Inclusão de probes de readiness e liveness.
- Revisão da estratégia de rollout.

### Owners e Riscos
- **Owner:** Time de Plataforma / SRE.
- **Riscos:** Novo pico de carga sem autoscaling configurado adequadamente.


## 3. Kubernetes – Melhorias Operacionais

Após a análise do incidente, foram aplicadas melhorias no deployment do serviço
`uds-api` com foco em estabilidade, resiliência e capacidade de escalar.

- Ajuste de requests e limits de CPU e memória para evitar ocorrências de OOMKilled.
- Inclusão de readinessProbe para garantir que apenas pods prontos recebam tráfego.
- Inclusão de livenessProbe para recuperação automática de falhas.
- Estratégia de rollout RollingUpdate para minimizar indisponibilidade durante deploys.
- Implementação de HPA baseado em utilização de CPU para absorver picos de carga.

### Autoscaling de Cluster
Para escalar o cluster conforme a demanda, recomenda-se o uso de **Cluster Autoscaler**
ou **Karpenter**, permitindo provisionamento automático de nós. O capacity planning
deve considerar métricas históricas, picos de uso e janelas de maior tráfego.

## 5. CI/CD – GitLab

O pipeline foi ajustado para aumentar a segurança e a confiabilidade das mudanças
em infraestrutura.

- Execução de `terraform fmt` e `terraform validate` em todas as branches e MRs.
- Geração de `terraform plan` automaticamente em Merge Requests, com artifacts
  armazenados para auditoria.
- Execução de `terraform apply` configurada como manual e restrita à branch `main`,
  protegendo ambientes produtivos.
- Uso de cache para acelerar execuções e reduzir tempo de pipeline.
- (Bônus) Inclusão de scan de segurança com `tfsec`, reportando achados sem
  bloquear o pipeline neste estágio.

## 6. AWS SSM – Automação Operacional

O documento `ssm_patch_and_restart.yaml` descreve um processo de aplicação de
patches e reinício de serviços de forma segura utilizando AWS Systems Manager.

### Execução em Massa com Segurança
A execução deve ser realizada utilizando:
- Seleção de instâncias por **tags**, evitando impacto em recursos não relacionados.
- **Janela de manutenção** previamente definida.
- Estratégia **canary**, iniciando com uma pequena porcentagem de instâncias antes
  da execução completa.
- Monitoramento contínuo após cada etapa para validação da estabilidade.

### Automação Adicional Proposta
Como melhoria operacional, recomenda-se a criação de uma automação adicional via SSM
para **coleta de diagnósticos**, incluindo:
- Coleta de logs da aplicação.
- Informações de uso de CPU e memória.
- Upload automático dos artefatos para um bucket S3.

**Inputs:** tags das instâncias, período de coleta.  
**Outputs:** arquivos de diagnóstico armazenados no S3 para análise posterior.

## 8. Docker

Foi criado um serviço HTTP mínimo (`docker-app`) para demonstrar boas práticas de
containerização, segurança e observabilidade.

### Build e Execução
```bash
cd docker
docker compose up --build


## 9. Validação e Comandos

Os seguintes comandos foram utilizados para validação do código Terraform:

```bash
terraform init
terraform fmt
terraform validate



