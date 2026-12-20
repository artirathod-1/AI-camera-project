
import cv2

#Read image
image = cv2.imread("01_Image_Processing/data/input/sample.png")

#Check image found or not
if image is None:
    print("Image not found! Check the image path.")
else:
    print("Image loaded successfully!")

    #Display image
    cv2.imshow("Original Image", image)

    #Save image
    cv2.imwrite("01_Image_Processing/outputs/original_image.png", image)

    #Resize image
    resized_image= cv2.resize(image, (300,400))
    cv2.imshow("Resized Image", resized_image)
    cv2.imwrite("01_Image_Processing/outputs/resized_image.png", resized_image)

    #crop image
    height, width = image.shape[:2]
    cropped_image = image[50:height-50, 50:width-50]
    cv2.imshow("Cropped Image", cropped_image)
    cv2.imwrite("01_Image_Processing/outputs/cropped_image.png", cropped_image)

    #rotate image
    rotated_image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imshow("Rotated Image", rotated_image)
    cv2.imwrite("01_Image_Processing/outputs/rotated_image.png", rotated_image)

    #Convert to grayscale.
    gray_image= cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Grayscale Image", gray_image)
    cv2.imwrite("01_Image_Processing/outputs/grayscale_image.png", gray_image)

    #Apply blur
    blurred_image= cv2.GaussianBlur(image, (15,15),0)
    cv2.imshow("Blurred image: ",blurred_image)
    cv2.imwrite("01_Image_Processing/outputs/blurred_image.png",blurred_image)

    #edge detection.
    edge =cv2.Canny(image, 100, 200)
    cv2.imshow("Edge Detection: ",edge)
    cv2.imwrite("01_Image_Processing/outputs/edge_detection.png", edge)

    print("All operations images saved successfully!")

    cv2.waitKey(0)  #without this line, the image window will close immediately after opening
    cv2.destroyAllWindows()