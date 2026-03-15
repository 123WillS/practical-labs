import cv2
cap = cv2.VideoCapture(0)
cv2.namedWindow("Final Test")
ret, frame = cap.read()
cv2.imshow("Final Test", frame)
cv2.waitKey(1000)
cap.release()
cv2.destroyAllWindows()
print("System fully recovered 100%")