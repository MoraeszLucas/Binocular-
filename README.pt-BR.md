# Binocular

> [Read in English](README.md)

Backend de um agente de IA que cria e gerencia anúncios no **Google Ads** e no **Meta Ads** (Facebook e Instagram) para pequenos negócios que não têm gestor de tráfego.

> **Status:** em desenvolvimento (fase de fundação do backend). Nada aqui está pronto para produção.

## Ideia do produto

O cliente responde a um briefing curto (no máximo 7 perguntas, uma por vez). O agente descobre o resto sozinho, por exemplo lendo o Instagram ou o site do negócio, e monta as campanhas. O cliente aprova antes de ir ao ar.

- **Público inicial:** pequenos negócios sem gestor de tráfego. Agências ficam para uma fase futura.
- **Clientes sem site:** o agente gera uma página simples automaticamente, a partir de templates (Alimentação, Beleza e bem-estar, Serviços locais).
- **Contas de anúncio:** nos primeiros clientes, a conexão das contas do Google e da Meta é feita com onboarding assistido.
- **Aprovação:** as primeiras campanhas de cada cliente exigem aprovação. Publicação automática vem depois, como opção.
- **Cobrança:** planos por nível.

## Stack

| Camada | Tecnologia |
| --- | --- |
| Linguagem | Python |
| API | FastAPI (servidor Uvicorn) |
| Banco de dados | PostgreSQL |
| ORM e migrações | SQLAlchemy + Alembic |
| Jobs em segundo plano | APScheduler |

Ficam para depois: front-end do painel e filas de tarefas distribuídas.

## Modelo de dados (MVP)

Entidades planejadas: Cliente, Plano/Assinatura, Briefing, Conta de anúncio conectada, Campanha, Anúncio/Criativo, Página gerada, Execução do agente (log) e Métricas diárias.

Decisões principais:

- **Métricas:** modelo híbrido. Um job diário busca os números nas APIs e grava um resumo por campanha (data, campanha, impressões, cliques, gasto, conversões).
- **Tokens das contas conectadas:** armazenados criptografados, com data de validade registrada.
- **IDs externos:** campanhas e anúncios guardam o ID da plataforma (Google/Meta) para sincronizar e pausar depois.
- **Multiusuário:** no MVP, um cliente corresponde a um login. O conceito de organização (agências) fica apenas previsto.

## Estrutura de pastas

```
.
├── app/
│   ├── core/        # configuração e segurança
│   ├── models/      # tabelas (SQLAlchemy)
│   ├── schemas/     # validação de entrada e saída
│   ├── routers/     # rotas da API
│   └── services/    # regras de negócio
├── migrations/      # migrações do Alembic
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

## Como rodar

> Esta seção será preenchida conforme a fundação for sendo construída.

Passos previstos:

1. Criar e ativar um ambiente virtual do Python.
2. Instalar as dependências.
3. Copiar `.env.example` para `.env` e preencher as variáveis.
4. Subir o PostgreSQL.
5. Aplicar as migrações.
6. Iniciar o servidor.

## Configuração

As variáveis de ambiente ficam em um `.env`, que **nunca** vai para o Git. O arquivo `.env.example` lista apenas os nomes das variáveis.

Variáveis previstas: URL do banco, chave de criptografia dos tokens e chave de assinatura da autenticação.

## Roadmap

- [ ] **Fundação:** repositório, estrutura, FastAPI, configuração, PostgreSQL, SQLAlchemy e Alembic
- [ ] **Modelo de dados:** tabelas e primeira migração
- [ ] **Autenticação e cadastro:** cadastro e login de cliente, proteção de rotas, plano do cliente
- [ ] Fluxo de briefing
- [ ] Integração com Google Ads
- [ ] Integração com Meta Ads
- [ ] Geração da página simples
- [ ] Job diário de métricas

## Licença

A definir.
