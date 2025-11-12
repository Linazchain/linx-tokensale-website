# Use Python 3.11 base image
FROM mcr.microsoft.com/devcontainers/python:3.11-bullseye

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# Install system dependencies including PostgreSQL and Redis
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

# Install Node.js (optional for any frontend tooling)
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs \
    && npm install -g npm@latest

# Configure PostgreSQL
RUN service postgresql start && \
    su - postgres -c "psql -c \"ALTER USER postgres PASSWORD 'postgres';\"" && \
    su - postgres -c "psql -c \"CREATE DATABASE linazchain_db;\"" || true

# Set working directory
WORKDIR /workspace

# Install Python development tools
RUN pip install --upgrade pip setuptools wheel && \
    pip install black flake8 pylint pytest pytest-cov ipython

# Setup script to start services
RUN echo '#!/bin/bash\n\
service postgresql start\n\
service redis-server start\n\
echo "Services started: PostgreSQL and Redis"\n\
exec "\$@"' > /usr/local/bin/start-services.sh && \
    chmod +x /usr/local/bin/start-services.sh

# Create entrypoint script
RUN echo '#!/bin/bash\n\
service postgresql start\n\
service redis-server start\n\
exec "\$@"' > /entrypoint.sh && \
    chmod +x /entrypoint.sh

# Expose ports
EXPOSE 5000 5432 6379

# Set the entrypoint
ENTRYPOINT ["/entrypoint.sh"]
CMD ["sleep", "infinity"]