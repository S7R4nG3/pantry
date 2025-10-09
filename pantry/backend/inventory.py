import sqlite3

class DB:
    def __init__(self, filepath):
        self.conn = sqlite3.connect(filepath)
        self.cursor = self.conn.cursor()

        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            gtin INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            brand TEXT NOT NULL,
            scan_date DATETIME,
            expiration_date DATETIME
        )            
        ''')

    def insert(self, data):
        transform = (data['gtin'], data['name'], data['brand'], data['scan_date'], data['expiration_date'])
        try:
            self.cursor.execute("INSERT INTO inventory (gtin, name, brand, scan_date, expiration_date) VALUES (?, ?, ?, ?, ?)", transform)
            self.conn.commit()
            return {"success": True, "data": data}
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e) or "PRIMARY KEY constraint failed" in str(e):
                return {"success": False, "error": "duplicate_gtin", "message": f"Item with GTIN {data['gtin']} already exists in inventory"}
            else:
                return {"success": False, "error": "integrity_error", "message": str(e)}
        except Exception as e:
            return {"success": False, "error": "unknown_error", "message": str(e)}


    def get(self, gtin):
        self.cursor.execute(f"SELECT * FROM inventory WHERE gtin == {gtin}")
        query = self.cursor.fetchall()
        if len(query) > 0:
            result = query[0]
            return {
                "gtin":            result[0],
                "name":            result[1],
                "brand":           result[2],
                "scan_date":       result[3],
                "expiration_date": result[4]
            }
        else:
            return None
        
    def query(self, param):
        self.cursor.execute(str(param))
        res = self.cursor.fetchall()
        if len(res) > 0:
            transform = []
            for result in res:
                transform.append({
                    "gtin":            result[0],
                    "name":            result[1],
                    "brand":           result[2],
                    "scan_date":       result[3],
                    "expiration_date": result[4]
                })
            return transform
        else:
            return None
        
    def update(self, data):
        transform = (data['gtin'], data['name'], data['brand'], data['scan_date'], data['expiration_date'])
        self.cursor.execute(f"""
            UPDATE inventory
            SET name = '{transform[1]}', brand = '{transform[2]}', scan_date = '{transform[3]}', expiration_date = '{transform[4]}'
            WHERE gtin == {transform[0]};
        """)
        self.conn.commit()

    def delete(self, gtin):
        self.cursor.execute("DELETE FROM inventory WHERE gtin = ?", (gtin,))
        self.conn.commit()
        return {"deleted": gtin, "success": True}

    def close(self):
        self.conn.close()