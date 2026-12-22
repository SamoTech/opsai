import os

import pytest_asyncio


@pytest_asyncio.fixture(autouse=True)
async def ci_database():
    if os.getenv("GITHUB_ACTIONS") != "true":
        yield
        return

    from app.core.database import create_tables, engine

    if engine.url.database != "opsai_test" or engine.url.host != "localhost":
        raise RuntimeError("Expected the local CI database")
    try:
        await create_tables()
        yield
    finally:
        # Each async test owns a separate event loop.
        await engine.dispose()
