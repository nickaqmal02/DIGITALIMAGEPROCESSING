import cv2 as cv
import os
import numpy as np
import matplotlib.pyplot as plt

# matplotlib for ploting, numpy for numerical operatios

def callback(input):
    pass

def averageFiltering():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages/deku1.jpeg')
    img = cv.imread(imgPath)

    winName = 'avg filter'
    cv.namedWindow(winName)
    cv.createTrackbar('n', winName,1,100,callback)

    height,width,_ = img.shape
    scale = 1/4
    width = int(width*scale)
    height = int(height*scale)
    img = cv.resize(img,(width,height))

    while True:
        if cv.waitKey(1) == ord('q'):
            break

        n = cv.getTrackbarPos('n', winName)

        if n < 1:
            n = 1

        imgFilter = cv.blur(img,(n,n))
        cv.imshow(winName,imgFilter)

    cv.destroyAllWindows()

if __name__ == '__main__':
    averageFiltering()


# description 
# what is n : kernel size ( width and height of filter)
# when n=2 , we use 2*2 kernel and 1/4
# when n=3, we use 3*3 kernel and 1/9
# formula ? 1/(n*n)