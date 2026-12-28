# Football Analysis

Detects and tracks players, referees and the ball in a match video, then works out teams, ball control, speed and distance.

> Built by following the [Code In a Jiffy tutorial](https://www.youtube.com/watch?v=neBZ6huolkg). Original code: [abdullahtarek/football_analysis](https://github.com/abdullahtarek/football_analysis).

![Screenshot](output_videos/screenshot.png)

## 1. Setup (Python 3.10+)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python download_assets.py   # best.pt -> models/, 08fd33_4.mp4 -> input_videos/
python main.py              # writes output_videos/output_video.avi
```

Open the `.avi` in VLC (QuickTime does not support it).

## 2. Pipeline

| Step | Folder | Technique | Video chapter |
|---|---|---|---|
| Detect + track | `trackers/` | YOLO + ByteTrack | 1:19 |
| Assign teams | `team_assigner/` | KMeans on shirt pixels | 1:55:30 |
| Fill in missing ball | `trackers/` | Pandas interpolation | 2:32:00 |
| Ball possession | `player_ball_assigner/` | Nearest foot to the ball (max 70 px) | after 2:32:00 |
| Camera movement | `camera_movement_estimator/` | Lucas-Kanade optical flow | 3:06:25 |
| Pixels to metres | `view_transformer/` | Perspective transform | 3:41:50 |
| Speed + distance | `speed_and_distance_estimator/` | Distance / time over 5 frames | 4:05:40 |

## 3. Stubs (saved results)

`stubs/*.pkl` hold the original author's saved tracking and camera results for the sample video, so `main.py` skips the slow YOLO step.

- To run the model yourself, set `read_from_stub=False` in both places in `main.py`.
- **Using another video:** do the same, change the video path, and update `pixel_vertices` in `view_transformer.py`. Also remove the `player_id ==91` line in `team_assigner.py`, a manual correction for the sample video.

## 4. Changes from the original

Each code change is marked `# FIX`:

- Frames are read, drawn and saved one at a time instead of holding the whole video in RAM.
- Missing ball positions use NaN, for new pandas versions.
- No crash when nobody has the ball in frame 0, when the camera view has no trackable corners, or on a leftover last frame.
- `requirements.txt` pins `supervision` below 0.28, because newer versions removed `ByteTrack`.

## 5. Training

`training/football_training_yolo_v5.ipynb` trains the detector (use Colab with a GPU and your own Roboflow API key).
