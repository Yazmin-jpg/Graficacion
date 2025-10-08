# que los ojos disminuyan de acuerdo al tamaño y se mueva
# que los labios tengan animacion
# es examen y no le supe 
import cv2 as cv 

rostro = cv.CascadeClassifier('haarcascade_frontalface_alt2.xml')
cap = cv.VideoCapture(0)

while True:
    ret, img = cap.read()
    gris = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    rostros = rostro.detectMultiScale(gris, 1.3, 5)
    for(x,y,w,h) in rostros:
        # h es el alto y w es el ancho 


        res = int((w+h)/8)
        img = cv.rectangle(img, (x,y), (x+w, y+h), (234, 23,23), 5)
        img = cv.rectangle(img, (x,int(y+h/2)), (x+w, y+h), (0,255,0),5 )
        img = cv.circle(img, (x + int(w*0.3), y + int(h*0.4)) , 21, (0, 0, 0), 2 )

        # en el w hizo una traslacion 
        img = cv.rectangle(img, (x,y), (x+w,y+h),(255,41,23), 15 )
        #img = cv.rectangle(img, (x+10,y+15), (w*.5,h*.5), (120,24,25), 3)
        img = cv.circle(img, (x + int(w*0.7), y + int(h*0.4)) , 21, (0, 0, 0), 2 )
        img = cv.circle(img, (x + int(w*0.3), y + int(h*0.4)) , 20, (255, 255, 255), -1 )
        img = cv.circle(img, (x + int(w*0.7), y + int(h*0.4)) , 20, (255, 255, 255), -1 )
        img = cv.circle(img, (x + int(w*0.3), y + int(h*0.4)) , 5, (0, 0, 255), -1 )
        img = cv.circle(img, (x + int(w*0.7), y + int(h*0.4)) , 5, (0, 0, 255), -1 )

        for i in range(10):
            img = cv.circle(img, ((x-i) + int(w*0.3)+i, (y-i) + int(h*0.4)+i) , 5, (0, 0, 255), -1)


#hacer dibujos con primitivas de dibujo para la cara
    cv.imshow('img', img)
    if cv.waitKey(1)== ord('q'):
        break
    
    # comit 
cap.release
cv.destroyAllWindows()