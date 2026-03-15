import cv2
import numpy as np
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    small = cv2.resize(frame, (320, 240))
    h_stack = np.hstack((small, small)) # ต่อกนั แนวนอน
    v_stack = np.vstack((h_stack, h_stack)) # ต่อกนั แนวตงั้
    cv2.imshow("Multi-view", v_stack)
    if cv2.waitKey(1) & 0xFF == ord('q'): break
cap.release()
