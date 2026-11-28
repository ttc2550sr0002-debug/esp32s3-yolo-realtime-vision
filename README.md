# ESP32-S3 x YOLOv11 Real-Time Edge-to-PC Object Detection

Freenove ESP32-S3 WROOM カメラモジュールから MJPEG ストリーミングを配信し、PC 側で YOLOv11 によるリアルタイム物体検出を行うシステムです。

## 構成 (Architecture)
- **MCU**: Freenove ESP32-S3 WROOM (OPI PSRAM 8MB, Flash 8MB) + DC-03 Camera (QVGA 320x240)
- **Firmware**: Arduino IDE (RGB565 -> frame2jpg on PSRAM -> HTTP MJPEG stream)
- **PC Inference**: Python / Ultralytics YOLOv11n / OpenCV / Multi-threading (latest frame buffer, WINDOW_FULLSCREEN)

## 使い方 (How to Run)
1. firmware/esp32s3_mjpeg_stream/ のスケッチを書き込み、シリアルモニタでストリーム URL を確認（Wi-Fi 認証情報は環境に合わせて変更）。
2. pc_inference/yolo_stream.py の STREAM_URL を更新して実行:
```bash
cd pc_inference
pip install -r requirements.txt
python yolo_stream.py
```
