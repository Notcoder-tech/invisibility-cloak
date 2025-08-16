import cv2 
cap = cv2.VideoCapture(0) #this is my webcam


while cap.isOpened():
    ret, background = cap.read()
    if ret:
        cv2.imshow("image", background)
        if cv2.waitKey(5) == ord('q'):
            #save the image
            cv2.imwrite("image.jpg", background)
            break
cap.release()
cv2.destroyAllWindows()  