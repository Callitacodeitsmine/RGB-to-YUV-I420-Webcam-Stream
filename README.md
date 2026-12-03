# RGB-to-YUV I420 Webcam Stream

A Python script using **OpenCV** that captures real-time video from a webcam or video file, converts each frame to RGB and then into **YUV 4:2:0 (`I420`)** (`cv2.COLOR_RGB2YUV_I420`), and displays the resulting buffer in a window until exited.

## Features
- **YUV 4:2:0 (`I420`) Conversion:** Converts RGB frames into planar YUV 4:2:0 (`I420`) format via `cv2.cvtColor(..., cv2.COLOR_RGB2YUV_I420)`.
- **Configurable Video Source:** Supports a camera index (`0` by default) or a video file path via `VIDEO_SOURCE`.
- **Safe Cleanup:** Checks stream readiness and frame reads, and releases the camera and OpenCV windows when pressing `e` or reaching the end of a file.

## Result
<div align="center">
<img src="Result/input.jpg" width="200">
<img src="Result/input_u.png" width="200">
<img src="Result/input_v.png" width="200">
<img src="Result/input_y.png" width="200">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
