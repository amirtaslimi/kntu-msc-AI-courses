import numpy as np
import cv2
from PIL import Image
import matplotlib.pyplot as plt
import random
import time

# Feature extractor using NumPy
def feature_extractor_numpy(image, A=5):
    sobel_kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    kernels = [sobel_kernel]
    output_images = []

    for _ in range(A):
        kernel = kernels[-1]
        padded_image = np.pad(image, ((1, 1), (1, 1)), mode='constant')
        output_image = np.zeros_like(image, dtype=np.float32)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                output_image[i, j] = np.sum(padded_image[i:i+3, j:j+3] * kernel)

        output_image = np.clip(output_image, 0, 255).astype(np.uint8)
        output_images.append(output_image)

        random_kernel = np.random.randint(-2, 3, (3, 3))
        max_value = np.max(np.abs(random_kernel))
        if max_value != 0:
            random_kernel = random_kernel / max_value
        kernels.append(random_kernel)

    return output_images

# Load image
image_path = "Lenna.png"
image = Image.open(image_path).convert("L")
image_array = np.array(image)

# Measure performance for NumPy
start_time = time.time()
convolved_images_numpy = feature_extractor_numpy(image_array, A=10)
numpy_time = time.time() - start_time

# Display results
plt.figure(figsize=(16, 8))  # Adjusted figsize for better layout
plt.subplot(1, 4, 1)
plt.title("Original Image")
plt.imshow(image_array, cmap="gray")

plt.subplot(1, 4, 2)
plt.title("Convolved Image (NumPy)")
plt.imshow(convolved_images_numpy[0], cmap="gray")

# PyTorch Feature Extractor
import torch
import torch.nn.functional as F

def feature_extractor_pytorch(image, A=5, device='cpu'):
    sobel_kernel = torch.tensor([[[[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]]], dtype=torch.float32).to(device)
    kernels = [sobel_kernel]
    output_images = []

    image_tensor = torch.tensor(image, dtype=torch.float32).unsqueeze(0).unsqueeze(0).to(device)

    for _ in range(A):
        kernel = kernels[-1]
        output_image = F.conv2d(image_tensor, kernel, padding=1).squeeze().cpu().numpy()
        output_image = np.clip(output_image, 0, 255).astype(np.uint8)
        output_images.append(output_image)

        random_kernel = torch.randint(-2, 3, (1, 1, 3, 3), dtype=torch.float32).to(device)
        max_value = torch.max(torch.abs(random_kernel))
        if max_value != 0:
            random_kernel = random_kernel / max_value
        kernels.append(random_kernel)

    return output_images

# Measure performance on CPU
start_time = time.time()
convolved_images_pytorch_cpu = feature_extractor_pytorch(image_array, A=10, device='cpu')
pytorch_cpu_time = time.time() - start_time

# Measure performance on GPU
device = 'cuda' if torch.cuda.is_available() else 'cpu'
start_time = time.time()
convolved_images_pytorch_gpu = feature_extractor_pytorch(image_array, A=10, device=device)
pytorch_gpu_time = time.time() - start_time

# Plot PyTorch results
plt.subplot(1, 4, 3)
plt.title("Convolved Image (CPU)")
plt.imshow(convolved_images_pytorch_cpu[0], cmap="gray")

plt.subplot(1, 4, 4)
plt.title("Convolved Image (GPU)")
plt.imshow(convolved_images_pytorch_gpu[0], cmap="gray")

# Verify outputs match
assert np.allclose(convolved_images_pytorch_cpu[0], convolved_images_pytorch_gpu[0]), "Outputs do not match!"

# Print times
print(f"NumPy Execution Time: {numpy_time:.4f} seconds")
print(f"PyTorch CPU Execution Time: {pytorch_cpu_time:.4f} seconds")
print(f"PyTorch GPU Execution Time: {pytorch_gpu_time:.4f} seconds")

plt.tight_layout()
plt.show()
