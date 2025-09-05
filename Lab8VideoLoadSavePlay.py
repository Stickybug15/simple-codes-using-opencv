import cv2

# Get video properties
cap = cv2.VideoCapture('379.mp4')
fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
size = (width, height)
# Load video frames into list
success, frame = cap.read()
rawVideo = []
while success:
    rawVideo.append(frame)
    success, frame = cap.read()

# Save the video into a different filename and type
outVidFile = cv2.VideoWriter('output.avi',
                             cv2.VideoWriter_fourcc(*'MJPG'),
                             fps, size)
for frame in rawVideo:
    outVidFile.write(frame)
outVidFile.release()

# Playback the video
for frame in rawVideo:
    cv2.imshow('video', frame)
    cv2.waitKey(1)
