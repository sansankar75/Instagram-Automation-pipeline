import subprocess
import os

def process(input_path):
    os.makedirs("storage/processed", exist_ok=True)

    filename = os.path.basename(input_path)
    output_path = os.path.join("storage/processed", filename)

    cmd = [
        "ffmpeg",
        "-i", input_path,

        # ✅ maintain aspect ratio + crop to vertical 9:16
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",

        # ✅ video encoding (optimized)
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",

        # ✅ audio encoding
        "-c:a", "aac",
        "-b:a", "128k",

        # overwrite
        "-y",

        output_path
    ]

    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return output_path

    except subprocess.CalledProcessError:
        print(f"[PROCESS ERROR] {input_path}")
        return None