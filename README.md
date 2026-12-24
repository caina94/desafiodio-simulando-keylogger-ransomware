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
- [7. Galeria Visual do Processo](#7-galeria-visual-do-processo)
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

Estrutura atual consolidada na pasta `simulando um keylloger e um ransonware` (`imagens/`, `keylogger/`, `ransomware/`, `log.txt` e `README.md`):

```text
simulando um keylloger e um ransonware/
├── imagens/
├── keylogger/
│   ├── keylloger_email.py
│   ├── keylloger_teste.py
│   └── keylloger_teste.pyw
├── ransomware/
│   ├── arquivo_de_teste.txt
│   ├── chave.key
│   ├── LEIA ISSO.TXT
│   ├── ransomware_teste.py
│   └── reverter_criptografia.py
├── log.txt
└── README.md
```

---

## 3. Ambiente, Ferramentas e Preparação

O laboratório foi conduzido no meu computador pessoal (**Windows 11 Pro**), utilizando **Python 3.14** (`C:\Python314\python.exe`), **VS Code** (com terminal PowerShell) e uma conta de e-mail criada exclusivamente para essa finalidade (`icarocaina.dev@gmail.com`), dentro do diretório sincronizado no OneDrive (`Documentos\Desafio dio\simulando um keylloger e um ransonware`).

1. **Criação da pasta do projeto e subpasta de imagens:** criação do diretório e da pasta de capturas (inicialmente `imagens projeto/`, posteriormente renomeada para `imagens/`).
2. **Abertura do workspace:** inicialização do VS Code com o explorador de arquivos apontando para o projeto.
3. **Ajuste temporário de segurança local:** desativação da **Proteção em tempo real** e da **Proteção fornecida na nuvem** no Microsoft Defender Antivírus para evitar bloqueio ou quarentena imediata dos scripts de teste.
4. **Criação dos arquivos base:** criação das subpastas `keylogger/` e `ransomware/`, scripts iniciais e arquivos de teste (`arquivo_de_teste.txt`, `arquivo-confidencial.txt`, `arquivo-de-log.txt`).

---

## 4. Módulo 1 — Ransomware Simulado e Reversão (Passo a Passo e Erros)

### 4.1. Criação dos Alvos e Desenvolvimento do `ransomware_teste.py`

Os arquivos de teste foram preparados com conteúdo fictício (por exemplo, `arquivo_de_teste.txt` com o texto *"este é um arquivo pra ser criptografado para ser pedido o resgate!"*) para validar o impacto visual da criptografia sem risco a dados reais.

O script `ransomware/ransomware_teste.py` foi estruturado em etapas lógicas:

* Geração e carregamento de chave simétrica (`chave.key`) com `cryptography.fernet.Fernet`.
* Localização de arquivos-alvo (com testes direcionados a `arquivo_de_teste.txt` durante o desenvolvimento).
* Criptografia do conteúdo do arquivo.
* Geração da mensagem de resgate em `ransomware/LEIA ISSO.TXT` (*"Seus arquivos foram criptografados!"*, *"Envia 1 bitcoin para o endereço X e envie o comprovante!"*, *"Depois disso, enviaremos a chave para você recuperar seus dados!"*).

### 4.2. Falhas Reais e Correções no Ransomware

* **Dependência ausente (`ModuleNotFoundError`):** ao executar o script, o Python acusou `No module named 'cryptography'`. A correção foi `pip install cryptography` (instalando `cryptography-51.0.1`, `cffi` e `pycparser`).
* **Erros de sintaxe e indentação:** ocorreram falhas de `SyntaxError: invalid syntax` e `IndentationError: unindent does not match any outer indentation level` (inclusive na linha de `if __name__ == "__main__":`).
* **Ajuste de alvo e chave:** durante os testes intermediários, houve cenários em que a chave foi gerada sem o efeito esperado em todos os arquivos até o alinhamento de caminho e modo de escrita.
* **Confirmação de execução:** após os ajustes, o terminal exibiu `Ransomware executado! Arquivos criptografados` / `Ransomware executado! Arquivo criptografado.`, gerando `chave.key` e `LEIA ISSO.TXT`.

### 4.3. Desenvolvimento, Falhas e Validação do `reverter_criptografia.py`

Para provar que o processo era reversível no laboratório, foi implementado `ransomware/reverter_criptografia.py` com `carregar_chave()`, `descriptografar_arquivo(arquivo, chave)`, `encontrar_arquivos(diretorio)` e `main()`.

* **Erro de indentação na varredura:** a execução falhou com `IndentationError: unexpected indent` em `for raiz, _, arquivos in os.walk(diretorio):`.
* **Ajuste e restauração:** após corrigir a indentação e apontar o alvo (`arquivo_de_teste.txt`), a execução no PowerShell retornou `Arquivo restaurado com sucesso!`, e o arquivo voltou a exibir seu texto original legível.

---

## 5. Módulo 2 — Keylogger Simulado, Furtividade e Exfiltração (Passo a Passo e Erros)

### 5.1. Captura Local de Teclas (`keylogger/keylloger_teste.py`)

O script `keylogger/keylloger_teste.py` foi criado para monitorar o teclado via `pynput.keyboard.Listener`:

* Lista `IGNORAR` para filtrar modificadores (`shift`, `ctrl`, `alt`, `caps_lock`, `cmd`).
* Callback `on_press(key)` tratando caracteres normais e teclas especiais (`space`, `enter`, `tab`, `backspace`, `esc`).
* **Erro de sintaxe inicial:** `SyntaxError: expected ':'` no bloco `try` dentro de `on_press`.
* **Dependência ausente:** `ModuleNotFoundError: No module named 'pynput'`, resolvido com `pip install pynput` (instalando `pynput-1.8.2` e `six-1.17.0`).
* **Validação local:** testes de digitação no VS Code e no Bloco de Notas gravaram strings de teste e números em `log.txt` (incluindo teclas especiais como `[Key.delete]` e `[Key.print_screen]` nos testes mais recentes).

### 5.2. Execução Furtiva em Segundo Plano (`keylogger/keylloger_teste.pyw`)

Para simular a ausência de janela de console visível no Windows, foi criada a variante `keylogger/keylloger_teste.pyw`.

* Nos testes via terminal, a interrupção manual gerou `KeyboardInterrupt` em `listener.join()`.
* A conferência no VS Code e no Bloco de Notas confirmou a captura de frases de teste (como `testando o pyw`, `testando keylloger`, `senha`, `teste da dio`).

### 5.3. Exfiltração Automática por E-mail (`keylogger/keylloger_email.py`)

Para simular a exfiltração periódica de dados capturados, foi desenvolvido `keylogger/keylloger_email.py` utilizando `pynput`, `smtplib`, `email.mime.text.MIMEText` e `threading.Timer` (com buffer em memória e intervalo configurado para 60 segundos nos testes).

1. **Conta dedicada:** uso de `icarocaina.dev@gmail.com` como origem e destino do laboratório.
2. **Senha de app do Google:** geração de senha de aplicativo de 16 caracteres na Conta Google (`keylloger teste`) para autenticação SMTP.
3. **Observação técnica:** o comando `pip install secure-smtplib` retornou `Requirement already satisfied` (`0.1.1`); na prática, `smtplib` já faz parte da biblioteca padrão do Python.
4. **Testes de captura e envio:** digitação de textos de teste com o Bloco de Notas aberto e execução contínua de `keylloger_email.py`.
5. **Confirmação no Gmail:** verificação da caixa de entrada e recebimento da mensagem com assunto *"Dados capturados pelo keylogger"* exibindo o conteúdo digitado.

---

## 6. Linha do Tempo Completa das Evidências

| Ordem | Evidência | O que aconteceu na etapa |
| :---: | :--- | :--- |
| 1 | ![Criando pasta](imagens/criando-pasta.png) | Criação da pasta do projeto no OneDrive |
| 2 | ![Ambiente](imagens/ambiente-desenvolvimento.png) | Abertura do VS Code no workspace do desafio |
| 3 | ![Antivírus desabilitado](imagens/antivirus-desabilitado.jpg) | Desativação temporária da proteção em tempo real e na nuvem |
| 4 | ![Criando arquivos](imagens/criando-arquivos-projeto.png) | Estrutura inicial de pastas e scripts |
| 5 | ![Instalando cryptography](imagens/erro-e-instalando-a-biblioteca-cryptography.png) | `ModuleNotFoundError` e instalação do `cryptography` |
| 6 | ![Durante o desenvolvimento](imagens/durante-o-desenvolvimento.jpg) | Ajustes em `ransomware_teste.py` e `IndentationError` |
| 7 | ![Chave criada](imagens/chave-criada-porem-nao-funcionou-no-arquivo.png) | Estado de `arquivo_de_teste.txt` e saída de execução |
| 8 | ![Arquivo chave](imagens/arquivo_chave.png) | Inspeção de `chave.key` e execuções no terminal |
| 9 | ![Nota de resgate](imagens/arquivo_leiame.png) | Conferência de `LEIA ISSO.TXT` |
| 10 | ![Ransomware executado](imagens/ramsonware-executado-com-sucesso.jpg) | Confirmação de criptografia no PowerShell |
| 11 | ![Desenvolvendo descriptografia](imagens/desenvolvendo-a-descriptografia.jpg) | Implementação de `reverter_criptografia.py` |
| 12 | ![Erro descriptografia](imagens/execucao-erro-descriptografia.jpg) | `IndentationError` durante teste de reversão |
| 13 | ![Correção descriptografia](imagens/correcao-codigo-e-execucao-descriptografia.png) | Restauração concluída de `arquivo_de_teste.txt` |
| 14 | ![Criptografia revertida](imagens/criptografia-revertida.png) | Confirmação do conteúdo legível |
| 15 | ![Erro keylogger](imagens/executando-keylloger-erro.png) | `SyntaxError` e `ModuleNotFoundError: pynput` |
| 16 | ![Correção keylogger](imagens/correcao-codigo-keylloger.png) | Ajustes no código de `keylloger_teste.py` |
| 17 | ![Instalação pynput](imagens/instalacao-pynput.png) | Instalação de `pynput` via `pip` |
| 18 | ![Funcionando](imagens/funcionando.jpg) | Teste de funcionamento no ambiente |
| 19 | ![Keylogger funcionando](imagens/keylloger-funcionando.png) | Validação de captura em `log.txt` |
| 20 | ![Segundo plano pyw](imagens/rodando-keylloger-segundo-plano-pyw.png) | Teste e interrupção de `keylloger_teste.pyw` |
| 21 | ![Teste segundo plano pyw](imagens/rodando-keylloger-segundo-plano-pyw-teste.png) | Conferência do log capturado com `.pyw` |
| 22 | ![Senha de app Google](imagens/senha-apps-google.png) | Geração da senha de app de 16 caracteres |
| 23 | ![secure-smtplib](imagens/secure-smtplib.jpg) | Verificação no terminal e revisão do código SMTP |
| 24 | ![Testando email](imagens/testando-keylloger-email.png) | Execução de `keylloger_email.py` com intervalo de 60s |
| 25 | ![Keylogger funcional](imagens/keylogger-funcional.png) | Buffer de teste e envio por e-mail |
| 26 | ![Teste envio email](imagens/testando-keylloger-email-envio.png) | Novo ciclo de digitação para teste de envio |
| 27 | ![Caixa de entrada](imagens/email-pro-keylloger.png) | Gmail verificado para recebimento |
| 28 | ![Email log](imagens/email-log.png) | E-mail *"Dados capturados pelo keylogger"* recebido |

---

## 7. Galeria Visual do Processo

### Ambiente e Preparação
![Criando pasta](imagens/criando-pasta.png)
![Ambiente](imagens/ambiente-desenvolvimento.png)
![Antivírus desabilitado](imagens/antivirus-desabilitado.jpg)
![Criando arquivos](imagens/criando-arquivos-projeto.png)

### Ransomware Simulado e Reversão
![Instalando cryptography](imagens/erro-e-instalando-a-biblioteca-cryptography.png)
![Durante o desenvolvimento](imagens/durante-o-desenvolvimento.jpg)
![Chave criada](imagens/chave-criada-porem-nao-funcionou-no-arquivo.png)
![Arquivo chave](imagens/arquivo_chave.png)
![Nota de resgate](imagens/arquivo_leiame.png)
![Ransomware executado](imagens/ramsonware-executado-com-sucesso.jpg)
![Desenvolvendo descriptografia](imagens/desenvolvendo-a-descriptografia.jpg)
![Erro descriptografia](imagens/execucao-erro-descriptografia.jpg)
![Correção descriptografia](imagens/correcao-codigo-e-execucao-descriptografia.png)
![Criptografia revertida](imagens/criptografia-revertida.png)

### Keylogger Simulado, Furtividade e Exfiltração
![Erro keylogger](imagens/executando-keylloger-erro.png)
![Correção keylogger](imagens/correcao-codigo-keylloger.png)
![Instalação pynput](imagens/instalacao-pynput.png)
![Funcionando](imagens/funcionando.jpg)
![Keylogger funcionando](imagens/keylloger-funcionando.png)
![Segundo plano pyw](imagens/rodando-keylloger-segundo-plano-pyw.png)
![Teste segundo plano pyw](imagens/rodando-keylloger-segundo-plano-pyw-teste.png)
![Senha de app Google](imagens/senha-apps-google.png)
![secure-smtplib](imagens/secure-smtplib.jpg)
![Testando email](imagens/testando-keylloger-email.png)
![Keylogger funcional](imagens/keylogger-funcional.png)
![Teste envio email](imagens/testando-keylloger-email-envio.png)
![Caixa de entrada](imagens/email-pro-keylloger.png)
![Email log](imagens/email-log.png)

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

1. **Revogar a senha de app do Google** visível em `imagens/senha-apps-google.png` e substituir `SENHA_EMAIL` por variável de ambiente em `keylogger/keylloger_email.py`.
2. **Reativar a proteção em tempo real** do Microsoft Defender Antivírus após concluir os testes.
3. **Conferir as extensões das 28 imagens** em `imagens/` (`.png` / `.jpg`) caso alguma não carregue no GitHub.
4. **Publicar o repositório público no GitHub** e submeter o link + descrição na plataforma da DIO.
