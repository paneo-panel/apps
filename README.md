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

## Included Curated Apps (14)

| App | ID | Category | Version | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **BookStack** | `bookstack` | Productivity | `25.02` | Laravel Wiki + MariaDB |
| **Firefly III** | `firefly-iii` | Productivity | `6.2.10` | Personal Finance + MariaDB |
| **Ghost** | `ghost` | CMS | `5.114` | Publishing & Newsletters + MySQL 8.4 |
| **Gitea** | `gitea` | DevTools | `1.23.6` | Rootless Git Server + PostgreSQL 16 |
| **Invoice Ninja** | `invoice-ninja` | Productivity | `5.11` | Invoicing + MariaDB |
| **Matomo** | `matomo` | Analytics | `5.2.2` | Privacy-first Web Analytics + MariaDB |
| **n8n** | `n8n` | Automation | `1.83.2` | Workflow Automation |
| **Nextcloud** | `nextcloud` | Productivity | `30.0.6` | Private Cloud + MariaDB + Redis |
| **Paperless-ngx** | `paperless-ngx` | Productivity | `2.14.7` | Document OCR + PostgreSQL + Redis |
| **Shopware 6** | `shopware6` | E-Commerce | `6.6.10.0` | Recommended ≥ 1 GB RAM |
| **Umami** | `umami` | Analytics | `2.17.0` | Cookie-free Analytics + PostgreSQL 16 |
| **Uptime Kuma** | `uptime-kuma` | Analytics | `1.23.16` | Self-hosted Uptime Monitoring |
| **Vaultwarden** | `vaultwarden` | Security | `1.33.2` | Bitwarden-compatible Password Manager |
| **WordPress** | `wordpress` | CMS | `6.7.2` | CMS + MariaDB |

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
