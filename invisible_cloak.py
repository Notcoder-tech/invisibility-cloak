import cv2
import numpy as np

# Start webcam
cap = cv2.VideoCapture(0)

# Load background image (captured earlier using background.py)
background = cv2.imread('./image.jpg')

while cap.isOpened():
    ret, current_frame = cap.read()
    if ret:
        # Convert to HSV color space
        hsv_frame = cv2.cvtColor(current_frame, cv2.COLOR_BGR2HSV)

        # HSV range for ALL blue shades (light → dark)
        lower_blue = np.array([90, 50, 50])
        upper_blue = np.array([140, 255, 255])
        blue_mask = cv2.inRange(hsv_frame, lower_blue, upper_blue)

        # Clean up mask (remove noise)
        blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=10)
        blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8), iterations=1)

        # Extract cloak area from background
        part1 = cv2.bitwise_and(background, background, mask=blue_mask)

        # Extract rest of the frame (non-blue regions)
        blue_free = cv2.bitwise_not(blue_mask)
        part2 = cv2.bitwise_and(current_frame, current_frame, mask=blue_free)

        # Combine both parts
        final_output = part1 + part2

        # Show result
        cv2.namedWindow("Invisibility Cloak (All Blues)", cv2.WND_PROP_FULLSCREEN)
        cv2.setWindowProperty("Invisibility Cloak (All Blues)", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

        cv2.imshow("Invisibility Cloak (All Blues)", final_output)

        if cv2.waitKey(5) == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
