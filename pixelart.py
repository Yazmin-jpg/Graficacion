import numpy as np   # Importa la librería NumPy, útil para trabajar con arreglos y operaciones numéricas.
import cv2 as cv     # Importa la librería OpenCV, que se utiliza para procesamiento de imágenes.
# Crea una imagen de 500x500 píxeles, todos con valor 240 (gris claro). 
# La imagen tiene solo un canal (escala de grises) y está inicializada con valores de tipo uint8 (enteros sin signo de 8 bits).
img = np.ones((400, 400, 3), dtype=np.uint8)*255 
# Modifica algunos píxeles específicos en las coordenadas (30, 30) a (30, 35) para que tengan un valor de 1 (casi negro).
# Esto creará una pequeña línea vertical de 6 píxeles en la imagen de color casi negro.
#for i in range(50):
#    img[i, i] = (0,255,0)
for i in range(50):
    for j in range(50):
        img[i, j] = (73,146,108)
        #y,x
        
for i in range(50,100):
    for j in range(50):
        img[i, j] = (81, 124, 87)
        
for i in range(100,150):
    for j in range(50):
        img[i, j] = (81, 146, 80)
        
for i in range(150,200):
    for j in range(50):
        img[i, j] = (78, 127, 71)
        
for i in range(200,250):
    for j in range(50):
        img[i, j] = (81, 152, 132)
        
for i in range(250,300):
    for j in range(50):
        img[i, j] = (75, 149, 128)
        
for i in range(300,350):
    for j in range(50):
        img[i, j] = (92, 149, 131)

for i in range(350,400):
    for j in range(50):
        img[i, j] = (45, 65, 23)
        
#segunda columna        
for i in range(50):
    for j in range(50,100):
        img[i, j] = (78, 127, 71)
        
for i in range(50,100):
    for j in range(50,100):
        img[i, j] = (73,146,108)
        
for i in range(100,150):
    for j in range(50,100):
        img[i, j] = (46, 53, 50)
        
for i in range(150,200):
    for j in range(50,100):
        img[i, j] = (46, 53, 50)
        
for i in range(200,250):
    for j in range(50,100):
        img[i, j] = (99, 136, 100)
        
for i in range(250,300):
    for j in range(50,100):
        img[i, j] = (54, 102, 66)
        
for i in range(300,350):
    for j in range(50,100):
        img[i, j] = (34, 62, 43)

for i in range(350,400):
    for j in range(50,100):
        img[i, j] = (93, 148, 101)
        
#Tercera columna
for i in range(50):
    for j in range(100,150):
        img[i, j] = (99, 136, 100)
        
for i in range(50,100):
    for j in range(100,150):
        img[i, j] = (99, 136, 100)
        
for i in range(100,150):
    for j in range(100,150):
        img[i, j] = (46, 53, 50)
        
for i in range(150,200):
    for j in range(100,150):
        img[i, j] = (0, 0, 0)
        
for i in range(200,250):
    for j in range(100,150):
        img[i, j] = (108, 197, 158)
        
for i in range(250,300):
    for j in range(100,150):
        img[i, j] = (46, 53, 50)
        
for i in range(300,350):
    for j in range(100,150):
        img[i, j] = (0, 0, 0)

for i in range(350,400):
    for j in range(100,150):
        img[i, j] = (46, 53, 50)
#Cuarta columna
#
for i in range(50):
    for j in range(150,200):
        img[i, j] = (97, 186, 153)
        
for i in range(50,100):
    for j in range(150,200):
        img[i, j] = (86, 177, 86)
        
for i in range(100,150):
    for j in range(150,200):
        img[i, j] = (112, 218, 181)
        
for i in range(150,200):
    for j in range(150,200):
        img[i, j] = (91, 182, 138)
        
for i in range(200,250):
    for j in range(150,200):
        img[i, j] = (46, 53, 50)
        
for i in range(250,300):
    for j in range(150,200):
        img[i, j] = (0, 0, 0)
        
for i in range(300,350):
    for j in range(150,200):
        img[i, j] = (0, 0, 0)

for i in range(350,400):
    for j in range(150,200):
        img[i, j] = (96, 142, 99)

#Quinta columna

for i in range(50):
    for j in range(200, 250):
        img[i, j] = (152, 211, 191)
        
for i in range(50,100):
    for j in range(200, 250):
        img[i, j] = (64, 88, 52)
        
for i in range(100,150):
    for j in range(200,250):
        img[i, j] = (60, 110, 68)
        
for i in range(150,200):
    for j in range(200,250):
        img[i, j] = (66, 151, 101)
        
for i in range(200,250):
    for j in range(200,250):
        img[i, j] = (46, 53, 50)
        
for i in range(250,300):
    for j in range(200,250):
        img[i, j] = (0, 0, 0)
        
for i in range(300,350):
    for j in range(200,250):
        img[i, j] = (0, 0, 0)

for i in range(350,400):
    for j in range(200,250):
        img[i, j] = (124, 177, 137)

#Sexta columna

for i in range(50):
    for j in range(250,300):
        img[i, j] = (102, 203, 147)
        
for i in range(50,100):
    for j in range(250,300):
        img[i, j] = (102, 203, 147)
        
for i in range(100,150):
    for j in range(250,300):
        img[i, j] = (46, 53, 50)
        
for i in range(150,200):
    for j in range(250,300):
        img[i, j] = (0, 0, 0)
        
for i in range(200,250):
    for j in range(250,300):
        img[i, j] = (125, 167, 144)
        
for i in range(250,300):
    for j in range(250,300):
        img[i, j] = (46, 53, 50)
        
for i in range(300,350):
    for j in range(250,300):
        img[i, j] = (0, 0, 0)

for i in range(350,400):
    for j in range(250,300):
        img[i, j] = (46, 53, 50)

#Septima 
for i in range(50):
    for j in range(300,350):
        img[i, j] = (30, 75, 49)
        
for i in range(50,100):
    for j in range(300,350):
        img[i, j] = (18,125,92)
        
for i in range(100,150):
    for j in range(300,350):
        img[i, j] = (46, 53, 50)
        
for i in range(150,200):
    for j in range(300,350):
        img[i, j] = (46, 53, 50)
        
for i in range(200,250):
    for j in range(300,350):
        img[i, j] = (41, 89, 41)
        
for i in range(250,300):
    for j in range(300,350):
        img[i, j] = (79, 172, 121)
        
for i in range(300,350):
    for j in range(300,350):
        img[i, j] = (10, 114, 67)

for i in range(350,400):
    for j in range(300,350):
        img[i, j] = (1, 105, 52)
#Octava
for i in range(50):
    for j in range(350,400):
        img[i, j] = (45, 62, 29)
        
for i in range(50,100):
    for j in range(350,400):
        img[i, j] = (87, 117, 104)
        
for i in range(100,150):
    for j in range(350,400):
        img[i, j] = (137, 191, 161)
        
for i in range(150,200):
    for j in range(350,400):
        img[i, j] = (74, 171, 114)
        
for i in range(200,250):
    for j in range(350,400):
        img[i, j] = (39, 104, 24)
        
for i in range(250,300):
    for j in range(350,400):
        img[i, j] = (95, 160, 138)
        
for i in range(300,350):
    for j in range(350,400):
        img[i, j] = (31, 78, 15)

for i in range(350,400):
    for j in range(350,400):
        img[i, j] = (49, 159, 97)
 
         
        
# Muestra la imagen en una ventana con el título 'img'. 
cv.imshow('img', img)
#(99, 136, 100)
# Espera a que el usuario presione cualquier tecla para continuar.
cv.waitKey()
# Cierra todas las ventanas creadas por OpenCV.
cv.destroyAllWindows()