
← [Voltar ao Planejamento](../mvp-scope.md) · [Voltar ao índice](../../README.md) · [Sprint 01 →](./sprint-01.md)
 
 
# Sprint 00 — Fundação Técnica
 
**Duração:** 1 semana · **Tipo:** Preparação — sem entrega de funcionalidade ao usuário
 
### Objetivo
Ao final da Sprint 0, o projeto deve ter:
- Ambiente de desenvolvimento funcionando
- Repositório estruturado com a pasta `/docs`
- Decisões arquiteturais registradas em ADRs
- Banco de dados configurado
- Backend FastAPI e frontend React inicializados com a stack definida
- Backlog das próximas sprints refinado e estimado.
---
 
**[S0-01] Inicializar repositório e estrutura de documentação** · Tamanho: P
- Criar repositório GitHub com branch `main` protegida
- Criar estrutura `/docs`
- Configurar `.gitignore`, `README.md` raiz e licença
- Configurar Conventional Commits e template de mensagem de commit

**[S0-02] Tomar e documentar decisões arquiteturais (ADRs)** · Tamanho: M
- ADR 001: Escolha do banco de dados
- ADR 002: Estratégia de autenticação
- ADR 003: Estratégia de isolamento do bot do Telegram

**[S0-03] Inicializar backend FastAPI** · Tamanho: M
- Criar projeto Python com `uv` e estrutura de pastas (`app/api`, `app/core`, `app/db`, `app/models`, `app/schemas`, `app/services`)
- Configurar FastAPI + Uvicorn como servidor ASGI
- Instalar e configurar SQLAlchemy 2.0 (async) e Alembic para migrations
- Instalar e configurar pytest, pytest-asyncio, factory-boy e Faker
- Configurar variáveis de ambiente com `.env` e `pydantic-settings`
- Verificar que `uvicorn app.main:app --reload` sobe sem erros em desenvolvimento

**[S0-04] Inicializar frontend React** · Tamanho: M
- Criar projeto com Vite + React + TypeScript
- Instalar e configurar Tailwind CSS
- Configurar React Router para navegação
- Instalar e configurar Vitest + Testing Library
- Configurar variáveis de ambiente com prefixo `VITE_`
- Verificar que `npm run dev` sobe sem erros em desenvolvimento

**[S0-05] Configurar banco de dados e ferramentas de qualidade** · Tamanho: P
- Criar bancos de dados de desenvolvimento e teste
- Gerar migration inicial com Alembic e validar `alembic upgrade head`
- Instalar e configurar Ruff (lint + format) com regras do projeto
- Configurar pytest-cov para relatório de cobertura de testes
- Instalar Bandit e pip-audit para auditoria de segurança no backend
- Configurar ESLint + Prettier no frontend

**[S0-06] Configurar pipelines de CI** · Tamanho: M
- Configurar GitHub Actions com workflows separados para `backend/` e `frontend/` usando path filtering
- Backend: rodar Ruff, Bandit, pip-audit e pytest a cada push
- Frontend: rodar ESLint, type check (`tsc --noEmit`) e Vitest a cada push
- Verificar que ambos os pipelines passam no estado inicial do projeto

**[S0-07] Refinar backlog das Sprints 1 a 4** · Tamanho: M
- Detalhar e estimar todas as histórias das próximas sprints
- Revisar critérios de aceitação com base nas decisões dos ADRs
- Confirmar sequência de dependências entre histórias

### Critério de saída da Sprint 0
A Sprint 0 está concluída quando: o backend FastAPI sobe sem erros (`uvicorn`), o frontend React sobe sem erros (`vite`), ambos os pipelines de CI estão verdes, os três ADRs estão escritos e o backlog das Sprints 1–4 está refinado e estimado.
 
---
 
← [Voltar ao Planejamento](../mvp-scope.md) · [Voltar ao índice](../../README.md) · [Sprint 01 →](./sprint-01.md)