import cv2
import time

camera=cv2.VideoCapture(0)

photoCount = 0
videoCount = 0

if not camera.isOpened():
    print("Error while opeining camera")
else:
    print("Press S to capture photo")
    print("Press R to capture video")
    print("Press esc to exit")
    previous_time=time.time()
    while True:
        ret,frame=camera.read()

        if not ret:
            print("Failed to capture")
            break

        current_time=time.time()
        fps=1/(current_time-previous_time)
        previous_time=current_time
        cv2.putText(frame,"FPS: "+str(int(fps)),(20,40),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

        cv2.imshow("camera",frame)

        key=cv2.waitKey(1) & 0xFF

        if key==ord('s') or key==ord('S'):
            photoCount+=1
            cv2.imwrite(fr"02_Webcam_Operations\outputs\images\captured_image_{photoCount}.jpg",frame)
            print("Image captured successfully")

        elif key == ord('r') or key == ord('R'):
            videoCount += 1
            frame_width=int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
            frame_height=int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
            codec=cv2.VideoWriter_fourcc(*'mp4v')
            recorder=cv2.VideoWriter(fr'02_Webcam_Operations\outputs\videos\My_video_{videoCount}.mp4',codec,20,(frame_width,frame_height))
            print("Recording started. Press Q to stop.")
            while True:
                success,image=camera.read()
                if not success:
                    break
                cv2.imshow('recorder ',image)
                recorder.write(image)
                key = cv2.waitKey(1) & 0xFF
                if key==ord('q') or key==ord('Q'):
                    break
            recorder.release()
            cv2.destroyAllWindows()
            print("Video saved!!")
        elif key==27:
            print("Camera closed...")
            break

camera.release()
cv2.destroyAllWindows()