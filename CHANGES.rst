Version 0.7.0
-------------

-   Stop registering the fixtures as pytest plugins. To use ``memory_queue``,
    add ``pytest_plugins = ["taraqueue.testing.queue"]`` to a conftest.py.
-   Remove taraqueue.testing.services and the redis_queue, sqs_queue,
    moto_server and queue fixtures.

Version 0.6.4
-------------

-   Default ComposeServer project to the one compose picks.

Version 0.6.3
-------------

-   Add support for Python 3.15.
-   Replace testing.compose with pytest-xdocker.
-   Bump pytest-xdocker to 0.4.0, which starts services with compose up.
-   Remove the taraqueue_compose_files fixture.

Version 0.6.2
-------------

Released 2026-05-22

-   Revert to docker compose run instead of up.

Version 0.6.1
-------------

Released 2026-05-22

-   Fix env file collision.

Version 0.6.0
-------------

Released 2026-05-22

-   Add Amazon SQS queue.

Version 0.5.0
-------------

Released 2026-05-13

-   Fix MemoryQueue to behave like RedisQueue.

Version 0.4.0
-------------

Released 2026-05-07

-   Namespace generic pytest fixtures.

Version 0.3.0
-------------

Released 2026-05-04

-   Rename REDISPASS to REDIS_PASSWORD.

Version 0.2.0
-------------

Released 2026-05-04

-   Split implementations.

Version 0.1.0
-------------

Released 2026-05-01

-   Initial release.
