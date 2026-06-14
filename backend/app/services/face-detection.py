import mediapipe as mp
import cv2 as cv
import time
import os

model_path = os.path.join(os.path.dirname(__file__), r'..\..\model\face_detector_model.tflite')

BaseOptions = mp.tasks.BaseOptions
FaceDetector = mp.tasks.vision.FaceDetector
FaceDetectorOptions = mp.tasks.vision.FaceDetectorOptions
FaceDetectorResult = mp.tasks.vision.FaceDetectorResult
VisionRunningMode = mp.tasks.vision.RunningMode

latest_detections = []

def print_results(result, _output_image, _timestamp_ms):
    global latest_detections
    latest_detections = result.detections if result.detections else []

options = FaceDetectorOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=print_results
)

with FaceDetector.create_from_options(options) as detector:
    cam = cv.VideoCapture(0)

    if not cam.isOpened():
        print("Error: Couldn't access the camera")
        exit()

    while True:
        ret, frame = cam.read()

        if not ret:
            print("Error: Can't receive frame. Exiting...")
            break

        frame = cv.flip(frame, 1)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        frame_timestamp_ms = int(time.time() * 1000)
        detector.detect_async(mp_image, frame_timestamp_ms)

        for detection in latest_detections:
            bbox = detection.bounding_box
            cv.rectangle(
                frame,
                (bbox.origin_x, bbox.origin_y),
                (bbox.origin_x + bbox.width, bbox.origin_y + bbox.height),
                (0, 255, 0),
                2
            )

        cv.imshow('Live Camera Feed', frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            print("Exiting...")
            break

    cam.release()
    cv.destroyAllWindows()
