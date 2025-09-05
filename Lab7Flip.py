import cv2

#load the image
image = cv2.imread('racecar.jpg')

#flip the image
#flipCode 0 - vertical, 1 - horizontal
flipCode = 0
flipped = cv2.flip(image,flipCode)

#display the image
cv2.imshow('flipped', flipped)
cv2.waitKey(0)