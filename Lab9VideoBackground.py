# import cv2, statistics, numpy

# #initialize  video capture 
# cap = cv2.VideoCapture('379.mp4')

# # videp propeerties
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# #gray video placeholder
# grayVid = []

# #get a frame

# success, frame = cap.read()

# while success:
#     #convert to gray
#     frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#     #add video to placeholder
#     grayVid.append(frame)
#     #show the image (play)
#     cv2.imshow("", frame)
#     cv2.waitKey(1)
#     #get another image
#     success, frame = cap.read()

#     #create a placeholder for the background image
#     bgImage = 100 * numpy.ones(shape = [height, width], dtype=numpy.uint8)

#     #for each pixel in the video
#     for x in range(height):
#         for y in range(width):
#             #each pixel location will have an array of values
#             pixelVal = []
#             for frame in grayVid[:101]:
#                 pixVals = frame[x][y]
#                 pixelVal.append(pixVals)

#             #get the median
#             median = statistics.median(pixelVal)
#             #use the median to generate new image
#             bgImage[x][y] = median

# cv2.imshow("Background", bgImage)
# cv2.waitKey(0)

import cv2, statistics, numpy


# Initialize video capture
cap = cv2.VideoCapture("379.mp4")

# Get video properties
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

# Placeholder for grayscale frames
grayVid = []

# Read the first frame
success, frame = cap.read()

while success:
    # Convert frame to grayscale
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Store the grayscale frame
    grayVid.append(frame)
    # Read the next frame
    success, frame = cap.read()

# Create a placeholder for the background image
bgImage = 100 * numpy.ones(shape=[height, width], dtype=numpy.uint8)

# Compute the median pixel value at each location
for x in range(height):
    for y in range(width):
#each pixel location will have an array of values
            pixelVal = []
            for frame in grayVid[:101]:
                pixVals = frame[x][y]
                pixelVal.append(pixVals)
#get the median
            median = statistics.median(pixelVal)
#use the median to generate new image
            bgImage[x][y] = median
#Display the background image
cv2.imshow("background", bgImage)
cv2.waitKey(0)
