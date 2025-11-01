import requests
import hmac
import hashlib
import json
import os
from datetime import datetime

# --- CONFIGURATION (CRITICAL: REPLACE PLACEHOLDERS WITH REAL KEYS) ---
# When you get your Sumsub account, replace these strings!
SUMSUB_APP_TOKEN = "YOUR_SUMSUB_APP_TOKEN_HERE"
SUMSUB_SECRET_KEY = "YOUR_SUMSUB_SECRET_KEY_HERE" 
SUMSUB_BASE_URL = "https://api.sumsub.com"

def generate_external_user_id(user_id):
    """Generates a unique ID for Sumsub that links back to your database user."""
    return f"linx-user-{user_id}"

def get_sumsub_access_token(user):
    """Generates an access token for the Sumsub Web SDK (frontend)"""
    external_user_id = generate_external_user_id(user.id)
    
    headers = {
        'Accept': 'application/json',
        'X-App-Token': SUMSUB_APP_TOKEN
    }
    
    # Request token for the 'basic-kyc-level' level
    url = f"{SUMSUB_BASE_URL}/resources/accessTokens?userId={external_user_id}&levelName=basic-kyc-level"
    
    # Generate the required security signature
    signature = generate_sumsub_signature('POST', url)
    headers['X-App-Signature'] = signature
    
    try:
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        return response.json().get('token')
    except requests.exceptions.RequestException as e:
        print(f"Sumsub Token Error: {e}")
        return None

def generate_sumsub_signature(method, url, body=None):
    """Generates the required HMAC signature for Sumsub API calls"""
    # The signature uses the method, URL path, and request body
    path = url.replace(SUMSUB_BASE_URL, '')
    
    data_to_sign = f"{method.upper()} {path}"
    
    if body and method.upper() == 'POST':
        # Sumsub often requires the body content to be included in the signature calculation
        data_to_sign += json.dumps(body)

    secret = SUMSUB_SECRET_KEY.encode('utf-8')
    # Use HMAC-SHA256 for signing
    signature = hmac.new(secret, data_to_sign.encode('utf-8'), hashlib.sha256).hexdigest()
    return signature

def verify_sumsub_webhook(data, signature):
    """Verifies the incoming webhook request authenticity (Simplified check)"""
    # NOTE: The full, secure implementation is more complex, but this is a stub for the structure.
    # In production, you would calculate the expected signature and compare it to the one provided.
    return True 

# --- END OF kyc_service.py CONTENT ---
