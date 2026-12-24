# Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger

Projeto prático educacional desenvolvido para o desafio da **DIO** (*Santander - Cibersegurança do Zero à Prática*), com foco em compreender o comportamento de **Ransomware** e **Keylogger** simulados em Python, registar falhas reais de desenvolvimento/execução e documentar contramedidas de defesa.

> **Aviso Ético e Legal:** Todo o laboratório foi executado no meu computador pessoal, com e-mail criado especificamente para essa finalidade e exclusivamente para fins educacionais e de portfólio técnico. Não utilize estas técnicas em sistemas de terceiros ou sem autorização expressa.

---

## Sumário

- [Estrutura do Repositório](#estrutura-do-repositorio)
- [Ambiente e Preparação](#ambiente-e-preparacao)
- [Módulo 1 — Ransomware Simulado e Reversão](#módulo-1--ransomware-simulado-e-reversão)
- [Módulo 2 — Keylogger Simulado, Furtividade e Exfiltração](#módulo-2--keylogger-simulado-furtividade-e-exfiltração)
- [Evidências Visuais (Tabela de Referência)](#evidências-visuais-tabela-de-referência)
- [Reflexão sobre Defesa e Mitigação](#reflexão-sobre-defesa-e-mitigação)
- [Sugestão de `.gitignore`](#sugestão-de-gitignore)
- [Boas Práticas Antes da Publicação](#boas-práticas-antes-da-publicação)

---

## Estrutura do Repositório

Estrutura atualizada conforme a vista do Explorador de Ficheiros (`simulando um keylloger e um ransomware`), com a pasta de capturas renomeada para `imagens/` e um `log.txt` na raiz:

```text
simulando um keylloger e um ransomware/
├── imagens/
├── keylloger/
│   ├── keylloger_email.py
│   ├── keylloger_teste.py
│   └── keylloger_teste.pyw
├── ransomware/
│   ├── arquivo_de_teste.txt
│   ├── chave.key
│   ├── LEIA ISSO.TXT
│   ├── ransomware_teste.py
│   └── reverter_criptografia.py
├── .gitignore
├── log.txt
└── README.md
