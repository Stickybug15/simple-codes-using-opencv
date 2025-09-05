import cv2

rawVideo = []

cap = cv2.VideoCapture('379.mp4')
success, frame = cap.read()

while success:
    rawVideo.append(frame)
    cv2.imshow('video', frame)
    cv2.waitKey(1)
    success, frame = cap.read()
