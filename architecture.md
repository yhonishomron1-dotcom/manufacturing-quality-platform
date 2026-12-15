# Architecture

- Streamlit presentation layer: `app.py`
- Statistical calculations: `src/qualityhub/spc.py`
- SQLAlchemy data layer: `src/qualityhub/database.py`
- SQLite persistence: `data/quality.db`
- Automated tests: `tests/`
- CI: GitHub Actions workflow

The application is single-user/local by default. It has no authentication, role-based access, immutable audit trail, formal validation package or backup/recovery controls. It is not intended for operational batch disposition.
