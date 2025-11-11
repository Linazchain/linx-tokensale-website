#!/bin/bash
set -e

echo "=========================================="
echo "Setting up development environment..."
echo "=========================================="

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Install Node.js dependencies
if [ -f "package.json" ]; then
    echo -e "${GREEN}Installing Node.js dependencies...${NC}"
    npm install
else
    echo -e "${YELLOW}No package.json found, skipping npm install${NC}"
fi

# Setup Python virtual environment
if [ -f "backend/requirements.txt" ]; then
    echo -e "${GREEN}Creating Python virtual environment...${NC}"
    python3 -m venv backend/venv
    
    echo -e "${GREEN}Activating virtual environment and installing dependencies...${NC}"
    source backend/venv/bin/activate
    pip install --upgrade pip
    pip install -r backend/requirements.txt
    
    echo -e "${GREEN}Python environment ready!${NC}"
else
    echo -e "${YELLOW}No requirements.txt found, skipping Python setup${NC}"
fi

# Install Hardhat dependencies if present
if [ -f "hardhat.config.js" ] || [ -f "hardhat.config.ts" ]; then
    echo -e "${GREEN}Installing Hardhat dependencies...${NC}"
    npm install --save-dev hardhat
fi

echo "=========================================="
echo -e "${GREEN}Environment setup complete!${NC}"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  - Backend: cd backend && source venv/bin/activate && python app.py"
echo "  - Frontend: npm run dev"
echo "  - Blockchain: npx hardhat node"