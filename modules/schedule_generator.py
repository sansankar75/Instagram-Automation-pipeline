import random
from datetime import datetime, timedelta
from db import connect
from config import DAILY_UPLOAD_LIMIT, MIN_GAP_MINUTES

def generate():
    conn = connect()
    c = conn.cursor()

    # pick top processed videos not yet scheduled
    c.execute("""
        SELECT id FROM videos
        WHERE status='PROCESSED'
        LIMIT ?
    """, (DAILY_UPLOAD_LIMIT,))

    videos = c.fetchall()

    if not videos:
        conn.close()
        return

    base = datetime.now().replace(hour=8, minute=0, second=0)

    times = []
    for i in range(len(videos)):
        t = base + timedelta(hours=random.randint(0, 12))
        times.append(t)

    times.sort()

    # enforce gap
    for i in range(1, len(times)):
        if (times[i] - times[i-1]).seconds < MIN_GAP_MINUTES * 60:
            times[i] = times[i-1] + timedelta(minutes=MIN_GAP_MINUTES)

    for (vid,), t in zip(videos, times):
        c.execute("""
            INSERT INTO schedule(video_id, scheduled_time, status)
            VALUES (?, ?, 'PENDING')
        """, (vid, t))

    conn.commit()
    conn.close()