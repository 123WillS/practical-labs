import cv2
import time
cap = cv2.VideoCapture(0)
for i in range(5):
    ret, frame = cv2.imwrite(f"lapse_{i}.jpg", cap.read()[1])
    print(f"Take picture at {i}")
    time.sleep(2) 
cap.release()
