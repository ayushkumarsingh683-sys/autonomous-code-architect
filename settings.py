import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base Configuration
PRIMARY_MODEL = "gemini-2.5-flash"

# Low temperature for the Developer Agent to keep code logical
DEVELOPER_LLM_TEMPERATURE = 0.5

# Near-zero temperature for the Auditor Agent to ensure strict policy compliance
AUDITOR_LLM_TEMPERATURE = 0.1

# Safety limit counting total agent loops to prevent infinite API calls
MAX_AUTONOMOUS_ITERATIONS = 3

# Timeout threshold in seconds before an API call to Google fails
API_TIMEOUT_SECONDS = 30.0

# Dynamic path to find the policies.txt file relative to this project setup
SECURITY_POLICY_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "policies.txt")

# Strict check that halts application startup if the Google Gemini API Key is missing
#if not os.getenv("GEMINI_API_KEY"):
  #  raise ValueError("CRITICAL ERROR: 'GEMINI_API_KEY' environment variable is missing. Please set it in your environment or terminal before running.")