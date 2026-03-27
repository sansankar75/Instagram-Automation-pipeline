import yt_dlp
import os

def download(url):
    os.makedirs("storage/raw", exist_ok=True)

    ydl_opts = {
        'outtmpl': 'storage/raw/%(id)s.%(ext)s',
        'format': 'bestvideo[height<=1080]+bestaudio/best',
        'merge_output_format': 'mp4',

        'ffmpeg_location': r'S:\ffmpeg-8.1-full_build\ffmpeg-8.1-full_build\bin',

        'noplaylist': True,
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            title = info.get("title", "").lower()
            duration = info.get("duration", 0)

            if any(word in title for word in ["meme", "funny", "comedy", "joke"]):
                return None

            if duration < 5 or duration > 60:
                return None

            info = ydl.extract_info(url, download=True)

            file_path = ydl.prepare_filename(info)

            if not file_path.endswith(".mp4"):
                file_path = os.path.splitext(file_path)[0] + ".mp4"

            return file_path

    except Exception as e:
        print(f"[DOWNLOAD ERROR] {url} → {e}")
        return None