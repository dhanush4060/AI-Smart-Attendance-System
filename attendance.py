from datetime import datetime
from database import connect_db

def mark_attendance(name):

    conn = connect_db()
    cursor = conn.cursor()

    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    query = """
    INSERT INTO attendance(name,date,time)
    VALUES(%s,%s,%s)
    """

    values = (name, date, time)

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

    print(f"{name} Attendance Marked")