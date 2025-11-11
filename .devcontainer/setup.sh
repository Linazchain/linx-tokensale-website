#!/bin/bash
set -e

echo "=========================================="
echo "Setting up Backend Development Environment"
echo "=========================================="

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Create Python virtual environment
echo -e "${BLUE}Creating Python virtual environment...${NC}"
python3 -m venv venv

# Activate virtual environment
echo -e "${BLUE}Activating virtual environment...${NC}"
source venv/bin/activate

# Upgrade pip
echo -e "${BLUE}Upgrading pip...${NC}"
pip install --upgrade pip

# Install Python dependencies
if [ -f "requirements.txt" ]; then
    echo -e "${GREEN}Installing Python dependencies from requirements.txt...${NC}"
    pip install -r requirements.txt
elif [ -f "backend/requirements.txt" ]; then
    echo -e "${GREEN}Installing Python dependencies from backend/requirements.txt...${NC}"
    pip install -r backend/requirements.txt
else
    echo -e "${YELLOW}No requirements.txt found${NC}"
    echo -e "${YELLOW}Installing common Flask packages...${NC}"
    pip install flask flask-cors flask-sqlalchemy psycopg2-binary python-dotenv
fi

# Install development tools
echo -e "${BLUE}Installing development tools...${NC}"
pip install pytest pytest-cov black flake8 pylint ipython

# Check PostgreSQL
echo -e "${BLUE}Checking PostgreSQL...${NC}"
if command -v psql &> /dev/null; then
    echo -e "${GREEN}PostgreSQL client installed${NC}"
else
    echo -e "${YELLOW}PostgreSQL client not found${NC}"
fi

# Check Redis
echo -e "${BLUE}Checking Redis...${NC}"
if command -v redis-cli &> /dev/null; then
    echo -e "${GREEN}Redis client installed${NC}"
else
    echo -e "${YELLOW}Redis client not found${NC}"
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ] && [ ! -f "backend/.env" ]; then
    echo -e "${BLUE}Creating .env template...${NC}"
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

# API Keys (add your keys here)
# INFURA_PROJECT_ID=your_infura_project_id
# ALCHEMY_API_KEY=your_alchemy_api_key
EOF
    echo -e "${GREEN}.env template created${NC}"
fi

echo "=========================================="
echo -e "${GREEN}Backend environment setup complete!${NC}"
echo "=========================================="
echo ""
echo -e "${BLUE}Virtual environment activated at: ./venv${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "  1. Update .env with your configuration"
echo "  2. Run Flask app: python app.py (or python backend/app.py)"
echo "  3. Run tests: pytest"
echo "  4. Format code: black ."
echo ""
echo -e "${BLUE}Database setup:${NC}"
echo "  - PostgreSQL is available on port 5432"
echo "  - Default credentials: postgres/postgres"
echo "  - Create database: psql -U postgres -c 'CREATE DATABASE linazchain_db;'"
echo ""
echo -e "${BLUE}Useful commands:${NC}"
echo "  - Activate venv: source venv/bin/activate"
echo "  - Install package: pip install <package>"
echo "  - Run Flask: flask run --host=0.0.0.0"
echo "  - Run tests: pytest -v"
echo "  - Format code: black ."
echo "  - Lint code: flake8 ."