# Use Microsoft's universal devcontainer base image with Node.js and Python
FROM mcr.microsoft.com/devcontainers/universal:2-linux

# Install system dependencies for Python packages and Node.js native modules
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends \
    build-essential \
    libpq-dev \
    postgresql-client \
    curl \
    git \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /workspace

# Create non-root user if needed (universal image already has 'codespace' user)
# Ensure proper permissions
RUN chown -R codespace:codespace /workspace

# Set default user
USER codespace

# Install global npm packages that might be useful
RUN npm install -g nodemon npm-check-updates

# Healthcheck to ensure container is ready
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD node --version && python3 --version || exit 1