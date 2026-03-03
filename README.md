# 🎮 Discord Quiz Bot (Python)

Projeto desenvolvido em Python utilizando a biblioteca **discord.py**, com o objetivo de criar um bot interativo de quiz para servidores do Discord.

Este projeto foi criado para a atividade **Python Pro – Tarefa prática para tutor**.

---

## 📌 Descrição

O bot realiza um quiz com múltiplas perguntas sobre programação e tecnologia.
As perguntas são apresentadas uma a uma, o usuário responde utilizando letras (**A, B, C ou D**) e, ao final, o bot exibe a pontuação total.

---

## ⚙️ Funcionalidades

* Comando `!quiz` inicia um quiz completo
* Perguntas embaralhadas automaticamente
* Sistema de tempo limite para cada pergunta
* Correção automática das respostas
* Exibição da resposta correta quando o usuário erra ou não responde
* Exibição da pontuação final ao terminar o quiz

---

## 🧠 Como funciona

* O bot envia todas as perguntas em sequência

* O jogador responde cada pergunta usando:

  * **A**
  * **B**
  * **C**
  * **D**

* Ao final, o bot mostra quantos pontos o usuário fez

---

## 🛠️ Tecnologias utilizadas

* Python 3
* discord.py

---

## 📦 Requisitos

* Python 3.10 ou superior
* Conta no Discord
* Um bot criado no Discord Developer Portal
  https://discord.com/developers/applications

---

## 📁 Instalação

1. Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 🔐 Configuração do token

Antes de executar o bot, defina a variável de ambiente com o token do seu bot.

No Git Bash:

```bash
export DISCORD_TOKEN=SEU_TOKEN
```

---

## ▶️ Executando o bot

```bash
python bot.py
```

Se tudo estiver correto, aparecerá no terminal:

```
Bot conectado como ...
```

---

## 💬 Comandos disponíveis

| Comando | Descrição              |
| ------- | ---------------------- |
| `!quiz` | Inicia o quiz completo |

---

## 📄 Estrutura do projeto

```
discord_quiz_bot/
│
├─ bot.py
├─ requirements.txt
└─ README.md
```

---