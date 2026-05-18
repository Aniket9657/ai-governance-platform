"""Redis-backed rate limiter middleware."""

from fastapi import HTTPException, Request, status


class RateLimiter:
    """Token-bucket rate limiter backed by Redis."""

    def __init__(self, redis_url: str, requests_per_minute: int = 60) -> None:
        self.redis_url = redis_url
        self.requests_per_minute = requests_per_minute
        self._redis = None

    async def _get_redis(self):  # noqa: ANN202
        if self._redis is None:
            import redis.asyncio as aioredis
            self._redis = aioredis.from_url(self.redis_url, decode_responses=True)
        return self._redis

    async def check_rate_limit(self, request: Request) -> None:
        client_ip = request.client.host if request.client else "unknown"
        key = f"rate_limit:{client_ip}"

        try:
            r = await self._get_redis()
            current = await r.get(key)

            if current is not None and int(current) >= self.requests_per_minute:
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Rate limit exceeded. Please try again later.",
                )

            pipe = r.pipeline()
            pipe.incr(key)
            pipe.expire(key, 60)
            await pipe.execute()
        except HTTPException:
            raise
        except Exception:
            pass
