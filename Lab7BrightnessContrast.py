import cv2

#load the image
image = cv2.imread('racecar.jpg')

#control brightness (1-100)
brightness = 1
#control contrast (0-127)
contrast = 2

#adjust contrast and brightness
adjusted =  cv2.convertScaleAbs(image, beta=brightness, alpha=contrast)

#display the image
cv2.imshow('adjusted', adjusted)
cv2.waitKey(0)