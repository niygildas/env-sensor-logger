import sqlite3
import random
import time
from datetime import datetime

conn = sqlite3.connect("readings.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT,
        temp REAL,
        hum REAL
    )
""")
conn.commit()

print("running... press ctrl+c to stop")

try:
    while True:
        t = round(random.uniform(18.0, 34.0), 1)
        h = round(random.uniform(35.0, 85.0), 1)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn.execute("INSERT INTO data (time, temp, hum) VALUES (?, ?, ?)", (now, t, h))
        conn.commit()

        print(f"{now}  temp:{t}  hum:{h}")
        time.sleep(2)

except KeyboardInterrupt:
    print("stopped")
    conn.close()
