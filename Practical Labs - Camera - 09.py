import cv2
cap = cv2.VideoCapture(0)
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))
for _ in range(100):
    ret, frame = cap.read()
    out.write(frame)
out.release()
cap.release()