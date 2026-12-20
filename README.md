# Aman Soni

**Backend & AI application engineer** · Python, TypeScript, PostgreSQL

I build APIs and AI applications for document review, search and recommendations. I like testing the cases that can quietly go wrong. What happens when two buyers want the last ticket, a model cites the wrong page, or a ranking service stops responding?

I’m looking for **2027 backend and AI application engineering roles** where I can own a feature from its database design through evaluation and deployment.

[Portfolio](https://amansoni-dev.vercel.app) · [LinkedIn](https://linkedin.com/in/aman-soni1) · [Email](mailto:risingdeveloper14@gmail.com)

## Selected projects

### [Pulse](https://github.com/amangit1314/Pulse) · Event discovery and booking

Pulse ranks events using 384-dimensional embeddings and falls back to ordinary search if the ranker is unavailable. PostgreSQL serializes reservations for each event. In a last-seat race, one buyer succeeded and the other received a capacity error.

[Run the browser test](https://github.com/amangit1314/Pulse/blob/master/backend/tests/checkout.mjs) · [See the latency measurements](https://github.com/amangit1314/Pulse/blob/master/docs/VERIFICATION.md) · [CI results](https://github.com/amangit1314/Pulse/actions/workflows/pulse.yml)

### [Lens](https://github.com/amangit1314/lens) · LLM tracing and evaluation

Lens records Python model calls in SQLite and compares evaluation runs. The offline demo introduces a wrong answer, identifies the failing case and exits with a failure code that CI can catch.

[Try the regression demo](https://github.com/amangit1314/lens/blob/main/examples/check-regression.sh) · [Release v0.1.0](https://github.com/amangit1314/lens/releases/tag/v0.1.0)

### [repo-rag](https://github.com/amangit1314/repo-rag) · Repository search with citations

Ask which projects use a technology or how a feature works. The agent chooses GitHub tools, retrieves relevant repository content and cites the sources behind its answer.

## Document AI

I built two private demos with synthetic data to illustrate techniques from my professional work. These results come from offline tests.

| Project | What I tested |
| --- | --- |
| **DocVision AI** | A reviewer can trace an extracted value to its page and bounding box. When the same amount appears twice, even on different pages, the demo asks for review instead of highlighting an arbitrary match. |
| **TemplateForge AI** | A user maps nested data to a template, reviews a version and approves it for export. A 100-row test checked every label and quantity across HTML, DOCX and an eight-page PDF. |

## Tools I use

- **Backend** · FastAPI, Node.js, Express, PostgreSQL, Prisma, Redis
- **AI applications** · Retrieval, tool calling, Gemini, sentence embeddings, pgvector, evaluation
- **Delivery** · Next.js, React, Docker, Supabase, Google Cloud Run, GitHub Actions

## GitHub activity

![Contributions, active days and longest streak over 180 days, grouped into five-day bars](./assets/activity.svg)

[Chart source](./scripts/activity.py) · [Daily refresh](https://github.com/amangit1314/amangit1314/actions/workflows/activity.yml)
