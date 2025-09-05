import cv2

image =cv2.imread('banaue.jpg')
cv2.imshow('banaue.jpg',image)
cv2.waitKey(0)
cv2.imwrite('banaue.jpg', image)