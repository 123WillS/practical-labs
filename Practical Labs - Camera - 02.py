import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("Status: Camera ready to be used!")
else:
    print("Status: Camera cannot be turned on")
cap.release()