import cv2

cap = cv2.VideoCapture('walking.mp4')

success, frame = cap.read()
while success:
    cv2.imshow('walking.mp4 playback', frame)
    cv2.waitKey(1)
    success, frame = cap.read() 

# Your program should display a window displaying a video of people walking in the streets of venice.
# Similar to what is shown below. Note that the VideoCapture() function initializes the video reader.
# While the cap.read() function gets the next frame from the video.
# Success is a boolean value indicating if there are frames left to read from the video.