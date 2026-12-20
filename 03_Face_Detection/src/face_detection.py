import cv2

face_cascade=cv2.CascadeClassifier(r"C:/Users/aakas/OneDrive/Desktop/AI_Camera_Projects/haarcascade_frontalface_alt.xml")

#face detection from image
image=cv2.imread("03_Face_Detection/data/input/girl face.jpg")
if image is None:
    print("Error: image not found")
else:
    gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray_image,1.1,5)
    for(x,y,w,h) in faces:
        cv2.rectangle(image,(x,y),(x+w, y+h),(0,255,0),2)

    cv2.imshow("Image face detetction ",image)
    cv2.imwrite("03_Face_Detection/outputs/images/detected_faces.jpg",image)
cv2.waitKey(0)

#face detection from webcam
photoCount=0
cam=cv2.VideoCapture(0)
if not cam.isOpened():
    print("Error: Can not open camera")
else:
    print("Webcam opened")
    print("Press esc to exit")
    print("Press s to capture image")
    while True:
        ret,frame=cam.read()
        if not ret:
            print("Error: can't capture frame")
            break
        gray_frame=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=face_cascade.detectMultiScale(gray_frame,1.1,5)
        for(x,y,w,h) in faces:
            cv2.rectangle(frame,(x,y),(x+w, y+h),(0,255,0),2)

        if(len(faces)>0):
            text="Face detected"
        else:
            text=''
        
        cv2.putText(frame,text ,(20,40),cv2.FONT_HERSHEY_PLAIN,1,(0,0,255),2)
        cv2.imshow("Webcam Face Detection",frame)
        key=cv2.waitKey(1) & 0xFF
        if key==27:
            break
        if key==ord('s') or key==ord('S'):
            photoCount+=1
            cv2.imwrite(fr"03_Face_Detection/outputs/images/captured_image_{photoCount}.jpg",frame)
            print("Image captured successfully")
        
cam.release()
cv2.destroyAllWindows()