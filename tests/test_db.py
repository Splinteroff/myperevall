import pytest
from database.crud import DatabaseManager
from database.models import Pereval
from config.db_config import settings


def test_add_and_get_pereval(db_session):
    db_manager = DatabaseManager(settings)

    test_data = {
        "beauty_title": "пер.",
        "title": "Тестовый перевал",
        "user": {
            "email": "test@example.com",
            "fam": "Тестов",
            "name": "Тест",
            "otc": "Тестович",
            "phone": "+79000000000"
        },
        "coords": {
            "latitude": "45.0000",
            "longitude": "7.0000",
            "height": "1000"
        },
        "level": {
            "winter": "",
            "summer": "1А",
            "autumn": "1А",
            "spring": ""
        }
    }

    pereval_id = db_manager.add_pereval(test_data)
    assert isinstance(pereval_id, int)

    pereval = db_manager.get_pereval_by_id(pereval_id)
    assert pereval is not None
    assert pereval["title"] == "Тестовый перевал"