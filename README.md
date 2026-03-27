Here is a **clean, professional, execution-focused README** for your project.

---

# 📦 Instagram Automation Pipeline

A local automation system to **scrape, download, process, schedule, and upload short-form videos** (Reels) from Pinterest to Instagram.

---

# 🚀 Features

* 🔍 Scrapes video content from Pinterest using keywords
* 🎯 Filters low-quality / irrelevant content
* ⬇️ Downloads high-quality videos (yt-dlp + FFmpeg)
* 🎬 Converts videos to **Reels format (9:16)**
* 🧠 Generates captions using local AI (Ollama)
* 📅 Schedules uploads across the day
* 📤 Uploads videos to Instagram automatically
* 🔁 Avoids duplicate content using hashing

---

# 🏗️ Project Structure

```text
project/
│
├── main.py                  # Entry point (manual runner)
├── config.py                # Keywords + config
├── db.py                    # SQLite DB setup
│
├── modules/
│   ├── scraper.py           # Pinterest scraping
│   ├── downloader.py        # yt-dlp download logic
│   ├── downloader_worker.py
│   ├── processor.py         # FFmpeg processing
│   ├── process_worker.py
│   ├── schedule_generator.py
│   ├── uploader.py          # Instagram upload
│   ├── upload_worker.py
│
├── storage/
│   ├── raw/                 # downloaded videos
│   ├── processed/           # final reels
│
└── utils.py                 # helper functions
```

---

# ⚙️ Requirements

## 1. Python

* Python 3.10+

---

## 2. Install Dependencies

```bash
pip install yt-dlp playwright instagrapi opencv-python requests
```

---

## 3. Install Playwright Browser

```bash
playwright install
```

---

## 4. Install FFmpeg (MANDATORY)

Download from:
[https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/)

Add to PATH:

```text
...\ffmpeg\bin
```

Verify:

```bash
ffmpeg -version
```

---

## 5. Setup Environment Variables

```bash
setx IG_USERNAME "your_username"
setx IG_PASSWORD "your_password"
```

Restart terminal after this.

---

## 6. (Optional) Install Ollama

Used for caption generation:

[https://ollama.com/](https://ollama.com/)

Run:

```bash
ollama run llama3
```

---

# ▶️ How to Run

```bash
python main.py
```

---

## 🧠 Execution Flow

```text
1. Scrape Pinterest
2. Store links in DB
3. Download videos
4. Process to Reels format
5. Generate captions
6. Schedule uploads
7. Upload (only if time reached)
```

---

# 📅 Usage Model (IMPORTANT)

This is **manual daily automation**, not 24/7.

### Daily Routine:

```text
1. Run script
2. Let it run ~30–40 minutes
3. Stop
```

---

# ⚠️ Important Rules

## 🔐 Security

* Never hardcode credentials
* Always use environment variables

---

## 🚫 Instagram Safety

* Do NOT upload too frequently
* Keep delays between uploads
* Use scheduling (already implemented)

---

## 🎯 Content Quality

* Keywords control quality
* Filtering removes memes/garbage
* Processing ensures proper format

---

# 📊 Configuration

Edit in `config.py`:

```python
DAILY_UPLOAD_LIMIT = 2
MIN_GAP_MINUTES = 45
```

---

# 🧱 Pipeline Design

```text
SCRAPER → DATABASE → DOWNLOADER → PROCESSOR → SCHEDULER → UPLOADER
```

---

# ❗ Known Limitations

* Pinterest scraping may fail occasionally
* Instagram may trigger login challenges
* Some videos may fail to download
* Content filtering is basic (can be improved)

---

# 🔥 Future Improvements

* AI-based video quality scoring
* Auto caption optimization
* Multi-account support
* Cloud deployment (24/7 automation)
* Advanced anti-detection system

---

# ⚡ Final Note

This system is:

```text
Controlled automation → not full autonomy
```

You are responsible for:

* Running it daily
* Monitoring uploads
* Maintaining account safety

---

# 📌 Status

```text
✔ Scraping: Stable
✔ Downloading: Stable
✔ Processing: Optimized
✔ Uploading: Functional (with precautions)
```

---

If you want next upgrade:

**Build intelligent filtering + safer upload behavior**
→ that’s where real performance comes from.
