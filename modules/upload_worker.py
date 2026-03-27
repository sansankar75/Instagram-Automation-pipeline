# modules/upload_worker.py

from db import connect
from modules.uploader import upload
from modules.captioner import generate
import time

def run():
    conn = connect()
    c = conn.cursor()

    c.execute("""
        SELECT s.id, v.id, v.path
        FROM schedule s
        JOIN videos v ON s.video_id = v.id
        WHERE s.status='PENDING'
        AND s.scheduled_time <= CURRENT_TIMESTAMP
        LIMIT 1
    """)

    row = c.fetchone()

    if row:
        sid, vid, path = row

        try:
            caption = generate("motivation")
            upload(path, caption)

            c.execute("UPDATE schedule SET status='DONE' WHERE id=?", (sid,))
            c.execute("UPDATE videos SET status='UPLOADED' WHERE id=?", (vid,))

        except:
            c.execute("UPDATE videos SET retries=retries+1 WHERE id=?", (vid,))

        conn.commit()

    conn.close()