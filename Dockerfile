FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7

ENV PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1

RUN useradd --create-home app && mkdir /app && chown app:app /app
WORKDIR /app
USER app
ENV PATH="/home/app/.local/bin:${PATH}"
# Editable install needs the package source; tests are copied last so test edits reuse the install layer.
COPY --chown=app:app pyproject.toml README.md LICENSE ./
COPY --chown=app:app src ./src
RUN pip install --user -e ".[dev]"
COPY --chown=app:app tests ./tests

# Default: lint, type check, then run the tests.
CMD ["sh", "-c", "ruff check . && ruff format --check . && mypy && pytest -q -p no:cacheprovider"]
