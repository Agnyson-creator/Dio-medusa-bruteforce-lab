# Estratégias de Defesa, Detecção e Mitigação

## 1. Contra Ransomware
- **Backups 3-2-1:** manter 3 cópias dos dados, em 2 mídias diferentes, sendo 1 offline/imutável.
- **Princípio do menor privilégio:** evitar uso de contas administrativas no dia a dia para limitar o alcance de criptografia.
- **EDR / Antivírus comportamental:** monitorar alteração em massa de arquivos, aumento súbito de entropia e exclusão de cópias de sombra (*shadow copies*).
- **Atualizações e segmentação:** corrigir vulnerabilidades conhecidas e isolar redes/VLANs para conter movimentação lateral.

## 2. Contra Keyloggers
- **Monitoramento de processos e inicialização:** auditar itens de *startup*, tarefas agendadas e serviços desconhecidos.
- **Firewall de saída (egress filtering):** restringir conexões externas não autorizadas (ex.: tráfego SMTP direto de estações de trabalho).
- **Antivírus e controle de aplicações:** bloquear execução de scripts/binários não assinados via *AppLocker* ou WDAC.
- **Autenticação multifator (MFA):** mesmo que credenciais sejam capturadas, o MFA reduz o risco de uso indevido.

## 3. Fator Humano e Resposta
- **Conscientização contra phishing:** validar remetentes, links e anexos antes de abrir.
- **Sandboxing:** abrir arquivos suspeitos em máquinas virtuais descartáveis.
- **Plano de resposta:** isolar imediatamente a máquina afetada da rede ao identificar comportamento anômalo.
