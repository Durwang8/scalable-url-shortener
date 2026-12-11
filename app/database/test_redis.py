from app.database.redis import redis_client

print(redis_client.ping())
redis_client.set("test", "Redis is working")

result = redis_client.get("test")

print(result)