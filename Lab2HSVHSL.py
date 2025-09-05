import cv2
img = cv2.imread('burano.jpg')  
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  
img_hsl = cv2.cvtColor(img, cv2.COLOR_BGR2HLS)
cv2.imshow('hsv', img_hsv)
cv2.imshow('hsl', img_hsl) 
cv2.waitKey(0)