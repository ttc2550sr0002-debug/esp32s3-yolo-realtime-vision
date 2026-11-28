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
## デモ（Demo）

![YOLOv11 Real-Time Detection](./assets/demo_01.jpg)

デモ動画（MP4）: [./assets/demo_video.mp4](./assets/demo_video.mp4)

## 設計判断・トレードオフ（Architecture & Trade-offs）

本システムでは、ESP32-S3（8MB PSRAM）をカメラ配信・HTTP MJPEGストリーミング（Port 81）に特化させ、YOLOv11nによる物体検出とOpenCV描画処理をPC側へオフロードする **Edge-to-PC構成** を採用しました。

- **Edge-to-PC構成を選んだ理由**: マイコン単体での重量級推論を避けつつ、ESP32-S3側のPSRAM活用と安定したMJPEG配信、PC側でのリアルタイム物体検出を両立するためです。
- **低遅延化のための工夫**: PC側では受信スレッドと推論・表示処理を分けるマルチスレッド構成とし、常に最新フレームを取得することで表示遅延を抑えています。
- **トレードオフ**: PC側の計算リソースや同一ネットワーク環境に依存する一方、マイコンのメモリ制約を回避でき、モデル変更や検証サイクルを高速に回せます。

## 今後の改善案（Future Work）

- ONNX Runtime / TensorRT 導入によるPC側推論FPSのさらなる向上
- ESP32-S3単体での軽量推論検証およびエッジ/PC構成の比較評価
- Wi-Fi認証情報やストリームURLの外部設定ファイル化による保守性向上

