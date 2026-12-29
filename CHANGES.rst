Version 1.0.0
-------------

-   Declare the API stable, so only major releases break it.

Version 0.7.3
-------------

-   Ship type hints with a py.typed marker.

Version 0.7.2
-------------

-   Type check with mypy.
-   Default redis URLs without a host or port to localhost:6379.

Version 0.7.1
-------------

-   Register memory_queue as a pytest plugin.

Version 0.7.0
-------------

-   Stop registering fixtures as pytest plugins.
-   Remove all fixtures except memory_queue.
-   Rename taraqueue.testing.queue to taraqueue.testing.fixtures.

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
