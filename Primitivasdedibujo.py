import cv2 as cv
import numpy as np

img = np.ones((500,500,3),np.uint8)*150
# el 3 despues de los dos 500 agarra el rgb y puedes poner colores si no esta tooma escala de grises

cv.rectangle(img,(10,10), (200,100), (34,56,100), -1 )
# 10,10 pisicion , 200,200 tamaño, 34,,56,100 es el color, -1 relleno, sin -1 es el puro borde
cv.circle(img, (255,255), 1 ,(23,43,144), -1)
cv.line(img,(255,255), (200,100),(23,244,144), 4)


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