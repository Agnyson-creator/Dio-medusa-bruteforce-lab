# Simulação Educacional de Força Bruta com Medusa (Kali Linux)

Este repositório documenta um laboratório prático de cibersegurança desenvolvido para um desafio da DIO, focado em compreender o funcionamento de ataques de força bruta contra serviços de autenticação e analisar medidas defensivas eficazes.

> **Aviso legal:** Todo o conteúdo tem finalidade exclusivamente educacional e deve ser utilizado apenas em ambientes isolados e devidamente autorizados (como máquinas virtuais locais, ex.: Metasploitable 2).

## Objetivo do projeto
- Entender como serviços expostos reagem a tentativas automatizadas de autenticação.
- Diferenciar força bruta clássica, *password spraying* e *credential stuffing*.
- Registrar boas práticas de mitigação e monitoramento de logs.

## Estrutura do repositório
- `README.md` — Documentação completa do cenário, comandos sanitizados e recomendações defensivas.
- `medusa-lab.sh` — Script ilustrativo (*wrapper*) demonstrando a estrutura de execução do Medusa em laboratório.
- `users.sample.txt` — Lista fictícia de usuários para simulação.
- `passwords.sample.txt` — Lista fictícia de senhas para simulação.

## Ambiente utilizado
- **Atacante:** Kali Linux (VM em rede isolada)
- **Alvo:** Máquina vulnerável de laboratório (ex.: Metasploitable 2 em rede Host-Only/NAT interna)
- **Ferramenta:** Medusa

## Exemplo de comando (sanitizado)

```bash
medusa -h <IP_DO_LABORATORIO> -U users.sample.txt -P passwords.sample.txt -M ssh -t 4
