import cv2
cap = cv2.VideoCapture(0)
ret, frame = cap.read()
small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
cv2.imshow("Small View", small_frame)
cv2.waitKey(0)
cap.release()