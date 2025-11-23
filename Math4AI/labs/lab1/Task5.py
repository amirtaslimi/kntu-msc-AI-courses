# Task 5

import numpy as np
import matplotlib.pyplot as plt

# Read the image using Pillow
# image = np.array(Image.open('masoleh_gray.jpg'))
image = plt.imread('masoleh_gray.jpg')
# Vertically invert the image (flip vertically)
inverted_image = np.flipud(image)

# Vertically concatenate the original and inverted images
concatenated_image = np.vstack((image, inverted_image))

# Display the new concatenated image
plt.figure(figsize=(6, 12))
plt.imshow(concatenated_image,cmap='grey')
plt.axis('off')  # Hide axes
plt.show()