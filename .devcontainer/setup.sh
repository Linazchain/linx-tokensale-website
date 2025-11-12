#!/bin/bash
set -e

echo "=========================================="
echo "🚀 Backend Development Environment Setup"
echo "=========================================="

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Start services
echo -e "${BLUE}Starting PostgreSQL and Redis...${NC}"
service postgresql start
service redis-server start
sleep 2

# Check PostgreSQL
if pg_isready -q; then
    echo -e "${GREEN}✅ PostgreSQL is running${NC}"
else
    echo -e "${YELLOW}⚠️  PostgreSQL may need manual start: sudo service postgresql start${NC}"
fi

# Check Redis
if redis-cli ping > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Redis is running${NC}"
else
    echo -e "${YELLOW}⚠️  Redis may need manual start: sudo service redis-server start${NC}"
fi

# Create Python virtual environment
echo -e "${BLUE}Creating Python virtual environment...${NC}"
python3 -m venv venv

# Activate and install dependencies
echo -e "${BLUE}Installing Python dependencies...${NC}"
source venv/bin/activate
pip install --upgrade pip

# Install from requirements.txt if it exists
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
elif [ -f "backend/requirements.txt" ]; then
    pip install -r backend/requirements.txt
else
    echo -e "${YELLOW}No requirements.txt found, installing common packages...${NC}"
    pip install flask flask-cors flask-sqlalchemy psycopg2-binary python-dotenv redis
fi

# Install development tools
pip install pytest pytest-cov black flake8 pylint ipython

# Create .env file if it doesn't exist
if [ ! -f ".env" ] && [ ! -f "backend/.env" ]; then
    echo -e "${BLUE}Creating .env file...${NC}"
    cat > .env << 'EOF'
# Flask Configuration
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=dev-secret-key-change-in-production

# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/linazchain_db

# Redis Configuration
REDIS_URL=redis://localhost:6379/0

# Blockchain Configuration
WEB3_PROVIDER_URI=http://localhost:8545
EOF
    echo -e "${GREEN}✅ .env file created${NC}"
fi

# Initialize database
echo -e "${BLUE}Setting up database...${NC}"
sudo -u postgres psql -c "SELECT 1 FROM pg_database WHERE datname = 'linazchain_db'" | grep -q 1 || \
sudo -u postgres psql -c "CREATE DATABASE linazchain_db;"

echo ""
echo "=========================================="
echo -e "${GREEN}✅ Setup Complete!${NC}"
echo "=========================================="
echo ""
echo -e "${BLUE}Services Status:${NC}"
echo "  🐘 PostgreSQL: localhost:5432 (user: postgres, pass: postgres)"
echo "  🔴 Redis: localhost:6379"
echo "  🐍 Python venv: ./venv"
echo ""
echo -e "${YELLOW}Quick Start:${NC}"
echo "  1. Activate venv: source venv/bin/activate"
echo "  2. Run Flask: flask run --host=0.0.0.0"
echo "  3. Run tests: pytest"
echo ""
echo -e "${YELLOW}Database Commands:${NC}"
echo "  Connect: psql -U postgres -d linazchain_db"
echo "  List DBs: psql -U postgres -l"
echo ""
echo -e "${YELLOW}Redis Commands:${NC}"
echo "  CLI: redis-cli"
echo "  Test: redis-cli ping"
echo ""