# Backend Development Environment

This Codespace is optimized for Python/Flask backend development.

## 🚀 Included Features

### Languages & Frameworks
- Python 3.11
- Flask (installed via requirements.txt)
- Node.js 18.x (for any frontend tooling)

### Databases & Caching
- PostgreSQL 15 (localhost:5432)
- Redis (localhost:6379)

### Development Tools
- Black (code formatter)
- Flake8 (linter)
- Pylint (linter)
- Pytest (testing framework)
- IPython (enhanced Python REPL)

### VSCode Extensions
- Python language support
- Database management tools
- Redis client
- REST API testing (Thunder Client, REST Client)
- Git tools (GitLens, Git Graph)

## 📁 Project Structure

\\\
/workspace/
├── venv/              # Python virtual environment
├── app.py             # Main Flask application
├── requirements.txt   # Python dependencies
├── .env              # Environment variables
└── .devcontainer/    # Codespace configuration
\\\

## 🔧 Getting Started

### 1. Activate Virtual Environment
\\\ash
source venv/bin/activate
\\\

### 2. Configure Environment Variables
Edit \.env\ file with your configuration:
\\\ash
nano .env
\\\

### 3. Setup Database
\\\ash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE linazchain_db;

# Run migrations (if you have them)
flask db upgrade
\\\

### 4. Run Flask Application
\\\ash
# Development server
flask run --host=0.0.0.0

# Or with Python
python app.py
\\\

### 5. Access Your Application
- Flask Backend: http://localhost:5000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## 🧪 Testing

\\\ash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test file
pytest tests/test_api.py
\\\

## 🎨 Code Quality

\\\ash
# Format code with Black
black .

# Lint with Flake8
flake8 .

# Lint with Pylint
pylint app.py
\\\

## 📦 Managing Dependencies

\\\ash
# Install new package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt
\\\

## 🗄️ Database Operations

\\\ash
# Connect to PostgreSQL
psql -U postgres -d linazchain_db

# Import SQL file
psql -U postgres -d linazchain_db -f schema.sql

# Backup database
pg_dump -U postgres linazchain_db > backup.sql
\\\

## 🔴 Redis Operations

\\\ash
# Connect to Redis
redis-cli

# Test connection
redis-cli ping

# Monitor Redis
redis-cli monitor
\\\

## 🐛 Debugging

### Using VSCode Debugger
1. Set breakpoints in your code
2. Press F5 or go to Run → Start Debugging
3. Choose "Python: Flask" configuration

### Using IPython
\\\ash
ipython
>>> from app import app, db
>>> # Interactive debugging
\\\

## 📝 Environment Variables

Required environment variables (in \.env\):
- \FLASK_APP\: Entry point for Flask application
- \FLASK_ENV\: development/production
- \DATABASE_URL\: PostgreSQL connection string
- \REDIS_URL\: Redis connection string
- \SECRET_KEY\: Flask secret key

## 🔒 Security Notes

- Never commit \.env\ file to version control
- Change \SECRET_KEY\ in production
- Use strong database passwords in production
- Keep dependencies updated

## 🆘 Troubleshooting

### Virtual Environment Not Activated
\\\ash
source venv/bin/activate
\\\

### PostgreSQL Connection Issues
\\\ash
# Check if PostgreSQL is running
pg_isready

# Restart PostgreSQL
sudo service postgresql restart
\\\

### Redis Connection Issues
\\\ash
# Check if Redis is running
redis-cli ping

# Start Redis
redis-server
\\\

### Port Already in Use
\\\ash
# Find process using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>
\\\

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/documentation)
- [Python Testing with Pytest](https://docs.pytest.org/)
