FROM python:3.13-slim AS base
WORKDIR /srv
COPY app/requirements.txt app/requirements.txt
RUN pip install --no-cache-dir -r app/requirements.txt
COPY app app
COPY ci ci

# `docker build --target test .` runs the unit tests; a failing test fails the build.
FROM base AS test
COPY app/requirements-dev.txt app/requirements-dev.txt
RUN pip install --no-cache-dir -r app/requirements-dev.txt
RUN sh ci/test.sh

FROM base
RUN useradd --uid 10001 --no-create-home app
USER 10001
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
