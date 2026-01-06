import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # Capture video from default camera, 1 for external camera,2 for other

while True:

    ret , frame = cap.read()  # Read a frame from the camera
    cv2.imshow('webcam', frame)  # Display the frame


    if cv2.waitKey(1) & 0xFF == ord('x'):  # Press 'x' to exit
        break
cap.release()  # Release the camera
cv2.destroyAllWindows()  # Close all OpenCV windows

