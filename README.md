# Bot Comercial

Projeto em estrutura inicial para um bot comercial no Telegram.

## Tecnologias utilizadas

- Python 3.14
- uv
- Aiogram
- Docker e Docker Compose
- pytest
- mypy
- Ruff

## Como rodar o projeto

Pré-requisitos:

- Python 3.14
- uv instalado
- Docker e Docker Compose (opcional, para executar com containers)

O bot requer o token do Telegram no arquivo `.env`, na raiz do projeto:

```env
BOT_TOKEN=seu_token_aqui
```

O token pode ser criado com o BotFather no Telegram.

### Com uv

Na raiz do projeto, instale as dependências:

```bash
uv sync
```

Execute o arquivo principal:

```bash
set -a
source .env
set +a
uv run python -m src.app
```

### Com Docker Compose

1. Clone o projeto e entre na pasta:

```bash
git clone https://github.com/Xaunui/bot_comercial.git
cd bot_comercial
```

2. Crie o arquivo `.env` na raiz do projeto e informe o token do Telegram:

```bash
cat > .env <<'EOF'
BOT_TOKEN=seu_token_aqui
EOF
```

O token pode ser criado com o BotFather no Telegram.

3. Construa a imagem do projeto:

```bash
docker compose build
```

4. Inicie o bot em segundo plano:

```bash
docker compose up -d
```

Para acompanhar os logs:

```bash
docker compose logs -f bot
```

Para parar os containers:

```bash
docker compose down
```