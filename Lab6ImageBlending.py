import cv2

#load images
image1 = cv2.imread('chariot.jpg')
image2 = cv2.imread('racecar.jpg')

#both images must be of same size
#use size of image1 to resize image2
imageSize = (image1.shape[1], image1.shape[0])
image2 = cv2.resize(image2, imageSize,
    interpolation=cv2.INTER_AREA)

#blend the images
alpha = 0.7
beta =  1 - alpha
blend = cv2.addWeighted(image1, alpha, image2, beta, 0.0) 
#display blended images
cv2.imshow('Blended', blend)
cv2.waitKey(0)  