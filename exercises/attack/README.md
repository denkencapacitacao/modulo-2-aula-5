# Simulação de Ataque

Esta pasta contém simulações de ataque locais e seguras para o laboratório.

O objetivo é demonstrar por que containers sem restrições são arriscados.

## Arquivo de payload

`malicious-event.json` não é executado pela aplicação.
Ele contém apenas chaves suspeitas que devem ser removidas pelo sanitizer.

## Ataque de recursos

Use `stress-test.sh` apenas dentro do container do laboratório para demonstrar comportamento de esgotamento de recursos.

Não execute testes de estresse de recursos em máquinas de produção.
