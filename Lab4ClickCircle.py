import cv2
#Step  1: define the callback function
def draw_circle(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img, center = (x,y), 
        radius = 5, color = (87,184,237), thickness = -1)
    elif event ==  cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img, center = (x,y),
        radius = 10, color = (87,184,237), thickness = 1)  

#Step 2: call the window
img= cv2.imread('map.jpg')
cv2.namedWindow('my_drawing')
cv2.setMouseCallback('my_drawing', draw_circle)

#step 3: Execution (click to put circles, press ESC to close)
while True:
    cv2.imshow('my_drawing',img)
    if cv2.waitKey(10) & 0xFF == 27:
       break
cv2.destroyAllWindows()