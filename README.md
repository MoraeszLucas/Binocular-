Binocular 
> [Leia em português](README.pt-BR.md)

Backend for an AI agent that creates and manages ads on **Google Ads** and **Meta Ads** (Facebook and Instagram) for small businesses that don't have a traffic manager.

> **Status:** under development (backend foundation phase). Nothing here is production-ready yet.

## Product idea

The customer answers a short briefing (at most 7 questions, one at a time). The agent figures out the rest on its own, for example by reading the business's Instagram or website, and builds the campaigns. The customer approves them before they go live.

- **Initial audience:** small businesses without a traffic manager. Agencies are a future phase.
- **Customers without a website:** the agent automatically generates a simple landing page from templates (Food, Beauty & Wellness, Local Services).
- **Ad accounts:** for the first customers, connecting Google and Meta accounts is done through assisted onboarding.
- **Approval:** each customer's first campaigns require approval. Automatic publishing comes later as an option.
- **Pricing:** tiered plans.

## Stack

| Layer | Technology |
| --- | --- |
| Language | Python |
| API | FastAPI (Uvicorn server) |
| Database | PostgreSQL |
| ORM and migrations | SQLAlchemy + Alembic |
| Background jobs | APScheduler |

Left for later: the dashboard front end and distributed task queues.

## Data model (MVP)

Planned entities: Customer, Plan/Subscription, Briefing, Connected ad account, Campaign, Ad/Creative, Generated page, Agent run (log) and Daily metrics.

Key decisions:

- **Metrics:** hybrid approach. A daily job fetches numbers from the platform APIs and stores a per-campaign summary (date, campaign, impressions, clicks, spend, conversions).
- **Connected account tokens:** stored encrypted, with their expiry date recorded.
- **External IDs:** campaigns and ads store the platform ID (Google/Meta) so they can be synced and paused later.
- **Multi-user:** in the MVP, one customer maps to one login. The concept of an organization (for agencies) is only anticipated, not implemented.

## Project structure

```
.
├── app/
│   ├── core/        # configuration and security
│   ├── models/      # tables (SQLAlchemy)
│   ├── schemas/     # request and response validation
│   ├── routers/     # API routes
│   └── services/    # business logic
├── migrations/      # Alembic migrations
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

## Getting started

> This section will be filled in as the foundation is built.

Planned steps:

1. Create and activate a Python virtual environment.
2. Install the dependencies.
3. Copy `.env.example` to `.env` and fill in the variables.
4. Start PostgreSQL.
5. Apply the migrations.
6. Start the server.

## Configuration

Environment variables live in a `.env` file, which **never** goes into Git. The `.env.example` file lists only the variable names.

Planned variables: database URL, token encryption key and authentication signing key.

## Roadmap

- [ ] **Foundation:** repository, structure, FastAPI, configuration, PostgreSQL, SQLAlchemy and Alembic
- [ ] **Data model:** tables and first migration
- [ ] **Authentication and sign-up:** customer sign-up and login, route protection, customer plan
- [ ] Briefing flow
- [ ] Google Ads integration
- [ ] Meta Ads integration
- [ ] Simple page generation
- [ ] Daily metrics job

## License

To be decided.
