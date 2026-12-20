# AI Camera Projects

A beginner-friendly collection of Computer Vision projects developed using Python and OpenCV.

## Projects

### 1. Image Processing

Perform basic image-processing operations such as:

- Read and display images.
- Save images.
- Resize and crop images.
- Rotate images.
- Convert images into grayscale.
- Apply Gaussian blur.
- Perform edge detection using Canny.

### 2. Webcam Operations

Perform webcam operations using OpenCV:

- Access the laptop webcam.
- Capture photos.
- Record videos.
- Display FPS (Frames Per Second).

### 3. Face Detection

Detect faces using OpenCV Haar Cascade:

- Detect faces in images.
- Detect faces using a live webcam.
- Draw rectangles around detected faces.
- Capture images with detected faces.

## Technologies Used

- Python
- OpenCV
- NumPy

## Project Structure

```text
AI_Camera_Projects/
│
├── 01_Image_Processing/
│   ├── data/
│   │   └── input/
│   ├── outputs/
│   ├── src/
│   └── README.md
│
├── 02_Webcam_Operations/
│   ├── outputs/
│   │   ├── images/
│   │   └── videos/
│   ├── src/
│   └── README.md
│
├── 03_Face_Detection/
│   ├── data/
│   │   └── input/
│   ├── outputs/
│   ├── src/
│   └── README.md
│
├── haarcascade_frontalface_alt.xml
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Execution

Run the Python files from the main project directory:

```bash
python 01_Image_Processing/src/image_processing.py
```

```bash
python 02_Webcam_Operations/src/webcam_operations.py
```

```bash
python 03_Face_Detection/src/face_detection.py
```

## Author

Developed as a beginner-level Computer Vision project using Python and OpenCV.
