import os

# Ports
API_PORT = int(os.getenv("API_PORT", 8000))

# Gemini config
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
USE_REAL_GEMINI = os.getenv("USE_REAL_GEMINI", "false").lower() == "true"
