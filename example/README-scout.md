# Laboratório: Análise de Vulnerabilidades com Docker Scout

## Visão Geral

Este laboratório tem como objetivo introduzir a análise de vulnerabilidades em imagens Docker utilizando o Docker Scout.

Você irá comparar imagens, identificar riscos reais e entender como decisões simples (como escolher uma imagem base) impactam diretamente na segurança da aplicação.

---

## Objetivos

Ao final deste laboratório, você será capaz de:

- analisar vulnerabilidades em imagens Docker
- interpretar severidade de CVEs (LOW, MEDIUM, HIGH, CRITICAL)
- comparar imagens base (full vs slim)
- reduzir superfície de ataque
- tomar decisões de segurança baseadas em evidência

---

## Pré-requisitos

- Docker instalado (preferencialmente Docker Desktop)
- Docker Scout habilitado

Verifique:

```bash
docker scout version
```

---

# Etapa 1 — Baixando as imagens

Vamos utilizar duas imagens para comparação:

```bash
docker pull python:3.11
docker pull python:3.11-slim
```

---

# Etapa 2 — Análise inicial

## Imagem completa

```bash
docker scout quickview python:3.11
```

---

## Imagem slim

```bash
docker scout quickview python:3.11-slim
```

---

## O que observar

Compare:

* número total de vulnerabilidades
* quantidade de CVEs críticas (CRITICAL)
* tamanho da imagem
* número de pacotes instalados

---

# Etapa 3 — Análise detalhada de vulnerabilidades

```bash
docker scout cves python:3.11
```

---

## Objetivo

Identificar:

* pacotes vulneráveis
* versões afetadas
* possíveis correções

---

# Etapa 4 — Comparação direta

```bash
docker scout compare --to python:3.11 python:3.11-slim
```

---

## Interpretação

* qual imagem possui menos vulnerabilidades?
* qual possui menor superfície de ataque?

---

# Etapa 5 — Análise de imagem genérica

```bash
docker scout quickview ubuntu:latest
```

---

## Pergunta

Você utilizaria essa imagem em produção?

Justifique com base nos dados apresentados.

---

# Etapa 6 — Criando uma imagem insegura

Crie um arquivo `Dockerfile`:

```dockerfile
FROM python:3.11

RUN apt-get update && apt-get install -y curl vim gcc
```

---

## Build da imagem

```bash
docker build -t insecure-app .
```

---

## Análise

```bash
docker scout quickview insecure-app
```

---

## Objetivo

Observar:

* aumento no número de vulnerabilidades
* impacto da instalação de pacotes adicionais

---

# Etapa 7 — Criando uma imagem mais segura

Atualize o `Dockerfile`:

```dockerfile
FROM python:3.11-slim

RUN pip install fastapi
```

---

## Build

```bash
docker build -t secure-app .
```

---

## Análise

```bash
docker scout quickview secure-app
```

---

## Resultado esperado

* redução significativa de vulnerabilidades
* imagem menor
* menos dependências

---

## Perguntas para reflexão

Responda:

1. Qual a principal diferença entre `python:3.11` e `python:3.11-slim`?
2. Toda vulnerabilidade precisa ser corrigida? Por quê?
3. O que torna uma CVE crítica?
4. É possível ter uma imagem segura sem alterar o código da aplicação?

---

# Desafios (nível avançado)

---

## Desafio 1 — Investigação de CVE

```bash
docker scout cves python:3.11
```

Identifique:

* uma vulnerabilidade crítica
* o pacote afetado
* possível correção

---

## Desafio 2 — Comparação adicional

Compare:

```bash
docker scout compare node:20 node:20-alpine
```

---

## Desafio 3 — Redução de risco

Crie uma imagem que:

* inicialmente tenha muitas vulnerabilidades
* depois reduza drasticamente o número de CVEs

---

# Critérios de avaliação

Você será considerado apto se:

* interpretar corretamente os resultados do Docker Scout
* justificar a escolha de uma imagem base
* identificar vulnerabilidades relevantes
* aplicar melhorias na imagem

---

# Conclusão

Este laboratório demonstra que a segurança de uma aplicação começa antes mesmo do código ser executado.

A escolha da imagem base e das dependências impacta diretamente:

* na superfície de ataque
* no número de vulnerabilidades
* na estabilidade do ambiente

---

## Insight final

> A maioria das vulnerabilidades não está no seu código.
> Está na imagem que você escolheu.
