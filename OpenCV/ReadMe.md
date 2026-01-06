# 📷 OpenCV – Image & Video Processing

## 📌 Introduction

**OpenCV (Open Source Computer Vision Library)** is a powerful open-source library used for **computer vision**, **image processing**, and **video analysis**.
It supports multiple programming languages such as **Python**, **C++**, and **Java**, and is widely used in AI, robotics, surveillance, medical imaging, and autonomous systems.

This repository covers **all important OpenCV concepts** related to **images and videos**, with practical examples.

---

## 🛠 Installation

### Install OpenCV using pip (Python)

```bash
pip install opencv-python
```

### Install OpenCV with extra modules

```bash
pip install opencv-contrib-python
```

### Verify Installation

```python
import cv2
print(cv2.__version__)
```

---

## 📂 Project Structure

```text
opencv-project/
│
├── images/
├── videos/
├── outputs/
│
├── image_basics.py
├── video_basics.py
├── image_processing.py
├── video_processing.py
├── object_detection.py
├── face_detection.py
│
└── README.md
```

---

## 🖼️ Image Processing with OpenCV

### 1️⃣ Reading, Displaying & Saving Images

```python
img = cv2.imread("image.jpg")
cv2.imshow("Image", img)
cv2.imwrite("output.jpg", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

**Important Functions**

* `cv2.imread()`
* `cv2.imshow()`
* `cv2.imwrite()`
* `cv2.waitKey()`

---

### 2️⃣ Image Properties

* Shape (Height, Width, Channels)
* Data type

```python
print(img.shape)
print(img.dtype)
```

---

### 3️⃣ Color Spaces

* BGR → RGB
* Grayscale
* HSV
* LAB

```python
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
```

---

### 4️⃣ Image Transformations

* Resize
* Crop
* Rotate
* Flip
* Affine & Perspective Transform

```python
resized = cv2.resize(img, (300, 300))
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
```

---

### 5️⃣ Drawing Functions

* Lines
* Rectangles
* Circles
* Text

```python
cv2.rectangle(img, (50,50), (200,200), (0,255,0), 2)
cv2.putText(img, "OpenCV", (50,40),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)
```

---

### 6️⃣ Image Arithmetic & Bitwise Operations

* Add, Subtract
* Bitwise AND, OR, XOR, NOT

```python
result = cv2.add(img1, img2)
mask = cv2.bitwise_and(img, img, mask=binary_mask)
```

---

### 7️⃣ Image Thresholding

* Binary
* Adaptive
* Otsu Thresholding

```python
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
```

---

### 8️⃣ Blurring & Smoothing

* Gaussian Blur
* Median Blur
* Bilateral Filter

```python
blur = cv2.GaussianBlur(img, (5,5), 0)
```

---

### 9️⃣ Edge Detection

* Sobel
* Laplacian
* Canny Edge Detection

```python
edges = cv2.Canny(gray, 100, 200)
```

---

### 🔟 Contours

* Finding contours
* Drawing contours
* Contour properties

```python
contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
```

---

## 🎥 Video Processing with OpenCV

### 1️⃣ Reading Video from File

```python
cap = cv2.VideoCapture("video.mp4")
```

---

### 2️⃣ Reading from Webcam

```python
cap = cv2.VideoCapture(0)
```

---

### 3️⃣ Displaying Video Frame-by-Frame

```python
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Video", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
```

---

### 4️⃣ Saving Video Output

```python
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("output.avi", fourcc, 20.0, (640,480))
```

---

### 5️⃣ Video Properties

* Frame Width & Height
* FPS
* Frame Count

```python
fps = cap.get(cv2.CAP_PROP_FPS)
```

---

### 6️⃣ Background Subtraction

* MOG2
* KNN

```python
fgbg = cv2.createBackgroundSubtractorMOG2()
mask = fgbg.apply(frame)
```

---

## 🧠 Object Detection Basics

### Haar Cascade (Face Detection)

```python
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
faces = face_cascade.detectMultiScale(gray, 1.3, 5)
```

---

## 🚀 Advanced Topics

* Feature Detection (SIFT, SURF, ORB)
* Template Matching
* Image Pyramids
* Optical Flow
* Morphological Operations
* Camera Calibration
* Object Tracking
* Face Recognition
* Deep Learning with OpenCV DNN

---

## 📚 Useful Resources

* OpenCV Documentation
* OpenCV GitHub
* Computer Vision Courses
* YouTube OpenCV Tutorials

---

## 🤝 Contributing

Feel free to fork this repository and add:

* More examples
* Real-world projects
* Optimization techniques

---

## 📄 License

This project is licensed under the **MIT License**.

---

