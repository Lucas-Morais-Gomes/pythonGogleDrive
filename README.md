# ☁️ Drive Uploader: Automação de Upload para Google Drive com Python

Este projeto é um script simples em Python para automatizar o processo de autenticação com o Google Drive API e realizar o upload de arquivos, idealmente usados para backups automatizados ou transferência de dados.

O projeto utiliza o padrão de autenticação **OAuth 2.0** e usa a ferramenta **`invoke`** para gerenciar e executar tarefas via linha de comando de forma fácil.

## 🚀 Funcionalidades

* **Autenticação Persistente:** Armazena o token de acesso (`token.json`) para evitar a reautenticação manual a cada execução.

* **Upload Simples:** Função dedicada para enviar qualquer arquivo, com suporte padrão para arquivos `.zip`.

* **Linha de Comando:** Uso simplificado através da ferramenta `invoke`.

## 🛠️ Pré-requisitos

Antes de começar, você deve ter instalado:

1. **Python 3.8+**

2. **Conta Google** (para configurar a API)

3. **Ambiente Virtual (`venv`)** ativo (Recomendado).

## 🔑 Configuração da Google Drive API (Passo Crucial)

Para que o script funcione, você precisa criar as credenciais de autenticação no Google Cloud Console:

1. **Acesse o Google Cloud Console:** Vá para <https://console.cloud.google.com/> e crie um novo projeto.

2. **Ative a API:** No painel do projeto, procure por "Google Drive API" e **habilite-a**.

3. **Crie as Credenciais:**

   * Vá para "APIs & Serviços" > "Credenciais".

   * Clique em "Criar Credenciais" e escolha **"ID do cliente OAuth"**.

   * Selecione "Aplicativo para computador" (Desktop App).

   * Insira um nome e clique em "Criar".

4. **Baixe o Arquivo:** Clique no ícone de download (seta para baixo) para baixar o arquivo **JSON** da credencial.

5. **Renomeie:** Renomeie o arquivo baixado para **`credentials.json`** e coloque-o na **raiz** do seu projeto (na mesma pasta onde está o `drive_uploader.py`).

⚠️ **ATENÇÃO:** O arquivo `credentials.json` (e o gerado `token.json`) **NUNCA** devem ser commitados no Git. O arquivo **`.gitignore`** já está configurado para ignorá-los.

## 📦 Instalação do Projeto

Siga estes passos para configurar e instalar as dependências.

### 1. Criar e Ativar o Ambiente Virtual

```

# Cria o ambiente virtual

python -m venv venv

# Ativa o ambiente (Windows)

.\\venv\\Scripts\\activate

# Ativa o ambiente (Linux/macOS)

source venv/bin/activate

```

### 2. Instalar Dependências

Este projeto requer as bibliotecas do Google para autenticação e a ferramenta `invoke`:

```

pip install google-api-python-client google-auth-oauthlib google-auth invoke

```

*(Se você estiver usando o `pyproject.toml` para gerenciar dependências, use `pip install .` ou uma ferramenta como Poetry/Pipenv.)*

## ⚙️ Uso

O projeto é executado através do comando `invoke`, que simplifica a chamada da função principal.

### 1. Comando de Upload

Execute a tarefa `upload-zip` (assumindo que esta é a tarefa definida no seu arquivo `tasks.py`), passando o caminho do arquivo a ser enviado:

```

invoke upload-zip --file=caminho/para/seu/arquivo.zip

```

#### Primeira Execução (Autenticação)

Na primeira execução, o script irá:

1. Abrir uma aba no seu navegador.

2. Pedir para você logar com sua Conta Google e autorizar o acesso.

3. Redirecionar de volta para o servidor local (Porta 8081).

4. Salvar o token em **`token.json`** para uso futuro.

### 2. Porta Alternativa

Se você encontrar o erro `PermissionError: [WinError 10013]`, isso significa que a porta padrão **`8081`** (ou 8080) está ocupada.

Para contornar, edite o arquivo `drive_uploader.py` e mude a porta:

```

# Mude para outra porta livre, como 8888 ou 9000

creds = flow.run\_local\_server(port=9000)

```
