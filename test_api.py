import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    print("API Key not loaded!")
else:
    print("API Key loaded successfully!")
    print("Key length:", len(API_KEY))