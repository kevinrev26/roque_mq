import os
from dotenv import load_dotenv

# Loading env variables
load_dotenv()

settings = {
    'host' : os.getenv("SERVER_HOST", "main"),
    'port': os.getenv('SERVER_PORT', '443')
}