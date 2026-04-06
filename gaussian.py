import cv2 as cv
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

def callback(input):
    pass

def gaussianKernel(size, sigma):
    kernel = cv.getGaussianKernel(size, sigma)
    kernel = np.outer(kernel, kernel)
    return kernel

def gaussianFiltering():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages/deku1.jpeg')
    img = cv.imread(imgPath)
    
    if img is None:
        print(f"Error: Could not load image from {imgPath}")
        return

    n = 51
    fig = plt.figure()
    plt.subplot(121)
    kernel = gaussianKernel(n, 8)
    plt.imshow(kernel, cmap='viridis')
    plt.colorbar()
    plt.title('Gaussian Kernel 2D')

    ax = fig.add_subplot(122, projection='3d')
    x = np.arange(0, n, 1)
    y = np.arange(0, n, 1)
    X, Y = np.meshgrid(x, y)
    ax.plot_surface(X, Y, kernel, cmap='viridis')
    ax.set_title('Gaussian Kernel 3D')
    plt.show()

    winName = 'gaus filter'
    cv.namedWindow(winName)
    # FIXED: createTrackbar (not createTracker)
    cv.createTrackbar('sigma', winName, 1, 20, callback)
    
    height, width, _ = img.shape
    scale = 1/4
    width = int(width * scale)
    height = int(height * scale)
    # FIXED: Use parentheses, not curly braces
    img = cv.resize(img, (width, height))

    while True:
        if cv.waitKey(1) == ord('q'):
            break

        sigma = cv.getTrackbarPos('sigma', winName)
        # FIXED: Use appropriate kernel size based on sigma
        ksize = 2 * int(3 * sigma) + 1  # Standard formula
        if ksize <= 1:
            ksize = 3
        else:
            ksize = 2 * int(sigma) + 1

        if ksize % 2 == 0:
            ksize += 1
        #sini kita hantar nilai sigma
        imgFilter = cv.GaussianBlur(img, (ksize, ksize), sigma)
        cv.imshow(winName, imgFilter)

    cv.destroyAllWindows()

if __name__ == '__main__':
    gaussianFiltering()