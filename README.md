# Aman Soni

**Backend & AI application engineer** · Python, TypeScript, PostgreSQL

I build APIs and AI applications for document review, search and recommendations. I like testing the cases that can quietly go wrong. What happens when two buyers want the last ticket, a model cites the wrong page, or a ranking service stops responding?

I’m looking for **2027 backend and AI application engineering roles** where I can own a feature from its database design through evaluation and deployment.

[Portfolio](https://amansoni-dev.vercel.app) · [LinkedIn](https://linkedin.com/in/aman-soni1) · [Email](mailto:risingdeveloper14@gmail.com)

## Selected projects

### [Pulse](https://github.com/amangit1314/Pulse) · Event discovery and booking

Pulse ranks events using 384-dimensional embeddings and falls back to ordinary search if the ranker is unavailable. PostgreSQL serializes reservations for each event. In a last-seat race, one buyer succeeded and the other received a capacity error.

[Run the browser test](https://github.com/amangit1314/Pulse/blob/master/backend/tests/checkout.mjs) · [See the latency measurements](https://github.com/amangit1314/Pulse/blob/master/docs/VERIFICATION.md) · [CI results](https://github.com/amangit1314/Pulse/actions/workflows/pulse.yml)

### Amanic · Personal AI workspace in development

I built a desktop workspace that streams replies to a browser on the same computer. Project chats stay local. I tested it by starting a conversation in one window, replying from the other and deleting the thread in both.

### [Lens](https://github.com/amangit1314/lens) · LLM tracing and evaluation

Lens records Python model calls in SQLite and compares evaluation runs. The offline demo introduces a wrong answer, identifies the failing case and exits with a failure code that CI can catch.

[Try the regression demo](https://github.com/amangit1314/lens/blob/main/examples/check-regression.sh) · [Release v0.1.0](https://github.com/amangit1314/lens/releases/tag/v0.1.0)

### [repo-rag](https://github.com/amangit1314/repo-rag) · Repository search with citations

Ask which projects use a technology or how a feature works. The agent chooses GitHub tools, retrieves relevant repository content and cites the sources behind its answer. [My latest tests](https://github.com/amangit1314/repo-rag/blob/feature/scoped-retrieval/tests/unit/test_scope.py) check that a search bound to one repository excludes results from another.

### [Kramloom](https://github.com/amangit1314/kramloom) · Java practice in the browser

I turned my Java study archive into a practice studio. Kramloom runs Java locally with WebAssembly, saves drafts and streaks in the browser, and unlocks each reference after your first submission. Seven exercises have automated checks across 27 cases. The other 441 are for self-review.

[Try reversing an array](https://amangit1314.github.io/kramloom/problems/reverse-an-array/) · [Browse the sheet](https://amangit1314.github.io/kramloom/) · [Preview release](https://github.com/amangit1314/kramloom/releases/tag/v3.0.0-alpha.2)

## Document AI

I built two private demos with synthetic data to illustrate techniques from my professional work. These results come from offline tests.

| Project | What I tested |
| --- | --- |
| **DocVision AI** | A reviewer can trace an extracted value to its page and bounding box. When the same amount appears twice, even on different pages, the demo asks for review instead of highlighting an arbitrary match. |
| **TemplateForge AI** | A user maps nested data to a template, reviews a version and approves it for export. A 100-row test checked every label and quantity across HTML, DOCX and an eight-page PDF. |

## Technologies I work with

**AI & document processing**<br>
Python, FastAPI, Gemini, PyTorch, sentence embeddings, pgvector, Pydantic and Jinja2. I use them for retrieval, ranking, extraction and document generation.

![AI and document processing](https://skillicons.dev/icons?i=python,fastapi,pytorch,tensorflow,postgres)

**Backend & APIs**<br>
Node.js, NestJS, Express, FastAPI, Python, JavaScript, TypeScript, GraphQL, Go, Java and Spring Boot

![Backend technologies](https://skillicons.dev/icons?i=nodejs,nestjs,express,fastapi,python,javascript,typescript,graphql,go,java,spring)

**Databases & storage**<br>
PostgreSQL, MySQL, DynamoDB, Redis, Prisma, MongoDB, SQLite and Supabase

Exploring [Neon Postgres](https://neon.com/) for hosted vector search and [Neo4j](https://neo4j.com/) for graph queries.

![Database technologies](https://skillicons.dev/icons?i=postgres,mysql,dynamodb,redis,prisma,mongodb,sqlite,supabase)

**Frontend & mobile**<br>
Next.js, React, Tailwind CSS, Three.js, Vite, Vitest, Dart, Flutter and Kotlin

![Frontend and mobile technologies](https://skillicons.dev/icons?i=nextjs,react,tailwind,threejs,vite,vitest,dart,flutter,kotlin)

**Cloud, infrastructure & observability**<br>
AWS, Google Cloud, Docker, Kubernetes, GitHub Actions, Vercel, Kafka, Grafana, Prometheus, RabbitMQ, Nginx, Firebase and Terraform

![Cloud and infrastructure technologies](https://skillicons.dev/icons?i=aws,gcp,docker,kubernetes,githubactions,vercel,kafka,grafana,prometheus,rabbitmq,nginx,firebase,terraform&perline=7)

## Languages across my public repositories

GitHub measures these percentages by code size. Private projects and professional work are outside this breakdown.

<!-- charts:start -->

![Language percentages across public repositories](./assets/languages.svg)

<details>
<summary>All languages and percentages</summary>

| Language | Share of code |
| --- | ---: |
| TypeScript | 53.93% |
| Dart | 20.16% |
| Java | 7.81% |
| JavaScript | 6.19% |
| Shell | 4.71% |
| Python | 1.74% |
| Kotlin | 1.21% |
| C++ | 1.01% |
| HTML | 0.99% |
| CSS | 0.72% |
| CMake | 0.54% |
| Ruby | 0.30% |
| Swift | 0.25% |
| SCSS | 0.18% |
| Objective-C | 0.15% |
| C | 0.05% |
| PLpgSQL | 0.03% |
| Dockerfile | 0.02% |
| Mako | &lt;0.01% |
| EJS | &lt;0.01% |

</details>

## GitHub activity

![Contributions over the last 180 days](./assets/activity.svg)

Expand a period to see contributions, active days and the longest streak within it.

<details>
<summary><b>All time</b> · 2,351 contributions</summary>

![All time GitHub activity](./assets/all-time.svg)

</details>

<details>
<summary><b>2027</b> · 0 contributions</summary>

![2027 GitHub activity](./assets/2027.svg)

</details>

<details>
<summary><b>2026</b> · 443 contributions</summary>

![2026 GitHub activity](./assets/2026.svg)

</details>

<details>
<summary><b>2025</b> · 260 contributions</summary>

![2025 GitHub activity](./assets/2025.svg)

</details>

<details>
<summary><b>2024</b> · 281 contributions</summary>

![2024 GitHub activity](./assets/2024.svg)

</details>

<details>
<summary><b>2023</b> · 376 contributions</summary>

![2023 GitHub activity](./assets/2023.svg)

</details>

<details>
<summary><b>2022</b> · 322 contributions</summary>

![2022 GitHub activity](./assets/2022.svg)

</details>

<details>
<summary><b>2021</b> · 502 contributions</summary>

![2021 GitHub activity](./assets/2021.svg)

</details>

<details>
<summary><b>2020</b> · 167 contributions</summary>

![2020 GitHub activity](./assets/2020.svg)

</details>

<!-- charts:end -->

[Chart source](./scripts/activity.py) · [Daily refresh](https://github.com/amangit1314/amangit1314/actions/workflows/activity.yml)
