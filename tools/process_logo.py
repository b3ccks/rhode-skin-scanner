import cv2
import numpy as np

# Load the pure logo image
img = cv2.imread('/Users/rebeccaferlazzo/.gemini/antigravity/brain/92d1042b-9757-4b52-a801-daea5f234174/media__1781109042072.jpg')

# Convert BGR to BGRA
rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

# Define color range for white/off-white background
# We want to keep the grey logo text and make everything else transparent
lower_white = np.array([210, 210, 210, 255])
upper_white = np.array([255, 255, 255, 255])

# Create mask for white background
mask = cv2.inRange(rgba, lower_white, upper_white)

# Set alpha channel to 0 for white background
rgba[mask == 255] = [0, 0, 0, 0]

# Optional: crop any excess transparent padding to just the logo
# Find contours of the non-transparent part
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

if contours:
    x_min = min([cv2.boundingRect(c)[0] for c in contours])
    y_min = min([cv2.boundingRect(c)[1] for c in contours])
    x_max = max([cv2.boundingRect(c)[0] + cv2.boundingRect(c)[2] for c in contours])
    y_max = max([cv2.boundingRect(c)[1] + cv2.boundingRect(c)[3] for c in contours])
    
    pad = 5
    x_min = max(0, x_min - pad)
    y_min = max(0, y_min - pad)
    x_max = min(img.shape[1], x_max + pad)
    y_max = min(img.shape[0], y_max + pad)
    
    rgba = rgba[y_min:y_max, x_min:x_max]

cv2.imwrite('static/images/header_logo.png', rgba)
print("Clean logo generated.")
