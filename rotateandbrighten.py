#  Rotating and Adjusting Brightness

# Rotate the image by 45 degrees around its center
  # rotate by 45 degrees

# Increase brightness by adding 50 to all pixel values
# Use cv2.add to avoid negative values or overflow

# Color Conversions and Cropping


# Convert BGR to RGB


# Convert to Grayscale

# Cropping the image
# Assume we know the region we want: rows 100 to 300, columns 200 to 400

import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('example1.jpg')
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

(h,w) = image.shape[:2]
center = (w // 2, h // 2)
M = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)

plt.imshow(rotated_rgb)
plt.title('Rotated Image')
plt.show()

brightness_matrix = np.ones(image.shape, dtype="uint8") * 50
brightened = cv2.add(image, brightness_matrix)
brightened_rgb = cv2.cvtColor(brightened, cv2.COLOR_BGR2RGB)


#gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(brightened_rgb)
plt.title('Brighter Image')
plt.show()






