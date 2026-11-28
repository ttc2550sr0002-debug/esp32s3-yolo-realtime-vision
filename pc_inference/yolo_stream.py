import threading
import time
import urllib.request
import cv2
import numpy as np
from ultralytics import YOLO

STREAM_URL = "http://10.208.2.197:81/stream"
MODEL_NAME = "yolo11n.pt"

latest_frame = None
frame_lock = threading.Lock()
stop_event = threading.Event()


def mjpeg_reader(url: str):
    global latest_frame
    boundary = b"--frame"

    while not stop_event.is_set():
        try:
            req = urllib.request.urlopen(url, timeout=5)
            buf = b""
            while not stop_event.is_set():
                chunk = req.read(4096)
                if not chunk:
                    break
                buf += chunk

                while True:
                    start = buf.find(b"\xff\xd8")
                    if start == -1:
                        if len(buf) > 65536:
                            buf = buf[-4096:]
                        break
                    end = buf.find(b"\xff\xd9", start + 2)
                    if end == -1:
                        buf = buf[start:]
                        break

                    jpg = buf[start : end + 2]
                    buf = buf[end + 2 :]

                    img = cv2.imdecode(np.frombuffer(jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
                    if img is not None:
                        with frame_lock:
                            latest_frame = img
        except Exception as e:
            print(f"Mất kết nối stream, thử lại sau 0.5s: {e}")
            time.sleep(0.5)


model = YOLO(MODEL_NAME)

reader_thread = threading.Thread(target=mjpeg_reader, args=(STREAM_URL,), daemon=True)
reader_thread.start()

window_name = "ESP32-S3 + YOLO"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

print("Đang chạy... Nhấn 'q' để thoát.")
prev_time = time.time()

while True:
    with frame_lock:
        frame = None if latest_frame is None else latest_frame.copy()

    if frame is None:
        time.sleep(0.02)
        continue

    results = model(frame, imgsz=320, conf=0.4, verbose=False)
    annotated_frame = results[0].plot()

    now = time.time()
    fps = 1.0 / max(now - prev_time, 1e-6)
    prev_time = now
    cv2.putText(
        annotated_frame,
        f"FPS: {fps:.1f}",
        (10, 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2,
    )

    cv2.imshow(window_name, annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

stop_event.set()
cv2.destroyAllWindows()