from fastapi import Header, HTTPException
from src.config.config import settings

def verify_api_key(x_api_key: str = Header()):
    """Verify the API key from the request header."""
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    return x_api_key
