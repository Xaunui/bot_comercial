from types import SimpleNamespace

import pytest


@pytest.fixture
def message(mocker):
    return SimpleNamespace(
        from_user=SimpleNamespace(id=123, full_name="Wesley"),
        answer=mocker.AsyncMock(),
    )
