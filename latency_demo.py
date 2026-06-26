import cv2
import time

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access the webcam.")
    exit()

print("Press 'q' to quit.")

while True:
    start_time = time.perf_counter()

    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame.")
        break

    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    latency = (time.perf_counter() - start_time) * 1000

    cv2.putText(
        frame,
        f"Latency: {latency:.2f} ms",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Real-Time Video Latency Demo", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()