import cv2 as cv
import numpy as np

img = np.ones((500,500,3),np.uint8)*150

cv.circle(img, (255,255), 30 ,(23,43,144), -1)




#open cv tutorials buscar en el dropbox
#learning open cv





#hacer una imaghen simple

cv.imshow('img', img)
cv.waitKey(0)
cv.destroyAllWindows()