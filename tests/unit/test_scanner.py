from datetime import datetime
from pantry.backend import scanner

TEST_UPC = "14100096573"

TEST_ITEM = {
    "gtin":'14100096573',
    "name":"Goldfish Made With Whole Grain Cheddar Carton",
    "brand":"Pepperidge Farm",
    "scan_date":datetime.now().strftime('%Y-%m-%d'),
    "expiration_date":""
}

def test_scanner_lookup():
    this = scanner.lookup(TEST_UPC)
    assert this == TEST_ITEM