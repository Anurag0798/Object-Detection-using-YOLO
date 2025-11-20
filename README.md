# Object Detection using YOLO

A simple real-time object detection project using the YOLOv8 (You Only Look Once) model and OpenCV in Python. This project demonstrates how to run live object detection from a webcam feed with optional sound alerts and image capture when people are detected.

## Features

- **Real-time Webcam Detection**: Processes frames from your webcam and draws bounding boxes on detected objects.
- **YOLOv8 Model**: Utilizes Ultralytics’ YOLOv8 pre-trained weights for accurate and fast object detection.
- **Automatic Alerts for Persons**: When a person is detected, saves an image of the frame and plays a beep sound for notification.
- **Simple, Minimal Code**: One-file demo for quick setup and understanding.
- **Easy Customization**: Modify detection logic, confidence thresholds, or alert behavior as needed.

## Requirements

- Python 3.7+
- OpenCV (`opencv-python`)
- Ultralytics YOLO (`ultralytics`)
- (Windows only for `winsound`, for beep notification)

Install dependencies with:

```bash
pip install opencv-python ultralytics
```

> Note: Beep alert uses `winsound.Beep()` which is Windows-only. On other platforms, remove this line or replace with your preferred notification method.

## Getting Started

1. **Clone the repo:**
    ```bash
    git clone https://github.com/Anurag0798/Object-Detection-using-YOLO.git

    cd Object-Detection-using-YOLO
    ```

2. **Install dependencies:**
    ```bash
    pip install opencv-python ultralytics
    ```

3. **Connect your webcam.**

4. **Run the main script:**
    ```bash
    python live_cam_feed.py
    ```

5. **Usage:**
    - A window will open showing your webcam feed with detected objects outlined.
    - When a person (`class 0`) is detected, the frame will be saved as `person.jpg` and a beep sound will play (Windows).
    - Press `q` at any time to quit.

## How It Works

- The script initializes a video capture object with OpenCV.
- Loads the YOLOv8 model from Ultralytics (`yolov8n.pt`).
- For each frame from the webcam:
    - Runs YOLO prediction on the frame.
    - Draws bounding boxes and class labels.
    - If a person is detected, saves the frame as `person.jpg` and plays a beep.
    - Shows the annotated detection output in a window.
- Ends cleanly when you press `q`.

## Customization

- **Change Camera Index:**  
  Edit `cv2.VideoCapture(1)` in `live_cam_feed.py` to the correct index for your system (often `0` for most computers).
- **Change Model or Classes:**  
  Use different YOLO weights by changing the model path, or fine-tune for custom classes (see Ultralytics docs).
- **Change Confidence Threshold:**  
  Adjust `conf=.5` in `model.predict()` to tune for more or fewer detections.
- **Non-Windows Systems:**  
  Remove or replace `winsound.Beep()` with your OS’s preferred notification system.

## References

- [Ultralytics YOLO Documentation](https://docs.ultralytics.com/)
- [OpenCV Documentation](https://opencv.org/)
- [YOLO: Real-Time Object Detection](https://pjreddie.com/darknet/yolo/)

## License

This project is provided for learning and demonstration purposes.  
LICENSE file is attached for usage restrictions or permissions.

## Acknowledgements

- Thanks to Ultralytics for the YOLO implementation and pre-trained weights.
- OpenCV for real-time vision processing support.