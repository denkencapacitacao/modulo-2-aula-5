# Laboratório: Segurança e Limitação de Recursos em Containers

Este laboratório demonstra, de forma progressiva, como um container pode sair de um estado vulnerável para uma configuração mais segura e controlada.

A prática utiliza três arquivos Compose:

1. `docker-compose-vulnerable.yml`
2. `docker-compose-limit.yml`
3. `docker-compose-hardening.yml`

## Objetivos

Ao final da prática, você deverá ser capaz de:

- identificar um container sem limites de recursos
- validar limites de CPU e memória via `docker inspect`
- entender o impacto de `cpus` e `mem_limit`
- aplicar execução com usuário não-root
- proteger o filesystem com `read_only`
- reduzir privilégios com `cap_drop`

---

## Pré-requisitos

- Docker instalado
- Docker Compose disponível
- Terminal Bash, PowerShell ou terminal integrado do Docker Desktop

Verifique:

```bash
docker version
docker compose version
```

---

# Parte 1 — Container vulnerável

## 1. Subir o container

```bash
docker compose -f docker-compose-vulnerable.yml up -d
```

## 2. Verificar status

```bash
docker ps
```

Resultado esperado:

```text
lab   alpine   Up
```

## 3. Inspecionar configuração

```bash
docker inspect lab
```

Procure por:

```json
"Memory": 0,
"NanoCpus": 0,
"ReadonlyRootfs": false,
"User": "",
"CapDrop": null
```

## Interpretação

- `Memory: 0` significa que não há limite de memória.
- `NanoCpus: 0` significa que não há limite de CPU.
- `ReadonlyRootfs: false` significa que o container pode escrever no filesystem.
- `User: ""` indica que o container está rodando com o usuário padrão da imagem, normalmente root.
- `CapDrop: null` indica que nenhuma capability foi removida.

## 4. Entrar no container

```bash
docker exec -it lab sh
```

Dentro do container:

```sh
whoami
id
touch test.txt
ls
```

Resultado esperado:

- o usuário provavelmente será `root`
- o arquivo `test.txt` será criado com sucesso

Saia do container:

```sh
exit
```

## 5. Remover o ambiente

```bash
docker compose -f docker-compose-vulnerable.yml down
```

---

# Parte 2 — Container com limites de CPU e memória

## 1. Subir o container com limites

```bash
docker compose -f docker-compose-limit.yml up -d
```

## 2. Inspecionar configuração

```bash
docker inspect lab
```

Procure por:

```json
"Memory": 134217728,
"NanoCpus": 500000000
```

## Interpretação

- `134217728` bytes equivalem a aproximadamente `128 MB`.
- `500000000` NanoCPUs equivalem a `0.5 CPU`.

## 3. Verificar consumo em tempo real

```bash
docker stats lab
```

Para sair do `docker stats`, pressione:

```text
CTRL + C
```

## 4. Teste opcional de stress

Entre no container:

```bash
docker exec -it lab sh
```

Instale ferramenta de stress:

```sh
apk add --no-cache stress-ng
```

Teste memória acima do limite:

```sh
stress-ng --vm 1 --vm-bytes 512M --timeout 20s
```

Resultado esperado:

- o container pode ser finalizado por falta de memória
- o Docker pode indicar `OOMKilled` no inspect

Para verificar:

```bash
docker inspect lab
```

Procure:

```json
"OOMKilled": true
```

## 5. Remover o ambiente

```bash
docker compose -f docker-compose-limit.yml down
```

---

# Parte 3 — Container com hardening

## 1. Subir o container com hardening

```bash
docker compose -f docker-compose-hardening.yml up -d
```

## 2. Inspecionar configuração

```bash
docker inspect lab
```

Procure por:

```json
"Memory": 134217728,
"NanoCpus": 500000000,
"ReadonlyRootfs": true,
"User": "1000",
"CapDrop": [
  "ALL"
]
```

## Interpretação

Esta configuração aplica três camadas principais:

### Limitação de recursos

```yaml
cpus: 0.5
mem_limit: 128m
```

Controla o consumo de CPU e memória do container.

### Usuário não-root

```yaml
user: "1000"
```

Executa o processo com um usuário sem privilégios administrativos.

### Filesystem somente leitura

```yaml
read_only: true
```

Impede escrita no filesystem raiz do container.

### Remoção de capabilities

```yaml
cap_drop:
  - ALL
```

Remove permissões extras do kernel Linux.

## 3. Testar usuário

```bash
docker exec -it lab sh
```

Dentro do container:

```sh
id
```

Resultado esperado:

```text
uid=1000 gid=0(root)
```

## 4. Testar escrita no filesystem

Dentro do container:

```sh
touch test.txt
```

Resultado esperado:

```text
Read-only file system
```

## 5. Testar instalação de pacote

```sh
apk add --no-cache curl
```

Resultado esperado:

- falha por falta de permissão de escrita
- ou erro relacionado ao filesystem read-only

Saia:

```sh
exit
```

## 6. Remover o ambiente

```bash
docker compose -f docker-compose-hardening.yml down
```

---

# Comparação final

| Arquivo | Recursos limitados | Não-root | Read-only | Capabilities reduzidas |
|---|---:|---:|---:|---:|
| `docker-compose-vulnerable.yml` | Não | Não | Não | Não |
| `docker-compose-limit.yml` | Sim | Não | Não | Não |
| `docker-compose-hardening.yml` | Sim | Sim | Sim | Sim |

---

# Checklist de validação

Ao final, confirme que você consegue explicar:

- por que `Memory: 0` indica ausência de limite
- por que `NanoCpus: 0` indica ausência de limite de CPU
- por que `read_only: true` reduz risco
- por que rodar como usuário não-root é mais seguro
- por que `cap_drop: ALL` reduz privilégios
- por que containers seguros devem falhar de forma controlada

---

# Comandos úteis

## Ver containers

```bash
docker ps
```

## Inspecionar container

```bash
docker inspect lab
```

## Filtrar apenas campos importantes no Linux/macOS/WSL

```bash
docker inspect lab --format '{{json .HostConfig}}'
```

## Ver consumo

```bash
docker stats lab
```

## Ver se houve OOM Kill

```bash
docker inspect lab --format '{{.State.OOMKilled}}'
```

## Remover container caso fique preso

```bash
docker rm -f lab
```

---

# Conclusão

Este laboratório mostra que segurança em containers não depende apenas da imagem utilizada.

A segurança real vem da combinação entre:

- limite de recursos
- usuário com menor privilégio
- filesystem protegido
- capabilities reduzidas
- validação prática com `docker inspect`

Em produção, um container seguro não é apenas o que funciona. É o que falha de forma controlada.
