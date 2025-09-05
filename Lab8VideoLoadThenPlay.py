import cv2

#list that will contain video frames
rawVideo = []

#load video frames into list
cap = cv2.VideoCapture('379.mp4')
success, frame = cap.read()
while success:
    rawVideo.append(frame)
    success, frame = cap.read()

#playback the video
for frame in rawVideo:
    cv2.imshow('video', frame)
    cv2.waitKey(0)