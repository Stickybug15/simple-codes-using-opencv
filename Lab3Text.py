# import cv2
# img = cv2.imread('pangea.jpg')
# cv2.rectangle(img, pt1 = (20,100), 
# pt2 = (200,220), 
# color = (225,0,0), thickness = 5)
# cv2.imshow('boxed', img)
# cv2.waitKey(0)

# import cv2
# img = cv2.imread('pangea.jpg')
# cv2.circle(img, center = (300,200), 
# radius = 50, color = (0,0,255), thickness = 5)
# cv2.imshow('circled', img)
# cv2.waitKey(0)

import cv2
img = cv2.imread('pangea.jpg')  
cv2.putText(img, text = 'Pangea', 
org = (150,100),
fontFace = cv2.FONT_HERSHEY_DUPLEX,
fontScale = 2, color = (0,255,0), thickness = 2,
lineType = cv2.LINE_AA)
cv2.imshow('text', img)
cv2.waitKey(0)