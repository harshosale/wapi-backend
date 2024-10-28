from Helper.env import envVars
import redis

cache = redis.Redis(
    connection_pool=redis.ConnectionPool(
        host=envVars.CACHE_HOST, port=envVars.CACHE_PORT, db=0
    )
)


def put_data(key, value):
    cache.set(key, value)


def get_data(key):
    return cache.get(key)
