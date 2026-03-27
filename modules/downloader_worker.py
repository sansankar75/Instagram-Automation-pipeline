from db import connect
from modules.downloader import download
from utils import file_hash

MAX_RETRIES = 3

def run():
    conn = connect()
    c = conn.cursor()

    c.execute("""
        SELECT id, url, retries 
        FROM videos 
        WHERE status='NEW' AND retries < ?
        LIMIT 3
    """, (MAX_RETRIES,))

    rows = c.fetchall()

    for vid, url, retries in rows:
        try:
            path = download(url)

            # ❗ handle failed download
            if not path:
                raise Exception("Download returned None")

            h = file_hash(path)

            # ❗ deduplication check
            c.execute("SELECT id FROM videos WHERE hash=?", (h,))
            existing = c.fetchone()

            if existing:
                # duplicate → mark and skip
                c.execute("""
                    UPDATE videos 
                    SET status='DUPLICATE'
                    WHERE id=?
                """, (vid,))
                continue

            # ✅ success
            c.execute("""
                UPDATE videos
                SET path=?, hash=?, status='DOWNLOADED', updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            """, (path, h, vid))

        except Exception as e:
            print(f"[DOWNLOAD FAIL] {url} → {e}")

            retries += 1

            if retries >= MAX_RETRIES:
                c.execute("""
                    UPDATE videos 
                    SET status='FAILED', retries=?
                    WHERE id=?
                """, (retries, vid))
            else:
                c.execute("""
                    UPDATE videos 
                    SET retries=?
                    WHERE id=?
                """, (retries, vid))

    conn.commit()
    conn.close()