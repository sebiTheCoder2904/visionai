import cv2
from ultralytics import YOLO

# Load a small, fast YOLOv8 model
model = YOLO("yolov8n.pt")  # yolov8n is tiny and good for real-time

# Open 4K MJPG webcam
cap = cv2.VideoCapture("/dev/video0", cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 3840)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 2160)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # Run YOLOv8 on the frame
    results = model(frame, verbose=False)

    # Print detected object names
    for r in results:
        for c in r.boxes.cls:
            name = model.names[int(c)]
            print("I see:", name)

    # Draw bounding boxes on the frame
    annotated_frame = results[0].plot()

    # Show video
    cv2.imshow("Robot Vision 4K MJPG", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

