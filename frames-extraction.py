import subprocess
import os
from datetime import datetime, timedelta

def hms_to_seconds(hms_str):
    """Convert HH:MM:SS to total seconds."""
    t = datetime.strptime(hms_str, "%H:%M:%S")
    return t.hour * 3600 + t.minute * 60 + t.second

def seconds_to_hms(seconds):
    """Convert seconds back to HH:MM:SS.mmm for FFmpeg."""
    return str(timedelta(seconds=seconds))

def extract_frames(video_path, timestamps_hms, output_dir, fps=15, window=0):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    video_name = os.path.splitext(os.path.basename(video_path))[0]

    for hms in timestamps_hms:
        try:
            ts_seconds = hms_to_seconds(hms)
        except ValueError:
            print(f"⛔ Invalid timestamp: {hms}")
            continue

        start_time = max(0, ts_seconds - window)
        duration = 3

        ss = seconds_to_hms(start_time)
        tag = hms.replace(":", "-")

        output_pattern = os.path.join(output_dir, f"{video_name}_{tag}_%04d.jpg")

        command = [
            "ffmpeg",
            "-ss", ss,
            "-i", video_path,
            "-t", str(duration),
            "-vf", f"fps={fps},scale=1920:1080",
            "-qscale:v", "1",
            output_pattern
        ]

        print(f"📍 Extracting: {hms} → {ss} for {duration}s")
        subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print("✅ Frame extraction completed.")

video_file = r""
frames_output = r""

timestamps = [
    '00:31:09',
    '00:44:18',
    '00:48:31',
    '00:49:29',
    '01:00:35',
    '01:00:46',
    '01:16:21',
]

extract_frames(video_file, timestamps, frames_output)