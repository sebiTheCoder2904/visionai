import cv2

# Open the camera
cap = cv2.VideoCapture(0)

# Set resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 3840)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 2160)

# Optional: check what the camera actually supports
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
print(f"Camera resolution: {width}x{height}")

# Optional: encode to H.264 while writing
fourcc = cv2.VideoWriter_fourcc(*"H264")
out = cv2.VideoWriter("output.mp4", fourcc, 30, (int(width), int(height)))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Display
    cv2.imshow("Camera", frame)

    # Save to file in H.264
    out.write(frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

