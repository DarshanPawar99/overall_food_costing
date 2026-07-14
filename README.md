# Ikigai Masala

Constraint-based weekly menu planner for corporate meal providers. Generates
Indian menus that respect cuisine themes, item cooldowns, color variety,
per-client customizations, and history.

- **Frontend:** Streamlit (Pulse / OP Lens visual design — light theme, Figtree)
- **Backend:** Flask API (auto-started by Streamlit on port 5000)
- **Solver:** Google OR-Tools CP-SAT
- **Database:** Local Excel files (`data/database/*.xlsx`) — clients, users, history, config
- **Auth:** bcrypt passwords + signed bearer tokens between Streamlit and Flask

The database layer is fully separated from the app: everything goes
through `src/db.py`, which returns an Excel-backed client
(`src/excel_db.py`) exposing the same chainable query interface the
code always used. Each table is one workbook under `data/database/`,
created automatically on first use — no external database, no
connection strings, no secrets required.

---

## Quick start

```bash
pip install -r requirements-dev.txt

# optional: seed client config + admin user (tables are auto-created)
python scripts/seed_database.py
ADMIN_EMAIL="you@company.com" ADMIN_PASSWORD="<≥8 chars>" \
  python scripts/seed_admin.py

streamlit run app.py
```

Open `http://localhost:8501`, log in, pick a client, generate a plan.

---

## Documentation

- [docs/setup.md](docs/setup.md) — prerequisites, install, secrets, seed,
  every env var the app reads.
- [docs/architecture.md](docs/architecture.md) — system diagram, layer
  overview, design choices, login / plan / save / regenerate sequence
  diagrams.
- [docs/api.md](docs/api.md) — endpoint table, response shapes (plan,
  health, metrics), concurrency semantics, rules reference, data model,
  output formats.
- [docs/operations.md](docs/operations.md) — testing, CI, structured
  logs + metrics, legacy-hash kill-switch playbook, troubleshooting table,
  project layout.

For a file-level symbol map optimised for Claude Code sessions, see
[`../CLAUDE.md`](../CLAUDE.md).

---

## Tests

```bash
pytest                # default (skips @slow)
pytest -m slow        # real-Excel full-pipeline tests
```

CI runs pytest + `ruff check --select=F,E9` + `bandit -ll` on every PR;
the slow suite runs on push-to-main and manual dispatch. See
[docs/operations.md](docs/operations.md#ci).
