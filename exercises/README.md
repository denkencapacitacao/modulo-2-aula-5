# Projeto de Exercício: Pipeline Seguro de Processamento de Arquivos

## Contexto

Você é responsável por construir uma stack segura de Docker Compose para um pipeline de processamento de arquivos.

O sistema recebe arquivos JSON, processa esses arquivos, sanitiza campos suspeitos e exporta relatórios finais.

Este exercício não é uma stack simples de API/banco/frontend. O objetivo é praticar um desenho de Compose voltado para produção com:

- limites de recursos
- usuários não-root
- sistemas de arquivos somente leitura
- redução de capabilities do Linux
- segmentação de rede
- bind mounts e named volumes
- inspeção de containers
- simulação de ataque

---

## Arquitetura

```text
host ./data/input
      |
      v
  ingestor -> processor -> sanitizer -> exporter
```

Serviços

| Serviço | Responsabilidade |
|---|---|
| ingestor | Lê arquivos JSON da pasta de entrada do host |
| processor | Adiciona metadados de processamento |
| sanitizer | Remove chaves suspeitas |
| exporter | Gera relatórios textuais finais e os expõe na porta 8088 |

---

## Arquivos fornecidos

| Arquivo | Finalidade |
|---|---|
| docker-compose.vulnerable.yml | Stack intencionalmente fraca |
| docker-compose.secure.yml | Stack segura de referência |
| attack/malicious-event.json | Simulação segura de payload malicioso |
| attack/stress-test.sh | Simulação de esgotamento de recursos |
| data/input/example-event.json | Arquivo inicial de exemplo |

---

## Tarefa do estudante

Sua tarefa principal é analisar a stack vulnerável e evoluí-la para uma stack segura.

Você deve aplicar:

- `cpus`
- `mem_limit`
- `pids_limit`
- `user`
- `read_only`
- `tmpfs`
- `cap_drop`
- `security_opt`
- redes separadas
- bind mounts controlados
- named volumes para etapas internas do pipeline

---

# Parte 1 — Executar a stack vulnerável

```bash
docker compose -f docker-compose.vulnerable.yml up -d --build
```

Verifique os containers

```bash
docker ps
```

Verifique os logs

```bash
docker compose -f docker-compose.vulnerable.yml logs -f
```

Abra os relatórios

```text
http://localhost:8088
```

---

# Parte 2 — Inspecionar a stack vulnerável

Execute

```bash
docker inspect lab-ingestor
```

Procure por

- `"Memory": 0`
- `"NanoCpus": 0`
- `"ReadonlyRootfs": false`
- `"User": ""`
- `"CapDrop": null`

Interpretação

- sem limite de memória
- sem limite de CPU
- usuário root/padrão
- filesystem gravável
- capabilities padrão excessivas

---

# Parte 3 — Simular um arquivo suspeito

Copie o evento malicioso

```bash
cp attack/malicious-event.json data/input/malicious-event.json
```

No PowerShell do Windows

```powershell
Copy-Item attack\malicious-event.json data\input\malicious-event.json
```

Acompanhe os logs

```bash
docker compose -f docker-compose.vulnerable.yml logs -f sanitizer exporter
```

Verifique o relatório final em

```text
data/output/
```

Resultado esperado

- chaves suspeitas como `command`, `shell` e `payload_b64` não devem aparecer no relatório final.

---

# Parte 4 — Simular abuso de recursos

Entre no ingestor vulnerável

```bash
docker exec -it lab-ingestor sh
```

Dentro do container

```sh
apk add --no-cache stress-ng
stress-ng --vm 1 --vm-bytes 512M --timeout 20s
```

Em outro terminal

```bash
docker stats lab-ingestor
```

Observação esperada

- o container pode consumir recursos excessivos porque não existem limites.

Saia

```sh
exit
```

Pare a stack vulnerável

```bash
docker compose -f docker-compose.vulnerable.yml down
```

---

# Entregáveis obrigatórios do estudante

Entregue

1. seu `docker-compose.yml` final
2. capturas de tela ou saída do `docker inspect`
3. explicação de cada controle de segurança
4. evidência de que o arquivo malicioso foi sanitizado

---

# Lição principal

Uma stack de containers segura não trata apenas de fazer os serviços funcionarem.

Ela consiste em limitar o que cada serviço pode fazer quando algo dá errado.
