import cv2
import numpy as np

img = cv2.imread('man2.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
EYE_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
EYES = EYE_cascade.detectMultiScale(gray, 1.03, 5)
for (ex,ey,ew,eh) in EYES:
    img = cv2.rectangle(img,(ex,ey),(ex+ew,ey+eh),(0,255,0),2)
cv2.imwrite('eye_man2.jpg', img)
cv2.imshow('eye_man2.jpg', img)
cv2.waitKey(0)