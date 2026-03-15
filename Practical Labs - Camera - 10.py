import cv2
import time
cap = cv2.VideoCapture(0)
start_time = time.time()
counter = 0
while counter < 50:
    ret, frame = cap.read()
    counter += 1
end_time = time.time()
print(f"Average speed: {counter / (end_time - start_time):.2f} FPS")
cap.release()