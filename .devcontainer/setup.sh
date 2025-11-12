#!/bin/bash
set -e

echo "=========================================="
echo "Backend Environment Setup"
echo "=========================================="

GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}Starting services...${NC}"
sudo service postgresql start
sudo service redis-server start
sleep 2

if pg_isready -q; then
    echo -e "${GREEN}PostgreSQL running${NC}"
fi

if redis-cli ping > /dev/null 2>&1; then
    echo -e "${GREEN}Redis running${NC}"
fi

echo -e "${BLUE}Creating Python venv...${NC}"
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip

if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
elif [ -f "backend/requirements.txt" ]; then
    pip install -r backend/requirements.txt
else
    pip install flask flask-cors flask-sqlalchemy psycopg2-binary python-dotenv redis
fi

pip install pytest pytest-cov black flake8 ipython

if [ ! -f ".env" ] && [ ! -f "backend/.env" ]; then
    cat > .env << 'EOF'
FLASK_APP=app.py
FLASK_ENV=development
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/linazchain_db
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=dev-secret-key
EOF
fi

sudo -u postgres psql -c "SELECT 1 FROM pg_database WHERE datname = 'linazchain_db'" | grep -q 1 || \
sudo -u postgres psql -c "CREATE DATABASE linazchain_db;"

echo ""
echo -e "${GREEN}Setup Complete!${NC}"
echo "Services: PostgreSQL (5432), Redis (6379)"
echo "Activate venv: source venv/bin/activate"