
# test_api.py
import pytest
from httpx import AsyncClient, ASGITransport
import sys
from pathlib import Path

# Добавляем путь к родительской папке
sys.path.append(str(Path(__file__).parent.parent))

from main_3 import app  # Теперь должно работать


@pytest.mark.asyncio
async def test_get_books():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/books")
        assert response.status_code == 200
        data=response.json()
        assert data==[]