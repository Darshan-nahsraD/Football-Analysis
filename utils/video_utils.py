import cv2

class VideoFrames:
    """FIX: behaves like a list of frames, but reads them from disk only when needed.
    Holding all 750 full-HD frames in RAM takes about 5 GB and makes an 8 GB laptop lag."""

    def __init__(self, video_path):
        self.video_path = video_path
        self.cap = cv2.VideoCapture(video_path)
        self.length = sum(1 for _ in iter(self.cap.grab, False))  # count the frames
        self.index = None   # index of the last frame read
        self.frame = None

    def __len__(self):
        return self.length

    def __iter__(self):
        cap = cv2.VideoCapture(self.video_path)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            yield frame
        cap.release()

    def __getitem__(self, i):
        if isinstance(i, slice):
            return [self[j] for j in range(*i.indices(self.length))]
        if not 0 <= i < self.length:
            raise IndexError(i)
        if i == self.index:
            return self.frame
        if self.index is None or i < self.index:   # going backwards: start again
            self.cap = cv2.VideoCapture(self.video_path)
            self.index = -1
        while self.index < i:                      # read forward to frame i
            _, self.frame = self.cap.read()
            self.index += 1
        return self.frame

def read_video(video_path):
    return VideoFrames(video_path)

def save_video(ouput_video_frames,output_video_path):
    # FIX: frames arrive one at a time, and progress is printed
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = None
    count = 0
    for frame in ouput_video_frames:
        if out is None:
            out = cv2.VideoWriter(output_video_path, fourcc, 24, (frame.shape[1], frame.shape[0]))
        out.write(frame)
        count += 1
        if count % 100 == 0:
            print(f"Saved {count} frames")
    if out is not None:
        out.release()
    print(f"Done: {count} frames saved to {output_video_path}")
