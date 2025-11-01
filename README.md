# LinX Token Sale Website

Official repository for the LinX token offering platform.

## Features

- 🔐 User authentication with JWT
- 🔒 KYC/AML verification via Sumsub
- 🪙 Token purchase with blockchain verification
- 👨‍💼 Admin dashboard
- 📱 Mobile-ready API

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Authentication**: JWT (flask-jwt-extended)
- **Blockchain**: Web3.py (Polygon network)
- **KYC**: Sumsub API

## Setup

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `.\venv\Scripts\Activate.ps1` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Initialize database: `python init_db.py`
6. Run server: `python app.py`

## API Endpoints

- `POST /api/login` - User login
- `POST /api/register` - User registration
- `GET /api/profile` - User profile
- `POST /api/confirm_purchase` - Submit purchase
- `GET /api/admin/dashboard` - Admin panel

## Security Notes

⚠️ **IMPORTANT**: 
- Never commit `.env` files
- Change default secrets in production
- Use strong passwords
- Enable HTTPS in production

## License

Private - All rights reserved

## Contact

For questions or support, contact the development team.
