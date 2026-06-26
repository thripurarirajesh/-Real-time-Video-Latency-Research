import cv2
import time

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

# Set webcam resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

frame_count = 0
total_latency = 0
start_program = time.time()

print("Press 'Q' to quit.")

while True:
    start_frame = time.perf_counter()

    ret, frame = cap.read()
    if not ret:
        break

    # Simulate processing
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    latency = (time.perf_counter() - start_frame) * 1000

    frame_count += 1
    total_latency += latency
    avg_latency = total_latency / frame_count

    elapsed = time.time() - start_program
    fps = frame_count / elapsed if elapsed > 0 else 0

    cv2.putText(frame, f"Current Latency : {latency:.2f} ms",
                (20, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0,255,0), 2)

    cv2.putText(frame, f"Average Latency : {avg_latency:.2f} ms",
                (20, 60), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255,255,0), 2)

    cv2.putText(frame, f"FPS : {fps:.2f}",
                (20, 90), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0,255,255), 2)

    cv2.putText(frame, "Resolution : 640 x 480",
                (20,120), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255,0,255),2)

    cv2.imshow("Real-Time Video Latency Research", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()