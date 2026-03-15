import cv2
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    cv2.imshow("Press S to Save", frame)
    key = cv2.waitKey(1)
    if key == ord('s'):
        cv2.imwrite("manual_shot.png", frame)
        print("Image saved!")
    elif key == ord('q'): break
cap.release()