import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("readings.db")
rows = conn.execute("SELECT time, temp, hum FROM data").fetchall()
conn.close()

temps = [r[1] for r in rows]
hums = [r[2] for r in rows]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 5))

ax1.plot(temps, color="red")
ax1.set_title("Temperature")
ax1.set_ylabel("Celsius")

ax2.plot(hums, color="blue")
ax2.set_title("Humidity")
ax2.set_ylabel("%")

plt.tight_layout()
plt.savefig("plot.png")
plt.show()
