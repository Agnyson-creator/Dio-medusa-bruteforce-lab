#!/usr/bin/env bash
# Exemplo ilustrativo de laboratorio isolado (Kali Linux -> alvo autorizado)
# Nao executar contra sistemas externos sem permissao explicita.

TARGET_IP="${1:-192.168.56.101}"
MODULE="${2:-ssh}"
USERS_FILE="${3:-users.sample.txt}"
PASS_FILE="${4:-passwords.sample.txt}"

echo "[INFO] Simulacao Medusa | Alvo: ${TARGET_IP} | Modulo: ${MODULE}"
# medusa -h "${TARGET_IP}" -U "${USERS_FILE}" -P "${PASS_FILE}" -M "${MODULE}" -t 4
