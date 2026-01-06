import cv2
import numpy as np 

img = cv2.imread('OpenCV\Image Processing\img\Aircraft.jpg')

flag = False
ix, iy = -1, -1

def crop(event, x, y, flags, param):  # Mouse callback function
    global ix, iy, flag
    if event == cv2.EVENT_LBUTTONDOWN:  # Left mouse button down
        flag = True
        ix, iy = x, y

    elif event == cv2.EVENT_LBUTTONUP:  # Left mouse button up1
        fx = x
        fy = y
        flag = False

        cv2.rectangle(img, pt1=(ix, iy), pt2=(x, y), color=(0, 0, 255), thickness=1)

        # Crop tools
        cropped = img[iy:fy, ix:fx]   # Crop the drawn rectangle area
        cv2.imshow('new_window', cropped)  # Show cropped area
        cv2.waitKey(0)  # Wait for a key press

cv2.namedWindow(winname='window')  # Create a named window
cv2.setMouseCallback('window', crop)
while True:

    cv2.imshow('window', img)

    if cv2.waitKey(1) & 0xFF  == ord('x'):  # Press 'x' to exit
        break
cv2.destroyAllWindows()
