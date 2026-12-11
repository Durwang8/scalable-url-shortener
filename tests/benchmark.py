
import time
import statistics

from sqlalchemy import text
from app.database.connection import engine
from app.database.redis import redis_client

ITERATIONS = 10000
WARMUP = 100
TRIALS = 5
SHORT_CODE = "4"

def benchmark_postgres():
    times = []

    with engine.connect() as connection:
        # Warm-up
        for _ in range(WARMUP):
            connection.execute(
                text("SELECT original_url FROM urls WHERE short_code = :code"),
                {"code": SHORT_CODE}
            ).fetchone()

        # Measurements
        for _ in range(TRIALS):
            start = time.perf_counter()

            for _ in range(ITERATIONS):
                connection.execute(
                    text("SELECT original_url FROM urls WHERE short_code = :code"),
                    {"code": SHORT_CODE}
                ).fetchone()

            elapsed = time.perf_counter() - start
            times.append(elapsed / ITERATIONS * 1000)

    return times


def benchmark_redis():
    times = []

    # Warm-up
    for _ in range(WARMUP):
        redis_client.get(f"url:{SHORT_CODE}")

    # Measurements
    for _ in range(TRIALS):
        start = time.perf_counter()

        for _ in range(ITERATIONS):
            redis_client.get(f"url:{SHORT_CODE}")

        elapsed = time.perf_counter() - start
        times.append(elapsed / ITERATIONS * 1000)

    return times


pg_results = benchmark_postgres()
redis_results = benchmark_redis()

print("\nPostgreSQL results (ms):", pg_results)
print("Redis results (ms):", redis_results)

print("\nPostgreSQL average:", round(statistics.mean(pg_results), 4), "ms")
print("Redis average:", round(statistics.mean(redis_results), 4), "ms")

print("PostgreSQL median:", round(statistics.median(pg_results), 4), "ms")
print("Redis median:", round(statistics.median(redis_results), 4), "ms")
