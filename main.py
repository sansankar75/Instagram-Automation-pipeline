import time
from datetime import datetime

from db import init
from config import get_keyword

from modules.scraper import get_video_links, store_links
from modules.downloader_worker import run as download_run
from modules.process_worker import run as process_run
from modules.schedule_generator import generate
from modules.upload_worker import run as upload_run


# -------------------------------
# INIT
# -------------------------------
init()

RUN_DURATION_MINUTES = 40
LOOP_DELAY = 120  # 2 minutes

loops = 1


# -------------------------------
# MAIN EXECUTION (FINITE)
# -------------------------------
for i in range(int(loops)):

    print(f"\n[MAIN] Cycle {i+1}/{int(loops)}")

    # -------------------------------
    # 1. SCRAPE (limited)
    # -------------------------------
    if i % 5 == 0:  # every ~10 minutes
        keyword = get_keyword()
        print(f"[MAIN] Scraping: {keyword}")

        links = get_video_links(keyword)
        store_links(links)

    # -------------------------------
    # 2. PIPELINE
    # -------------------------------
    download_run()
    process_run()

    # -------------------------------
    # 3. SCHEDULER (once per run)
    # -------------------------------
    if i == 0:
        print("[MAIN] Generating schedule")
        generate()

    # -------------------------------
    # 4. UPLOAD (time-based inside worker)
    # -------------------------------
    upload_run()

    time.sleep(LOOP_DELAY)


print("\n[MAIN] Finished daily run")