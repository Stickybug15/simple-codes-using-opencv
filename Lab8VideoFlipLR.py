import cv2

# this list will contain video frames
rawVideo = []

# load video frames into list
cap = cv2.VideoCapture('379.mp4')
success, frame = cap.read()

while success:
    # flip the frame -> flipCode: 0-vertical, 1-horizontal
    flipCode = 1
    flipped = cv2.flip(frame, flipCode)
    rawVideo.append(flipped)
    success, frame = cap.read()

# playback the video
for frame in rawVideo:
    cv2.imshow('video', frame)
    cv2.waitKey(1)
