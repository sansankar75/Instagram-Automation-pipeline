# modules/process_worker.py

from db import connect
from modules.processor import process
from modules.features import extract
from modules.scorer import score

def run():
    conn = connect()
    c = conn.cursor()

    c.execute("SELECT id, path FROM videos WHERE status='DOWNLOADED' LIMIT 3")
    rows = c.fetchall()

    for vid, path in rows:
        try:
            new_path = process(path)
            f = extract(new_path)
            s = score(f)

            c.execute("""
                UPDATE videos
                SET path=?, score=?, status='PROCESSED'
                WHERE id=?
            """, (new_path, s, vid))

        except:
            c.execute("""
                UPDATE videos SET retries=retries+1 WHERE id=?
            """, (vid,))

    conn.commit()
    conn.close()