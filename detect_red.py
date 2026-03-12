import cv2
import numpy as np

# Open the default camera (0 = built-in or first camera)
cap = cv2.VideoCapture(0)

while True:
    # Read a frame from the camera
    ret, frame = cap.read()
    if not ret:
        break  # if frame not captured properly, exit loop

    # Convert the image from BGR (default) to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define the lower and upper HSV ranges for the color red
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    # Create masks for both red ranges
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    # Combine both masks
    mask = mask1 + mask2

    # Clean up noise using morphological operations
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))   # remove small noise
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((5,5), np.uint8)) # enlarge the detected area

    # Apply the mask to the original frame to extract red regions
    result = cv2.bitwise_and(frame, frame, mask=mask)

    # Display the results
    cv2.imshow("Original", frame)         # original camera feed
    cv2.imshow("Red Mask", mask)          # binary mask showing detected red areas
    cv2.imshow("Red Detection", result)   # result with only red parts visible

    # Press 'q' to quit the program
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()