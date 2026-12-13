FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv
WORKDIR /srv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-cache
ENV PATH="/srv/.venv/bin:$PATH"
# #17: the commit this image was built from, for run records (compose passes it as a build arg).
ARG GIT_COMMIT=uncommitted
ENV GIT_COMMIT=$GIT_COMMIT
COPY app app
COPY migrations migrations
COPY alembic.ini .
ENV DATA_DIR=/srv/data
CMD ["sh", "-c", "uv run --no-dev alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
