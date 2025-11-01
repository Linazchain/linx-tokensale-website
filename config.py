import os

class Config(object):
    # Base directory for the application
    basedir = os.path.abspath(os.path.dirname(__file__))
    
    # SQLite Database Configuration for all tracking and user data
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'site_data.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret Key for security (NOTE: For production, this should be an environment variable)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-very-secret-and-hard-to-guess-string-12345'

    # --- Token Sale Parameters (Updated from Memorandum) ---
    COMPANY_NAME = "Linazchain"
    TOKEN_NAME = "Lincoin"
    TOKEN_SYMBOL = "LNC"
    
    # Token Economics
    TOKEN_PRICE_USD = 1.00 # Updated price: $1 per token [cite: 35]
    MIN_PURCHASE_USD = 50 # Updated minimum: $50 USD equivalent 
    MAX_PURCHASE_USD = 50000 # Maximum purchase amount 
    
    # Blockchain Details (Placeholders)
    LNC_SMART_CONTRACT_ADDRESS = "0x..." # Lincoin Smart Contract Address
    PAYMENT_WALLET_ADDRESS = "0x..." # The wallet address where purchasing funds will be sent
