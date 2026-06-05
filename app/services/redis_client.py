# import redis
# import os
# from app.config import REDIS_HOST, REDIS_PORT

# redis_client = redis.Redis(
#     host=REDIS_HOST,
#     port=int(REDIS_PORT),
#     decode_responses=True
# )


# from app.config import REDIS_HOST, REDIS_PORT

# redis_client = redis.Redis(
#     host=REDIS_HOST,
#     port=int(REDIS_PORT),
#     decode_responses=True
# )





import redis
import os
from dotenv import load_dotenv

load_dotenv()

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)