import pytest
from pathlib import Path
from pantry.backend import inventory

@pytest.fixture
def database(tmp_path):
    tmp_db = Path(tmp_path) / "pantry.db"
    inv = inventory.DB(tmp_db)
    yield inv
    inv.close()

TEST_ITEM = {
    "gtin":14100096573,
    "name":"Goldfish Made With Whole Grain Cheddar Carton",
    "brand":"Pepperidge Farm",
    "scan_date":"2025-10-02 15:04:12",
    "expiration_date":""
}

def test_db_is_created(database):
    database.cursor.execute("SELECT name FROM sqlite_schema WHERE type='table';")
    result = database.cursor.fetchall()
    assert len(result) > 0

def test_db_insert(database):
    database.insert(TEST_ITEM)
    database.cursor.execute("SELECT * FROM inventory")
    result = database.cursor.fetchall()
    assert len(result) > 0
    assert result[0][0] == TEST_ITEM['gtin']

def test_db_query(database):
    database.insert(TEST_ITEM)
    result = database.query(f"SELECT * FROM inventory WHERE gtin == {TEST_ITEM['gtin']}")
    assert result[0] == TEST_ITEM


def test_db_get(database):
    database.insert(TEST_ITEM)
    result = database.get(TEST_ITEM['gtin'])
    assert result == TEST_ITEM

def test_db_update(database):
    database.insert(TEST_ITEM)
    MODIFIED = TEST_ITEM
    MODIFIED['name'] = "potato"
    database.update(MODIFIED)
    result = database.query(f"SELECT * FROM inventory")
    assert len(result) > 0
    assert result[0] == MODIFIED