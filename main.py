import cv2
import numpy as np

# Basic OpenCV import test
print("OpenCV version:", cv2.__version__)

# Example: Create a simple image
img = np.zeros((300, 300, 3), dtype=np.uint8)
cv2.putText(img, 'OpenCV Imported Successfully!', (50, 150), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

# Display the image (optional - comment out if running headless)
# cv2.imshow('OpenCV Test', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

print("OpenCV library imported successfully!")
