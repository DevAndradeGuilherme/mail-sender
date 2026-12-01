# 📧 MailSender API

Serviço de envio de emails desenvolvido com FastAPI, pensado para integração com formulários e sistemas externos, permitindo envio automático de mensagens para usuários e administradores.

---

## 🚀 Tecnologias Utilizadas

### Backend

* Python
* FastAPI
* Uvicorn
* Pydantic
* python-dotenv
* smtplib (nativo do Python)

---

## ⚙️ Funcionalidades

* Envio de emails via SMTP (Gmail, Ethereal, etc.)
* Execução em background (BackgroundTasks)
* Validação de dados com Pydantic
* Suporte a múltiplos destinatários
* Integração com formulários externos em ambiente controlado

---

## ▶️ Como Rodar o Projeto Localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/DevAndradeGuilherme/mail-sender.git
cd mail-sender
```

---

### 2. Criar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# Linux/macOS: source venv/bin/activate
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` baseado no `.env.example`:

```env
MAIL_HOST=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=SEU_EMAIL@gmail.com
MAIL_PASSWORD=SUA_APP_PASSWORD
```

> ⚠️ Para Gmail, utilize uma App Password (não use sua senha normal).

---

### 5. Rodar o projeto

```bash
python -m app.app
```

Ou:

```bash
uvicorn app.main:app --reload
```

---

## 🌐 Acesso

A API estará disponível em:

```
http://127.0.0.1:8000
```

Documentação interativa:

```
http://127.0.0.1:8000/docs
```

---

## 📬 Endpoint

### POST `/enviar-email`

Agenda o envio de um email em background; a resposta não confirma entrega SMTP. Não exponha o endpoint publicamente sem autenticação, limitação de requisições e controle de destinatários.

### Exemplo de requisição:

```json
{
  "subject": "Teste",
  "message": "<h1>Olá!</h1>",
  "to": ["email@destino.com"]
}
```

---

## 🔄 Integração com Formulários

Este serviço pode ser integrado com qualquer frontend (React, HTML, etc.), permitindo:

* Envio automático de confirmação para o usuário
* Notificação para o administrador
* Processamento de dados de formulários

---

## 🔐 Variáveis de Ambiente

Arquivo: `.env`

| Variável      | Descrição              |
| ------------- | ---------------------- |
| MAIL_HOST     | Servidor SMTP          |
| MAIL_PORT     | Porta do servidor SMTP |
| MAIL_USERNAME | Email remetente        |
| MAIL_PASSWORD | Senha ou App Password  |

---

## 👨‍💻 Autor

Desenvolvido por Guilherme Andrade
Email: [dev.guilhermeandrade@gmail.com](mailto:dev.guilhermeandrade@gmail.com)
LinkedIn: [www.linkedin.com/in/guilherme-mendes-b6000b384](http://www.linkedin.com/in/guilherme-mendes-b6000b384)
GitHub: https://github.com/DevAndradeGuilherme

---

## 📄 Licença

Sinta-se livre para usar, modificar e distribuir conforme desejar.
