import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from pantry.backend import scanner, inventory

app = FastAPI()
app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,  
        allow_methods=["*"],     
        allow_headers=["*"],     
    )

db_file = os.environ.get("DB_FILEPATH", "./pantry.db")
inv = inventory.DB(db_file)

# 00044000033255 -- double stuf
# 014100096573   -- goldfish

@app.get("/")
async def query_limit(limit: str = "10"):
    """
    Return the top results for your pantry inventory.
    """
    return inv.query(f"""
        SELECT * FROM inventory ORDER BY scan_date DESC LIMIT {limit}
    """)

@app.post("/query/")
async def query(param: str):
    """
    Send a specialized query to the database.
    """
    return inv.query(param)

@app.post("/insert/{upc}")
async def insert(upc: str, expiration_date: str = ""):
    """
    Insert a new item into the database via its UPC.
    """
    item = scanner.lookup(upc)
    if expiration_date != "":
        item['expiration_date'] = datetime.strptime(expiration_date, "%Y-%m-%d")

    result = inv.insert(item)

    if not result.get("success", False):
        if result.get("error") == "duplicate_gtin":
            raise HTTPException(status_code=409, detail=result.get("message"))
        else:
            raise HTTPException(status_code=500, detail=result.get("message", "Unknown error occurred"))

    return result

@app.post("/insert-manual")
async def insert_manual(gtin: str, name: str, brand: str, expiration_date: str = ""):
    """
    Insert a new item into the database manually without UPC lookup.
    """
    item = {
        'gtin': gtin,
        'name': name,
        'brand': brand,
        'scan_date': datetime.now().strftime("%Y-%m-%d"),
        'expiration_date': expiration_date if expiration_date else None
    }

    result = inv.insert(item)

    if not result.get("success", False):
        if result.get("error") == "duplicate_gtin":
            raise HTTPException(status_code=409, detail=result.get("message"))
        else:
            raise HTTPException(status_code=500, detail=result.get("message", "Unknown error occurred"))

    return result


@app.get("/lookup/{upc}")
async def lookup(upc: str):
    """
    Lookup product information based on UPC
    """
    item = scanner.lookup(upc)
    return item

@app.delete("/delete/{gtin}")
async def delete(gtin: str):
    """
    Delete an item from the inventory by GTIN
    """
    return inv.delete(gtin)