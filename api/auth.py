import requests
from app_config.settings import API_KEY

def get_session():
    session = requests.Session()
    session.headers.update({"x-api-key": API_KEY})
    return session