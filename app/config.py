from dotenv import load_dotenv
import os

load_dotenv()

# Security
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

# LLM APIs
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Redis
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = os.getenv("REDIS_PORT", "6379")





# from dotenv import load_dotenv
# import os

# load_dotenv()

# SECRET_KEY = os.getenv("SECRET_KEY")
# ALGORITHM = "HS256"

# load_dotenv()

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# REDIS_HOST = os.getenv("REDIS_HOST")
# REDIS_PORT = os.getenv("REDIS_PORT")