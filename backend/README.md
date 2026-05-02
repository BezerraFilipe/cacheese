# Cacheese — Backend

API de gestão financeira pessoal. FastAPI + SQLAlchemy 2.0 (async) + PostgreSQL.

## Pré-requisitos

- Python 3.12
- Poetry
- PostgreSQL 17 rodando em `127.0.0.1:5432`

## Setup

```bash
# instala dependências
poetry install

# cria .env a partir do template
cp .env.example .env

# cria os bancos (uma única vez)
psql -h 127.0.0.1 -U macbook -d postgres -c "CREATE DATABASE cacheese_development;"
psql -h 127.0.0.1 -U macbook -d postgres -c "CREATE DATABASE cacheese_test;"

# roda migrations
poetry run alembic upgrade head
```

## Comandos úteis

```bash
# subir servidor em modo dev
poetry run uvicorn app.main:app --reload

# rodar testes
poetry run pytest

# rodar testes com cobertura
poetry run pytest --cov=app --cov-report=term-missing

# criar nova migration
poetry run alembic revision --autogenerate -m "descricao da migration"

# aplicar migrations
poetry run alembic upgrade head

# reverter última migration
poetry run alembic downgrade -1
```