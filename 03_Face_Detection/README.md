# Face Detection

This project demonstrates face detection using Python and OpenCV Haar Cascade Classifier.

## Features

### 1. Face Detection in Images

- Read an input image.
- Convert the image into grayscale.
- Detect faces using Haar Cascade.
- Draw rectangles around detected faces.
- Save the detected face image.

### 2. Face Detection Using Webcam

- Access the laptop webcam.
- Detect faces in real time.
- Draw rectangles around detected faces.
- Display a message when a face is detected.
- Capture images using the webcam.

## Technologies Used

- Python
- OpenCV
- Haar Cascade Classifier

## Folder Structure

```text
03_Face_Detection/
│
├── data/
│   └── input/
│       └── girl face.jpg
│
├── outputs/
│   └── images/
│
├── src/
│   └── face_detection.py
│
└── README.md
```

## Haar Cascade File

The project uses:

`haarcascade_frontalface_alt.xml`

Keep this XML file in the main `AI_Camera_Projects` directory and ensure the path in the Python script is correct.

## Execution

Run the following command from the main project directory:

```bash
python 03_Face_Detection/src/face_detection.py
```

## Keyboard Controls

| Key | Operation     |
| --- | ------------- |
| S   | Capture image |
| Esc | Exit webcam   |

## Output

Detected face images and webcam captures are saved in the `outputs/images/` folder.

## Conclusion

This project provides practical experience in detecting human faces in images and real-time webcam video using OpenCV Haar Cascade Classifier.
