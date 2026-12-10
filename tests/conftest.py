"""Test fixtures."""

import pytest
from moto.server import ThreadedMotoServer
from pytest_xdocker.compose import ComposeServer, find_compose_files
from redis import StrictRedis
from yarl import URL

from taraqueue import Queue

pytest_plugins = ["taraqueue.testing.fixtures"]


@pytest.fixture(scope="session")
def env_vars():
    """Environment variables for the services."""
    return {
        "REDIS_PASSWORD": "test",
    }


@pytest.fixture(scope="session")
def env_file(env_vars, request):
    """Environment file containing `env_vars`.

    Cached for troubleshooting purposes.
    """
    env_file = request.config.cache.makedir("taraqueue") / "env"
    with env_file.open("w") as f:
        for k, v in env_vars.items():
            f.write(f"{k}={v}\n")

    return env_file


@pytest.fixture(scope="session")
def redis_service(process, env_file, request):
    """Redis service fixture."""
    server = ComposeServer(
        pattern="Ready to accept connections tcp",
        env_file=env_file,
        compose_files=find_compose_files(request.config.rootdir),
        process=process,
    )
    with server.run("redis") as service:
        yield service


@pytest.fixture(scope="session")
def redis_client(redis_service, env_vars):
    """Redis client to the service fixture."""
    return StrictRedis(
        host=redis_service.ip,
        port=6379,
        decode_responses=True,
        db=0,
        password=env_vars["REDIS_PASSWORD"],
    )


@pytest.fixture
def redis_queue(redis_service, env_vars):
    """Redis queue fixture."""
    url = URL.build(
        scheme="redis",
        host=redis_service.ip,
        port=6379,
        password=env_vars["REDIS_PASSWORD"],
    )
    return Queue.from_url(url)


@pytest.fixture(scope="session")
def moto_server():
    """Moto server for AWS service mocking, on a free port."""
    server = ThreadedMotoServer(ip_address="127.0.0.1", port=0, verbose=False)
    server.start()
    yield server.get_host_and_port()[1]
    server.stop()


@pytest.fixture
def sqs_queue(moto_server):
    """SQS queue fixture backed by moto server."""
    url = URL.build(
        scheme="sqs",
        host="127.0.0.1",
        port=moto_server,
        user="testing",
        password="testing",
    )
    return Queue.from_url(url)


@pytest.fixture(
    params=[
        "memory_queue",
        "redis_queue",
        "sqs_queue",
    ],
)
def queue(request):
    """Queue fixture."""
    return request.getfixturevalue(request.param)
