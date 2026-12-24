"""Integration tests for the Redis service."""

from taraqueue.redis import RedisQueue


def test_redis_service(redis_client):
    """The Redis service should return true on PING."""
    assert redis_client.ping()


def test_redis_from_url_defaults_to_localhost():
    """A redis URL without a host or port connects to localhost:6379."""
    queue = RedisQueue.from_url("redis://")

    kwargs = queue.client.connection_pool.connection_kwargs
    assert (kwargs["host"], kwargs["port"]) == ("localhost", 6379)
