import cv2

#load the image
image = cv2.imread('racecar.jpg')

#get the image size in height and width and center
(h,w) = image.shape[:2]
(cX, cY) = (w // 2, h // 2 )

#rotate the image by angle
angle = 45
rotationMatrix = cv2.getRotationMatrix2D((cX, cY), angle, 1.0)
rotated = cv2.warpAffine(image, rotationMatrix, (w,h))

#display the image
cv2.imshow('rotated', rotated)
cv2.waitKey(0)