# Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger

Projeto prático educacional desenvolvido para o desafio da **DIO** (*Santander - Cibersegurança do Zero à Prática*), documentando todo o processo de criação, depuração, falhas reais, correções, validação, furtividade, exfiltração e defesa de um **Ransomware** e um **Keylogger** simulados em Python.

> **Aviso Ético e Legal:** Todo o laboratório foi executado no meu computador pessoal, com e-mail criado especificamente para essa finalidade (`icarocaina.dev@gmail.com`) e exclusivamente para fins educacionais e de portfólio técnico. Não utilize estas técnicas em sistemas de terceiros ou sem autorização expressa.

---

## Sumário

- [1. Visão Geral e Objetivos](#1-visão-geral-e-objetivos)
- [2. Estrutura do Repositório](#2-estrutura-do-repositório)
- [3. Ambiente, Ferramentas e Preparação](#3-ambiente-ferramentas-e-preparação)
- [4. Módulo 1 — Ransomware Simulado e Reversão (Passo a Passo e Erros)](#4-módulo-1--ransomware-simulado-e-reversão-passo-a-passo-e-erros)
- [5. Módulo 2 — Keylogger Simulado, Furtividade e Exfiltração (Passo a Passo e Erros)](#5-módulo-2--keylogger-simulado-furtividade-e-exfiltração-passo-a-passo-e-erros)
- [6. Linha do Tempo Completa das Evidências](#6-linha-do-tempo-completa-das-evidências)
- [7. Tabela de Referência das Evidências Visuais](#7-tabela-de-referência-das-evidências-visuais)
- [8. Reflexão sobre Defesa, Detecção e Mitigação](#8-reflexão-sobre-defesa-detecção-e-mitigação)
- [9. Sugestão de `.gitignore`](#9-sugestão-de-gitignore)
- [10. Checklist de Publicação e Entrega na DIO](#10-checklist-de-publicação-e-entrega-na-dio)

---

## 1. Visão Geral e Objetivos

Este projeto demonstra na prática como ameaças de sequestro de dados (**Ransomware**) e captura de entrada (**Keylogger**) operam em um sistema operacional desktop, quais falhas técnicas ocorrem durante o desenvolvimento e como estruturar defesas em camadas.

* Compreender o ciclo completo de criptografia simétrica com chave (`Fernet`), geração de nota de resgate e reversão controlada.
* Entender o funcionamento de hooks/listeners de teclado, filtragem de teclas modificadoras, execução sem console (`.pyw`) e exfiltração periódica por e-mail.
* Documentar erros reais encontrados no terminal (dependências ausentes, sintaxe, indentação e organização de caminhos) em vez de omiti-los.
* Relacionar cada etapa a medidas de prevenção, detecção, isolamento e resposta a incidentes.

---

## 2. Estrutura do Repositório

Estrutura final consolidada no Explorador de Arquivos e no VS Code (com a pasta de capturas em `imagens/` e o `log.txt` na raiz):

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
```

Observação de evolução estrutural: durante os testes intermediários no VS Code, houve múltiplas cópias de `log.txt` (na raiz, em `keylloger/` e em `ransomware/`) e `reverter_criptografia.py` apareceu em diferentes níveis antes da organização final da pasta.

---

## 3. Ambiente, Ferramentas e Preparação

O laboratório foi conduzido no meu computador pessoal (**Windows 11 Pro**), utilizando **Python 3.14** (`C:\Python314\python.exe`), **VS Code** (com terminal PowerShell e painel Copilot/Agent visível em capturas iniciais) e uma conta de e-mail criada exclusivamente para essa finalidade (`icarocaina.dev@gmail.com`), dentro do diretório sincronizado no OneDrive (`Documentos\Desafio dio\simulando um keylloger e um ransomware`).

1. **Criação da pasta do projeto e subpasta de imagens:** criação do diretório `simulando um keylloger e um ransomware` no OneDrive e da pasta de capturas (inicialmente `imagens projeto/`, posteriormente renomeada para `imagens/`).
2. **Abertura do workspace:** inicialização do VS Code com o explorador de arquivos apontando para o projeto.
3. **Ajuste temporário de segurança local:** desativação da **Proteção em tempo real** e da **Proteção fornecida na nuvem** no Microsoft Defender Antivírus para evitar bloqueio ou quarentena imediata dos scripts de teste.
4. **Criação dos arquivos base:** criação das subpastas `keylloger/` e `ransomware/`, scripts iniciais e arquivos de teste (`arquivo_de_teste.txt`, `arquivo-confidencial.txt`, `arquivo-de-log.txt`).

---

## 4. Módulo 1 — Ransomware Simulado e Reversão (Passo a Passo e Erros)

### 4.1. Criação dos Alvos e Desenvolvimento do `ransomware_teste.py`

Os arquivos de teste foram preparados com conteúdo fictício (por exemplo, `arquivo_de_teste.txt` com o texto *"este é um arquivo pra ser criptografado para ser pedido o resgate!"*) para validar o impacto visual da criptografia sem risco a dados reais.

O script `ransomware/ransomware_teste.py` foi estruturado em etapas lógicas:

* Geração e carregamento de chave simétrica (`chave.key`) com `cryptography.fernet.Fernet`.
* Localização de arquivos-alvo (com testes direcionados a `arquivo_de_teste.txt` durante o desenvolvimento).
* Criptografia do conteúdo do arquivo.
* Geração da mensagem de resgate em `LEIA ISSO.TXT` (*"Seus arquivos foram criptografados!"*, *"Envia 1 bitcoin para o endereço X e envie o comprovante!"*, *"Depois disso, enviaremos a chave para você recuperar seus dados!"*).

### 4.2. Falhas Reais e Correções no Ransomware

* **Dependência ausente (`ModuleNotFoundError`):** ao executar o script, o Python acusou `No module named 'cryptography'`. A correção foi `pip install cryptography` (instalando `cryptography-51.0.1`, `cffi` e `pycparser` no ambiente do usuário, com aviso de `PATH` para `Scripts`).
* **Erros de sintaxe e indentação:** ocorreram falhas de `SyntaxError: invalid syntax` e `IndentationError: unindent does not match any outer indentation level` (inclusive na linha de `if __name__ == "__main__":`).
* **Ajuste de alvo e chave:** durante os testes intermediários, houve cenários em que a chave foi gerada ou o script rodou sem o efeito esperado em todos os arquivos até o alinhamento de caminho e modo de escrita.
* **Confirmação de execução:** após os ajustes, o terminal exibiu repetidamente `Ransomware executado! Arquivos criptografados` / `Ransomware executado! Arquivo criptografado.`, gerando `chave.key` e `LEIA ISSO.TXT`.

### 4.3. Desenvolvimento, Falhas e Validação do `reverter_criptografia.py`

Para provar que o processo era reversível no laboratório, foi implementado `reverter_criptografia.py` com `carregar_chave()`, `descriptografar_arquivo(arquivo, chave)`, `encontrar_arquivos(diretorio)` e `main()`.

* **Erro de indentação na varredura:** a execução falhou com `IndentationError: unexpected indent` em `for raiz, _, arquivos in os.walk(diretorio):`.
* **Ajuste e restauração:** após corrigir a indentação e apontar o alvo (`arquivo_de_teste.txt`), a execução no PowerShell retornou `Arquivo restaurado com sucesso!`, e o arquivo voltou a exibir seu texto original legível.

---

## 5. Módulo 2 — Keylogger Simulado, Furtividade e Exfiltração (Passo a Passo e Erros)

### 5.1. Captura Local de Teclas (`keylloger_teste.py`)

O script `keylloger/keylloger_teste.py` foi criado para monitorar o teclado via `pynput.keyboard.Listener`:

* Lista `IGNORAR` para filtrar modificadores (`shift`, `ctrl`, `alt`, `caps_lock`, `cmd`).
* Callback `on_press(key)` tratando caracteres normais e teclas especiais (`space`, `enter`, `tab`, `backspace`, `esc`).
* **Erro de sintaxe inicial:** `SyntaxError: expected ':'` no bloco `try` dentro de `on_press`.
* **Dependência ausente:** `ModuleNotFoundError: No module named 'pynput'`, resolvido com `pip install pynput` (instalando `pynput-1.8.2` e `six-1.17.0`).
* **Validação local:** testes de digitação no VS Code e no Bloco de Notas gravaram strings de teste e números em `log.txt`, e em capturas posteriores também registraram teclas especiais como `[Key.delete]` e `[Key.print_screen]`.

### 5.2. Execução Furtiva em Segundo Plano (`keylloger_teste.pyw`)

Para simular a ausência de janela de console visível no Windows, foi criada a variante `keylloger/keylloger_teste.pyw` (incluindo rotina de tratamento de caracteres/log como `apagar_ultimo_caractere`).

* Nos testes via terminal, a interrupção manual gerou `KeyboardInterrupt` em `listener.join()`.
* A conferência no VS Code e no Bloco de Notas confirmou a captura de frases de teste (como `testando o pyw`, `testando keylloger`, `senha`, `teste da dio`).

### 5.3. Exfiltração Automática por E-mail (`keylloger_email.py`)

Para simular a exfiltração periódica de dados capturados, foi desenvolvido `keylloger/keylloger_email.py` utilizando `pynput`, `smtplib`, `email.mime.text.MIMEText` e `threading.Timer` (com buffer em memória e intervalo configurado para 60 segundos nos testes).

1. **Configuração de conta dedicada:** uso de `icarocaina.dev@gmail.com` como origem e destino do laboratório.
2. **Senha de app do Google:** geração de senha de aplicativo de 16 caracteres na Conta Google (`keylloger teste`) para autenticação SMTP.
3. **Verificação de biblioteca SMTP:** o comando `pip install secure-smtplib` retornou `Requirement already satisfied` (`0.1.1`); na prática, `smtplib` já faz parte da biblioteca padrão do Python.
4. **Testes de captura e envio:** digitação de textos de teste com o Bloco de Notas aberto e execução contínua de `keylloger_email.py`.
5. **Confirmação no Gmail:** verificação da caixa de entrada e recebimento da mensagem com assunto *"Dados capturados pelo keylogger"* exibindo o conteúdo digitado.

---

## 6. Linha do Tempo Completa das Evidências

| Ordem | Arquivo de Evidência | O que aconteceu na etapa |
| :---: | :--- | :--- |
| 1 | `imagens/criando-pasta.png` | Criação da pasta do projeto e da subpasta de imagens no OneDrive |
| 2 | `imagens/ambiente-desenvolvimento.png` | Abertura do VS Code no workspace do desafio |
| 3 | `imagens/antivirus-desabilitado.jpg` | Desativação temporária da proteção em tempo real e na nuvem do Defender |
| 4 | `imagens/criando-arquivos-projeto.png` | Criação da estrutura inicial de pastas e arquivos de teste |
| 5 | `imagens/erro-e-instalando-a-biblioteca-cryptography.png` | `ModuleNotFoundError` de `cryptography` e instalação via `pip` |
| 6 | `imagens/durante-o-desenvolvimento.jpg` | Edição de `ransomware_teste.py` e `IndentationError` em `if __name__` |
| 7 | `imagens/chave-criada-porem-nao-funcionou-no-arquivo.png` | Visualização de `arquivo_de_teste.txt` e saída de execução do ransomware |
| 8 | `imagens/arquivo_chave.png` | Inspeção de `chave.key` e execuções no terminal |
| 9 | `imagens/arquivo_leiame.png` | Conferência da nota de resgate em `LEIA ISSO.TXT` |
| 10 | `imagens/ramsonware-executado-com-sucesso.jpg` | Confirmação de criptografia no PowerShell |
| 11 | `imagens/desenvolvendo-a-descriptografia.jpg` | Implementação das funções de `reverter_criptografia.py` |
| 12 | `imagens/execucao-erro-descriptografia.jpg` | `IndentationError: unexpected indent` em `os.walk` |
| 13 | `imagens/correcao-codigo-e-execucao-descriptografia.png` | Execução bem-sucedida com `Arquivo restaurado com sucesso!` |
| 14 | `imagens/criptografia-revertida.png` | Confirmação do conteúdo legível de `arquivo_de_teste.txt` |
| 15 | `imagens/executando-keylloger-erro.png` | `SyntaxError: expected ':'` e `ModuleNotFoundError: pynput` |
| 16 | `imagens/instalacao-pynput.png` | Instalação de `pynput` e `six` via `pip` |
| 17 | `imagens/keylloger-funcionando.png` | Validação de captura em `log.txt` (VS Code e Bloco de Notas) |
| 18 | `imagens/rodando-keylloger-segundo-plano-pyw.png` | Execução e interrupção (`KeyboardInterrupt`) de `keylloger_teste.pyw` |
| 19 | `imagens/rodando-keylloger-segundo-plano-pyw-teste.png` | Conferência do log capturado durante o teste com `.pyw` |
| 20 | `imagens/senha-apps-google.png` | Geração da senha de app de 16 caracteres na Conta Google |
| 21 | `imagens/secure-smtplib.jpg` | Verificação de `secure-smtplib` no terminal e revisão do código SMTP |
| 22 | `imagens/testando-keylloger-email.png` | Execução de `keylloger_email.py` com `INTERVALO_SEGUNDOS = 60` |
| 23 | `imagens/keylogger-funcional.png` | Buffer de teste e estrutura de envio por e-mail |
| 24 | `imagens/testando-keylloger-email-envio.png` | Novo ciclo de digitação para validar o envio periódico |
| 25 | `imagens/email-pro-keylloger.png` | Caixa de entrada do Gmail verificada para recebimento |
| 26 | `imagens/email-log.png` | E-mail *"Dados capturados pelo keylogger"* recebido com os dados |
| 27 | `imagens/image_a75130.png` | Registro de estrutura intermediária com múltiplos `log.txt` e teclas especiais |
| 28 | `imagens/image_a6f7d9.png` | Organização final da pasta no Explorador de Arquivos (`imagens/`, `keylloger/`, `ransomware/`, `log`) |

---

## 7. Tabela de Referência das Evidências Visuais

| Etapa | Arquivo de Evidência | Descrição |
| :--- | :--- | :--- |
| Ambiente | `imagens/criando-pasta.png` | Criação da pasta do projeto no OneDrive/Explorer |
| Ambiente | `imagens/ambiente-desenvolvimento.png` | VS Code aberto no workspace do desafio |
| Ambiente | `imagens/antivirus-desabilitado.jpg` | Proteção em tempo real e na nuvem desativadas para o teste |
| Arquivos | `imagens/criando-arquivos-projeto.png` | Estrutura inicial de pastas e scripts |
| Ransomware | `imagens/erro-e-instalando-a-biblioteca-cryptography.png` | Erro de módulo ausente e instalação do `cryptography` |
| Ransomware | `imagens/durante-o-desenvolvimento.jpg` | Ajustes em `ransomware_teste.py` e erro de indentação |
| Ransomware | `imagens/chave-criada-porem-nao-funcionou-no-arquivo.png` | Estado de `arquivo_de_teste.txt` e saída de execução |
| Ransomware | `imagens/arquivo_chave.png` | Conteúdo de `chave.key` e execução no terminal |
| Ransomware | `imagens/arquivo_leiame.png` | Nota de resgate gerada em `LEIA ISSO.TXT` |
| Ransomware | `imagens/ramsonware-executado-com-sucesso.jpg` | Confirmação de criptografia no terminal |
| Reversão | `imagens/desenvolvendo-a-descriptografia.jpg` | Implementação de `reverter_criptografia.py` |
| Reversão | `imagens/execucao-erro-descriptografia.jpg` | `IndentationError` durante teste de reversão |
| Reversão | `imagens/correcao-codigo-e-execucao-descriptografia.png` | Restauração concluída de `arquivo_de_teste.txt` |
| Reversão | `imagens/criptografia-revertida.png` | Arquivo de teste íntegro após reversão |
| Keylogger | `imagens/executando-keylloger-erro.png` | Erro de sintaxe em `keylloger_teste.py` |
| Keylogger | `imagens/instalacao-pynput.png` | Instalação de `pynput` via `pip` |
| Keylogger | `imagens/keylloger-funcionando.png` | Validação de captura em `log.txt` |
| Keylogger | `imagens/image_a75130.png` | Estrutura anterior com múltiplos `log.txt` e teclas especiais |
| Furtividade | `imagens/rodando-keylloger-segundo-plano-pyw.png` | Teste e interrupção de `keylloger_teste.pyw` |
| Furtividade | `imagens/rodando-keylloger-segundo-plano-pyw-teste.png` | Conferência de teclas capturadas com `.pyw` |
| Exfiltração | `imagens/senha-apps-google.png` | Geração de senha de app na Conta Google |
| Exfiltração | `imagens/secure-smtplib.jpg` | Verificação de pacote no terminal e código SMTP |
| Exfiltração | `imagens/testando-keylloger-email.png` | Execução de `keylloger_email.py` com intervalo de 60s |
| Exfiltração | `imagens/keylogger-funcional.png` | Buffer de teste e código de envio por e-mail |
| Exfiltração | `imagens/testando-keylloger-email-envio.png` | Novo ciclo de digitação para teste de envio |
| Exfiltração | `imagens/email-pro-keylloger.png` | Caixa de entrada do Gmail antes/durante o recebimento |
| Exfiltração | `imagens/email-log.png` | E-mail recebido com os dados capturados |
| Organização | `imagens/image_a6f7d9.png` | Estrutura final da pasta no Explorador de Arquivos |

---

## 8. Reflexão sobre Defesa, Detecção e Mitigação

* **Antivírus e EDR:** manter proteção em tempo real, heurística comportamental e detecção de alteração em massa de arquivos ativos; bloquear hooks globais de teclado não autorizados.
* **Firewall e controle de saída (egress):** restringir conexões SMTP/portas não padrão e auditar processos interpretados (como Python) iniciando tráfego externo.
* **Isolamento e higiene de testes:** evitar sincronização ativa com pastas em nuvem (como OneDrive) durante testes de criptografia para não propagar alterações indesejadas, e utilizar sempre contas dedicadas de teste.
* **Gestão de identidade e credenciais:** não deixar senhas/tokens hardcoded no código; usar variáveis de ambiente ou cofres e revogar senhas de app após o laboratório.
* **Conscientização e resiliência:** validar anexos e executáveis, manter extensões visíveis, usar MFA resistente a phishing e manter backups offline/imutáveis (regra 3-2-1).

---

## 9. Sugestão de `.gitignore`

```gitignore
# Chaves e logs gerados localmente
*.key
log.txt
**/log.txt

# Ambiente Python
__pycache__/
*.py[cod]
.venv/
```

---

## 10. Checklist de Publicação e Entrega na DIO

1. **Revogar a senha de app do Google** visível em `imagens/senha-apps-google.png` e substituir `SENHA_EMAIL` por variável de ambiente em `keylloger/keylloger_email.py`.
2. **Reativar a proteção em tempo real** do Microsoft Defender Antivírus após concluir os testes.
3. **Confirmar os arquivos em `imagens/`** (inclusive movendo/renomeando se ainda houver capturas antigas fora da pasta).
4. **Publicar o repositório público no GitHub** e submeter o link + descrição na plataforma da DIO.
