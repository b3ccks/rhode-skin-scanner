import cv2
import numpy as np

# Load Image 2 (collage)
img = cv2.imread('/Users/rebeccaferlazzo/.gemini/antigravity/brain/92d1042b-9757-4b52-a801-daea5f234174/media__1781108578857.png')

# The logo is in the top center. Let's crop a region that likely contains it.
# Height: 428, Width: 1024
# Center X is around 512. Let's take x from 300 to 724.
# Y is at the top. Let's take y from 0 to 180.
crop = img[0:180, 300:724]

# Convert to grayscale
gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)

# Threshold to isolate the dark text
_, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)

# Find contours of the text
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

if contours:
    # Get bounding box of all contours
    x_min = min([cv2.boundingRect(c)[0] for c in contours])
    y_min = min([cv2.boundingRect(c)[1] for c in contours])
    x_max = max([cv2.boundingRect(c)[0] + cv2.boundingRect(c)[2] for c in contours])
    y_max = max([cv2.boundingRect(c)[1] + cv2.boundingRect(c)[3] for c in contours])
    
    # Add a small padding
    pad = 10
    x_min = max(0, x_min - pad)
    y_min = max(0, y_min - pad)
    x_max = min(crop.shape[1], x_max + pad)
    y_max = min(crop.shape[0], y_max + pad)
    
    logo_crop = crop[y_min:y_max, x_min:x_max]
    
    # Create a transparent version
    # Since the background is white, we can convert white to transparent
    # Convert BGR to BGRA
    rgba = cv2.cvtColor(logo_crop, cv2.COLOR_BGR2BGRA)
    
    # Define color range for white background
    lower_white = np.array([230, 230, 230, 255])
    upper_white = np.array([255, 255, 255, 255])
    
    # Create mask for white background
    mask = cv2.inRange(rgba, lower_white, upper_white)
    
    # Set alpha channel to 0 for white background
    rgba[mask == 255] = [0, 0, 0, 0]
    
    cv2.imwrite('static/images/header_logo.png', rgba)
    print("Logo extracted successfully.")
else:
    print("Could not find logo contours.")

# Also copy the first image to collection.png
import shutil
shutil.copy('/Users/rebeccaferlazzo/.gemini/antigravity/brain/92d1042b-9757-4b52-a801-daea5f234174/media__1781108511255.jpg', 'static/images/collection.png')
print("Collection image copied.")
