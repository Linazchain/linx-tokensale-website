# Use Python 3.11 as base image
FROM mcr.microsoft.com/devcontainers/python:3.11-bullseye

# Install system dependencies
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends \
    postgresql-client \
    libpq-dev \
    build-essential \
    curl \
    git \
    redis-tools \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install Node.js (for any frontend tooling if needed)
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs \
    && npm install -g npm@latest

# Set working directory
WORKDIR /workspace

# Install Python development tools
RUN pip install --upgrade pip setuptools wheel \
    && pip install black flake8 pylint pytest pytest-cov ipython

# Create non-root user (vscode user is already created in the base image)
# Ensure proper permissions
RUN chown -R vscode:vscode /workspace

# Set default user
USER vscode

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python3 --version || exit 1