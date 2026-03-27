from instagrapi import Client
import time, random, os
from config import USERNAME, PASSWORD

SESSION_FILE = "session.json"

cl = Client()


def get_client():
    # reuse session if exists
    if os.path.exists(SESSION_FILE):
        cl.load_settings(SESSION_FILE)
        try:
            cl.login(USERNAME, PASSWORD)
            return cl
        except:
            pass

    # fresh login (only if needed)
    cl.login(USERNAME, PASSWORD)
    cl.dump_settings(SESSION_FILE)
    return cl


def upload(video_path, caption):
    client = get_client()

    time.sleep(random.uniform(10, 30))

    client.clip_upload(video_path, caption)

    time.sleep(random.uniform(60, 120))