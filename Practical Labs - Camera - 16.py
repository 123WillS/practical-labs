import cv2
cap = cv2.VideoCapture("output.avi") 
while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break
    cv2.imshow("File Playback", frame)
    cv2.waitKey(30) 
cap.release()
