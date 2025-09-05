import cv2

cap = cv2.VideoCapture('379.mp4')
angle = 45

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    h, w = frame.shape[:2]
    
    # Rotate frame
    M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1.0)
    rotated = cv2.warpAffine(frame, M, (w, h))
    
    # SHOW the rotated video
    cv2.imshow('Rotated Video - Press ESC to quit', rotated)

    # Press 'ESC' to quit
    if cv2.waitKey(25) & 0xFF == 27:  # 27 is the ASCII code for ESC
        break

cap.release()
cv2.destroyAllWindows()