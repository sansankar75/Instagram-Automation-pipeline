from playwright.sync_api import sync_playwright
import time
from db import connect


# -------------------------------
# SAFE NAVIGATION (RETRY LOGIC)
# -------------------------------
def safe_goto(page, url):
    for attempt in range(3):
        try:
            page.goto(
                url,
                timeout=60000,
                wait_until="domcontentloaded"
            )
            return True
        except Exception as e:
            print(f"[SCRAPER RETRY] {attempt+1} → {e}")
            time.sleep(2)
    return False


# -------------------------------
# STEP 1: SCRAPE VIDEO LINKS ONLY
# -------------------------------
def get_video_links(query, scroll_count=6):
    links = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        # ✅ reduce bot detection
        page.set_extra_http_headers({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
        })

        url = f"https://www.pinterest.com/search/pins/?q={query}"

        if not safe_goto(page, url):
            browser.close()
            return []

        time.sleep(3)

        # -------------------------------
        # SCROLL (LOAD CONTENT)
        # -------------------------------
        for _ in range(scroll_count):
            page.mouse.wheel(0, 4000)
            time.sleep(2)

        # -------------------------------
        # FILTER: ONLY VIDEO PINS
        # -------------------------------
        pins = page.query_selector_all("div[data-test-id='pin']")

        for pin in pins:
            try:
                # detect video element inside pin
                video = pin.query_selector("video")

                if video:
                    link_el = pin.query_selector("a")
                    href = link_el.get_attribute("href") if link_el else None

                    if href and "/pin/" in href:
                        full_url = "https://www.pinterest.com" + href
                        links.add(full_url)

            except:
                continue

        browser.close()

    return list(links)


# -------------------------------
# STEP 2: STORE LINKS IN DATABASE
# -------------------------------
def store_links(links):
    conn = connect()
    c = conn.cursor()

    inserted = 0

    for url in links:
        try:
            c.execute("""
                INSERT INTO videos(url, status)
                VALUES (?, 'NEW')
            """, (url,))
            inserted += 1
        except:
            continue

    conn.commit()
    conn.close()

    print(f"[SCRAPER] Stored {inserted} new links")


# -------------------------------
# STEP 3: MAIN SCRAPER FUNCTION
# -------------------------------
def run_scraper(keyword):
    print(f"[SCRAPER] Searching for: {keyword}")

    links = get_video_links(keyword)

    print(f"[SCRAPER] Found {len(links)} VIDEO links")

    store_links(links)