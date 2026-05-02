import os

import pytest

# força APP_ENV=test antes de qualquer import da aplicação
os.environ["APP_ENV"] = "test"


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"
    