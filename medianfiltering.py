import cv2 as cv
import numpy as np

def compare_filters():
    # Create image with salt & pepper noise
    img = cv.imread('deku1.jpeg', 0)
    img = cv.resize(img, (300, 300))
    
    # Add salt & pepper noise
    noisy = img.copy()
    noise_mask = np.random.random(img.shape)
    noisy[noise_mask < 0.05] = 0      # Pepper (black)
    noisy[noise_mask > 0.95] = 255    # Salt (white)
    
    # Apply different filters
    avg_filtered = cv.blur(noisy, (3, 3))
    gauss_filtered = cv.GaussianBlur(noisy, (3, 3), 1)
    median_filtered = cv.medianBlur(noisy, 3)
    
    # Display results
    cv.imshow('Original', img)
    cv.imshow('With Salt & Pepper Noise', noisy)
    cv.imshow('Average Filter (Still has noise)', avg_filtered)
    cv.imshow('Gaussian Filter (Still has noise)', gauss_filtered)
    cv.imshow('Median Filter (Noise REMOVED!)', median_filtered)
    
    cv.waitKey(0)