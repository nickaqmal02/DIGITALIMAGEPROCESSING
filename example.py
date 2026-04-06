import cv2 as cv
import numpy as np
import os

def demonstrate_smooth_vs_blur():
    # Create test images
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages/deku1.jpeg')
    img = cv.imread(imgPath)
    
    # Resize
    height, width, _ = img.shape
    img = cv.resize(img, (width//4, height//4))
    
    # 1. Create a NOISY version of your image
    noise = np.random.normal(0, 30, img.shape).astype(np.uint8)
    noisy_img = cv.add(img, noise)
    
    # 2. Apply Gaussian blur to noisy image
    denoised = cv.GaussianBlur(noisy_img, (5,5), 1)
    
    # 3. Apply Gaussian blur to your original image
    blurred_original = cv.GaussianBlur(img, (5,5), 1)
    
    # Display all
    cv.imshow('1. Your Original (already smooth?)', img)
    cv.imshow('2. With Added Noise (grainy)', noisy_img)
    cv.imshow('3. Noisy → Blurred (SMOOTHER!)', denoised)
    cv.imshow('4. Your Original → Blurred (just BLURRY)', blurred_original)
    
    print("Notice:")
    print("- Image 2 has grain/noise")
    print("- Image 3 looks SMOOTHER (noise removed, edges preserved)")
    print("- Image 4 looks BLURRY (lost sharpness, no noise to remove)")
    
    cv.waitKey(0)

if __name__ == '__main__':
    demonstrate_smooth_vs_blur()