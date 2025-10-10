import cv2 as cv
import numpy as np

# Cargar la imagen en escala de grises
img = cv.imread('minionchiquito.png', 0)
# Obtener el tamaño de la imagen
x, y = img.shape
# Definir el factor de escala
scale_x, scale_y = 2, 2
# Crear una nueva imagen para almacenar el escalado
scaled_img = np.zeros((int(x * scale_y), int(y * scale_x)), dtype=np.uint8)
# Aplicar el escalado
for i in range(x):
    for j in range(y):
                   #orig_x = int(i * scale_y)
                   #orig_y = int(j * scale_x)
                   scaled_img[i*2, j*2] = img[i, j]

for i in range (x):
        for j in range(y):
                if  img[i,j]: 0
                num1 = img[i-1,j]
                num2 = img[i+1,j]
                num3 = img[i,(j+1)]
                num4 = img[i,j-1]

                ulala= num1+num2+num3+num4
                div=ulala/4
                img[i,j]: div


# Mostrar la imagen original y la escalada
cv.imshow('Imagen Original', img)
cv.imshow('Imagen Escalada (modo raw)', scaled_img)
cv.waitKey(0)
cv.destroyAllWindows()