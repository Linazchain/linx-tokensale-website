#!/bin/bash
set -e

echo "=========================================="
echo "Backend Development Environment Setup"
echo "=========================================="

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Start services
echo -e "${BLUE}Starting PostgreSQL and Redis...${NC}"
sudo service postgresql start
sudo service redis-server start
sleep 2

# Check services
if pg_isready -q; then
    echo -e "${GREEN}PostgreSQL is running${NC}"
else
    echo -e "${YELLOW}PostgreSQL may need manual start${NC}"
fi

if redis-cli ping > /dev/null 2>&1; then
    echo -e "${GREEN}Redis is running${NC}"
else
    echo -e "${YELLOW}Redis may need manual start${NC}"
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
    echo -e "${YELLOW}No requirements.txt found, installing Flask...${NC}"
    pip install flask flask-cors flask-sqlalchemy psycopg2-binary python-dotenv redis
fi

# Install development tools
pip install pytest pytest-cov black flake8 pylint ipython

# Create .env file
if [ ! -f ".env" ] && [ ! -f "backend/.env" ]; then
    echo -e "${BLUE}Creating .env file...${NC}"
    cat > .env << 'EOF'
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=dev-secret-key-change-in-production
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/linazchain_db
REDIS_URL=redis://localhost:6379/0
WEB3_PROVIDER_URI=http://localhost:8545
EOF
fi

# Initialize database
echo -e "${BLUE}Setting up database...${NC}"
sudo -u postgres psql -c "SELECT 1 FROM pg_database WHERE datname = 'linazchain_db'" | grep -q 1 || \
sudo -u postgres psql -c "CREATE DATABASE linazchain_db;"

echo ""
echo "=========================================="
echo -e "${GREEN}Setup Complete!${NC}"
echo "=========================================="
echo ""
echo -e "${BLUE}Services:${NC}"
echo "  PostgreSQL: localhost:5432 (user: postgres, pass: postgres)"
echo "  Redis: localhost:6379"
echo "  Python venv: ./venv"
echo ""
echo -e "${YELLOW}Quick Start:${NC}"
echo "  source venv/bin/activate"
echo "  flask run --host=0.0.0.0"
echo ""