import cv2
cap = cv2.VideoCapture(0)
ret, frame = cap.read()
cv2.imwrite("my_capture.jpg", frame)
print("File my_capture.jpg saved successfully")
cap.release()