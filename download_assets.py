"""Downloads the trained model and the sample video (links from the original repo's README)."""
import os
import gdown

FILES = {
    "models/best.pt": "1DC2kCygbBWUKheQ_9cFziCsYVSRw6axK",             # ~165 MB
    "input_videos/08fd33_4.mp4": "1t6agoqggZKx6thamUuPAIdN_1zR9v9S_",
}

for path, file_id in FILES.items():
    if os.path.exists(path):
        print(f"already there: {path}")
        continue
    os.makedirs(os.path.dirname(path), exist_ok=True)
    gdown.download(id=file_id, output=path)
    if not os.path.exists(path):
        raise SystemExit(f"Download failed: {path}\nGet it by hand: https://drive.google.com/file/d/{file_id}/view")
print("Done. Now run: python main.py")
