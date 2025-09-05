import cv2
import numpy as np

img = cv2.imread('man.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
face_detection = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
faces = face_detection.detectMultiScale(gray, 1.3, 5)

for (x,y,w,h) in faces:
    img  = cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),3)
cv2.imwrite('face_man.jpg', img)
cv2.imshow('face_man.jpg', img)
cv2.waitKey(0)