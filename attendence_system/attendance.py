import sqlite3
from datetime import datetime

def get_last_record(name):
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT status, date, time
        FROM attendance
        WHERE name=?
        ORDER BY rowid DESC LIMIT 1
    """, (name,))

    row = cur.fetchone()
    conn.close()
    return row


def mark_attendance(name):
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            name TEXT,
            date TEXT,
            time TEXT,
            status TEXT
        )
    """)

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time_now = now.strftime("%H:%M:%S")

    last = get_last_record(name)

    if last:
        last_status, last_date, last_time = last
        last_dt = datetime.strptime(
            f"{last_date} {last_time}", "%Y-%m-%d %H:%M:%S"
        )

        # 5 minute lock to prevent duplicates
        if (now - last_dt).seconds < 300:
            conn.close()
            return last_status

        status = "EXIT" if last_status == "ENTRY" else "ENTRY"
    else:
        status = "ENTRY"

    cur.execute(
        "INSERT INTO attendance VALUES (?, ?, ?, ?)",
        (name, date, time_now, status)
    )

    conn.commit()
    conn.close()
    return status
