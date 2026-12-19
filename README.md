# Paneo Official 1-Click App Catalog (`paneo-panel/apps`)

Curated, security-hardened, pinned-version application manifests for the **[Paneo](https://github.com/paneo-panel)** Hybrid Hosting Panel.

Connecting this repository to your Paneo instance lets you receive updated Docker image tags, security patches, and new 1-click apps automatically — without rebuilding `paneo-panel`.

---

## Quick Setup in Paneo

1. Sign in as **Super-Admin** and open **App Catalog (`/apps`)**.
2. Expand **External Git Catalogs (Super-Admin)** at the bottom of the page.
3. Add a new source:
   - **Name:** `paneo-official`
   - **HTTPS Git URL:** `https://github.com/paneo-panel/apps.git`
   - **Branch:** `main`
   - **Subdirectory:** `manifests` *(or leave empty — auto-detected)*
   - **Auto-Sync:** `6` hours *(recommended)*
4. Click **Add Git Catalog** — Paneo clones the repo via `paneo-agent`, validates every manifest against Paneo's multi-tenant Docker security policy, and activates the catalog immediately.

---

## Included Curated Apps (38)

| App | ID | Category | Version | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Baserow** | `baserow` | Productivity | `3.0.2` | No-Code Database + PostgreSQL 16 + Redis |
| **BookOrbit** | `bookorbit` | Productivity | `3.13.0` | E-Book/Audiobook/Comic Library + pgvector PostgreSQL |
| **BookStack** | `bookstack` | Productivity | `25.02` | Laravel Wiki + MariaDB |
| **Collabora Online (CODE)** | `collabora-online` | Productivity | `25.04.10` | WOPI Office Server for Nextcloud Office (no caps) |
| **Directus** | `directus` | DevTools | `12.7.0` | Headless CMS & API + PostgreSQL 16 + Redis |
| **Firefly III** | `firefly-iii` | Productivity | `6.2.10` | Personal Finance + MariaDB |
| **Ghost** | `ghost` | CMS | `5.114` | Publishing & Newsletters + MySQL 8.4 |
| **Gitea** | `gitea` | DevTools | `1.23.6` | Rootless Git Server + PostgreSQL 16 |
| **Gotenberg** | `gotenberg` | DevTools | `9.16.0` | PDF Generation API (Chromium + LibreOffice + Basic Auth) |
| **imgproxy** | `imgproxy` | DevTools | `4.0.27` | High-Performance WebP/AVIF Image Proxy + HMAC Key/Salt |
| **Immich** | `immich` | Productivity | `3.4.3` | Photo & Video Backup + ML + pgvector + Valkey |
| **Invoice Ninja** | `invoice-ninja` | Productivity | `5.11` | Invoicing + MariaDB |
| **Kimai** | `kimai` | Productivity | `2.76.0` | Time Tracking + MariaDB |
| **Linkwarden** | `linkwarden` | Productivity | `2.17.0` | Bookmark & Webpage Archiver + PostgreSQL 16 |
| **Listmonk** | `listmonk` | Automation | `6.2.0` | Self-Hosted Newsletter & Mailing Lists + PostgreSQL 16 |
| **LiteLLM Proxy** | `litellm` | DevTools | `1.114.0` | Unified AI Gateway + Admin UI + PostgreSQL 16 |
| **Matomo** | `matomo` | Analytics | `5.2.2` | Privacy-first Web Analytics + MariaDB |
| **Meilisearch** | `meilisearch` | DevTools | `1.60.2` | Full-Text & Hybrid Search Engine |
| **Metabase** | `metabase` | Analytics | `0.66.1` | BI & SQL Dashboards + PostgreSQL 16 |
| **n8n** | `n8n` | Automation | `1.83.2` | Workflow Automation |
| **Nextcloud** | `nextcloud` | Productivity | `30.0.6` | Private Cloud + MariaDB + Redis + Multi-Hop Upgrade Path |
| **NocoDB** | `nocodb` | DevTools | `2026.11.0` | Open-Source Airtable + PostgreSQL 16 |
| **OnlyOffice Document Server** | `onlyoffice` | Productivity | `10.0.0` | Collaborative Office Server + JWT |
| **Open WebUI** | `open-webui` | DevTools | `0.14.1` | Self-Hosted AI Chat UI (pairs with LiteLLM / Ollama) |
| **Paperless-ngx** | `paperless-ngx` | Productivity | `2.14.7` | Document OCR + PostgreSQL + Redis |
| **Payload CMS** | `payload` | CMS | `3.97.0` | Code-First Next.js Headless CMS + PostgreSQL 16 (Custom App Image) |
| **Pocket ID** | `pocket-id` | Security | `3.2.0` | Passwordless Passkey OIDC SSO Provider |
| **Prefect 3** | `prefect` | Automation | `3.9.8` | Python Workflow Orchestration + PostgreSQL 16 |
| **Redmine** | `redmine` | Productivity | `7.0.4` | Project Management & Issue Tracker + PostgreSQL 16 |
| **S3 Proxy** | `s3-proxy` | DevTools | `5.3.0` | Reverse Proxy for S3-Compatible Buckets (`/proxy/conf` volume) |
| **Shopware 6** | `shopware6` | E-Commerce | `6.6.10.0` | Recommended ≥ 1 GB RAM |
| **Stirling-PDF** | `stirling-pdf` | Productivity | `3.6.1` | Privacy-first All-in-One PDF Toolkit |
| **Umami** | `umami` | Analytics | `3.5.0` | Cookie-free Analytics + PostgreSQL 16 |
| **Uptime Kuma** | `uptime-kuma` | Analytics | `1.23.16` | Self-hosted Uptime Monitoring |
| **Vaultwarden** | `vaultwarden` | Security | `1.33.2` | Bitwarden-compatible Password Manager |
| **Vikunja** | `vikunja` | Productivity | `2.8.0` | To-Do & Kanban Manager + PostgreSQL 16 |
| **Windmill** | `windmill` | Automation | `1.913.0` | Developer Workflow Engine + Worker + PostgreSQL 16 |
| **WordPress** | `wordpress` | CMS | `6.7.2` | Native (WP-CLI Toolkit) & Docker + MariaDB |

---

## Security & Manifest Guidelines (PR Checklist)

Every manifest in `manifests/*.yaml` is verified both by GitHub Actions CI and at runtime by `paneo-panel` before activation:

1. **Pinned image tags only** — `:latest` or untagged images are strictly forbidden.
2. **Zero hardcoded secrets** — declare generated secrets under `docker.secrets` (`alnum`, `hex`, `base64`, `laravel_base64`) and reference them via `${SECRET_KEY}` inside `compose_template` or `env`. Paneo stores them encrypted at rest using AES-256-GCM.
3. **No container escape directives** — `privileged`, `cap_add`, `devices`, `network_mode: host`, `pid: host`, `/var/run/docker.sock` mounts, and external networks/volumes are blocked.
4. **Collision-free sidecar service names** — in multi-service stacks, name services `db-{{.Name}}`, `redis-{{.Name}}`, and `web-{{.Name}}` so multiple apps in the same workspace never collide on DNS aliases (and databases start before web containers).
5. **Loopback port mapping only** — expose a single container port (`ports: ["80"]`); Paneo automatically binds `127.0.0.1:<allocated_port>` and provisions HTTPS via Caddy.
6. **Bilingual metadata** — provide both `summary_de` and `summary_en`.

---

## License

MIT License — see [LICENSE](LICENSE).
