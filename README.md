# Simulação de Ataque de Força Bruta com Medusa (Kali Linux)

Laboratório educacional de Cibersegurança (DIO) focado em entender como serviços expostos reagem a tentativas automatizadas de autenticação e como aplicar controles defensivos.

> **Aviso legal:** Execução restrita a ambientes isolados e autorizados (ex.: máquinas virtuais locais como Metasploitable 2 ou laboratórios dedicados).

## Contexto e objetivo
- Mapear o comportamento de um serviço de autenticação sob tentativas repetidas.
- Diferenciar força bruta clássica, *password spraying* e *credential stuffing*.
- Documentar evidências mínimas e medidas de mitigação (bloqueio, MFA, *rate limiting*).

## Ambiente
- **Atacante:** Kali Linux (VM isolada)
- **Alvo:** Máquina vulnerável de laboratório (ex.: Metasploitable 2 em rede Host-Only/NAT interna)
- **Ferramenta:** Medusa

## Exemplo de execução (sanitizado)
```bash
medusa -h <IP_DO_LABORATORIO> -U users.txt -P passwords.txt -M ssh -t 4
