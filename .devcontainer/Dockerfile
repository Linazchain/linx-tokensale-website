FROM mcr.microsoft.com/devcontainers/python:3.11-bullseye

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    postgresql \
    postgresql-contrib \
    postgresql-client \
    libpq-dev \
    redis-server \
    redis-tools \
    build-essential \
    curl \
    git \
    vim \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y nodejs

RUN service postgresql start && \
    su - postgres -c "psql -c \"ALTER USER postgres PASSWORD 'postgres';\"" && \
    su - postgres -c "psql -c \"CREATE DATABASE linazchain_db;\"" || true

WORKDIR /workspace

RUN pip install --upgrade pip setuptools wheel && \
    pip install black flake8 pylint pytest pytest-cov ipython

EXPOSE 5000 5432 6379

CMD ["sleep", "infinity"]