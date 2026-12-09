from collections.abc import Generator
from fastapi.testclient import TestClient
import pytest

from re_justmail.main import app


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c
