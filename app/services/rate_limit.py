import time
from collections import defaultdict

store = defaultdict(list)

def check_rate_limit(tenant_id: int, limit: int = 10, window: int = 60):
    now = time.time()

    store[tenant_id] = [t for t in store[tenant_id] if now - t < window]

    if len(store[tenant_id]) >= limit:
        return False

    store[tenant_id].append(now)
    return True





# from app.services.redis_client import redis_client
# import logging

# LIMIT = 5
# WINDOW = 60


# def check_rate_limit(tenant_id):
#     try:
#         key = f"rate_limit:tenant:{tenant_id}"

#         # get current count
#         count = redis_client.get(key)

#         if count is None:
#             redis_client.set(key, 1, ex=WINDOW)
#             return True

#         count = int(count)

#         if count >= LIMIT:
#             logging.warning(f"Rate limit exceeded for tenant {tenant_id}")
#             return False

#         redis_client.incr(key)
#         return True

#     except Exception as e:
#         logging.warning(f"Redis error: {e}")
#         return True