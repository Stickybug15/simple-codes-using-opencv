import cv2

#load the raw image
rawImage = cv2.imread('map.jpg')

#call the region selector function
#ROI stand for Region Of Interest
r = cv2.selectROI(rawImage)

#bounding box from r
(y, x, h, w) = r

left= x
right= x+w
top= y
bottom= y+h

#crop the image
croppedImage = rawImage[left:right, top:bottom]
cv2.imshow("Cropped Image", croppedImage)
cv2.waitKey(0)

#save the croppedImage
cv2.imwrite("croppedMap.jpg", croppedImage)