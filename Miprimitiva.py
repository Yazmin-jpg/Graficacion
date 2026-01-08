import cv2 as cv
import numpy as np

img = np.ones((500,500,3),np.uint8)*200
# el 3 despues de los dos 500 agarra el rgb y puedes poner colores si no esta tooma escala de grises
# 10,10 posicion , 200,200 tamaño, 34,,56,100 es el color, -1 relleno, sin -1 es el puro borde

cv.circle(img, (250,175), 135 ,(0,0,0), -1)
cv.circle(img, (250,175), 130 ,(0,255,255), -1)
cv.circle(img, (185,150), 60 ,(0,0,0), 12)
cv.circle(img, (315,150), 60 ,(0,0,0), 12)
cv.circle(img, (315,150), 55 ,(255,255,255), -1)
cv.circle(img, (185,150), 55 ,(255,255,255), -1)
cv.circle(img, (315,150), 30 ,(0,0,0), -1)
cv.circle(img, (185,150), 30 ,(0,0,0), -1)
cv.line(img, (220,250), (280,250), (0,0,0), 12)
cv.line(img,(250,170), (250,140),(0, 0, 0), 16)
cv.line(img, (220,10), (220,55), (0,0,0), 10)
cv.line(img, (250,10), (250,55), (0,0,0), 10)
cv.line(img, (280,10), (280,55), (0,0,0), 10)
 

#for i in range(400):
#    img= np.ones( (200,500,3),np.uint8)*150
#    cv.circle(img, (i,i), i, (255,0,0), -1)
#    # si ponemos i donde esta el 6 hace que crezca continuamente, el 6 era su radio
#    cv.imshow('img',img)
#    # si no ponemos el imshow solo deja el rastro
#    cv.waitKey(30)

#puntex es una funcion para poner texto y cambiar los valores del textos
#cv.poline para hacer figuras 

cv.imshow('img', img)
cv.waitKey(0)
cv.destroyAllWindows()