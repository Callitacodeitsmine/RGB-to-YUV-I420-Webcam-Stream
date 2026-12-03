from typing import Union
import cv2


def run_rgb_to_yuv_i420_stream(
    video_source: Union[int, str] = 0,
    window_name: str = "Frame (RGB to YUV I420)",
) -> None:
    """Capture video from a webcam or file, convert RGB frames to YUV I420, and display them."""
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video source '{video_source}'. "
            "Set 'VIDEO_SOURCE' to a valid webcam index (e.g., 0, 1) or video file path (e.g., 'your_video.mp4')."
        )

    print(f"Streaming '{video_source}' in YUV I420 mode. Press 'e' in the video window to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("End of stream or unable to read frame. Exiting.")
                break

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            yuv_i420_frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2YUV_I420)
            cv2.imshow(window_name, yuv_i420_frame)

            if (cv2.waitKey(1) & 0xFF) == ord("e"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Replace 0 with another camera index (e.g., 1) or a video file path (e.g., "your_video.mp4").
    VIDEO_SOURCE = 0
    run_rgb_to_yuv_i420_stream(video_source=VIDEO_SOURCE, window_name="Frame (RGB to YUV I420)")
