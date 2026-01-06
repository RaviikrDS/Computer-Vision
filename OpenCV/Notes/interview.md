# **OpenCV Interview Questions & Answers**

---

## Beginner Level (Fundamentals)

### 1. What is OpenCV?

OpenCV (Open Source Computer Vision Library) is an open-source library used for **image processing, video processing, computer vision, and machine learning**, optimized for real-time applications.

---

### 2. Which programming languages does OpenCV support?

* Python
* C++
* Java
* MATLAB (via bindings)

---

### 3. How does OpenCV read and display an image?

* `cv2.imread()` → Reads image
* `cv2.imshow()` → Displays image
* `cv2.waitKey()` → Waits for key press
* `cv2.destroyAllWindows()` → Closes windows

---

### 4. What is the default color format in OpenCV?

**BGR (Blue, Green, Red)** — not RGB.

---

### 5. What is a pixel?

A pixel is the **smallest unit of an image**, containing intensity or color information.

---

### 6. What does `cv2.waitKey(0)` do?

It waits **indefinitely** for a keyboard event before closing the window.

---

### 7. Difference between `opencv-python` and `opencv-contrib-python`?

* `opencv-python` → Core modules
* `opencv-contrib-python` → Core + extra modules (SIFT, SURF, tracking, etc.)

---

## 🟡 Intermediate Level (Image Processing)

### 8. What is grayscale conversion?

Converting a color image into a **single-channel intensity image** using:

```python
cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
```

---

### 9. What are image channels?

* Grayscale → 1 channel
* RGB/BGR → 3 channels
* RGBA → 4 channels

---

### 10. What is thresholding?

Thresholding converts an image into **binary form** based on a threshold value.

Types:

* Binary
* Adaptive
* Otsu’s Thresholding

---

### 11. Difference between global and adaptive thresholding?

| Global Threshold      | Adaptive Threshold            |
| --------------------- | ----------------------------- |
| Single threshold      | Threshold varies              |
| Sensitive to lighting | Works well in uneven lighting |

---

### 12. What is blurring and why is it used?

Blurring reduces **noise and details** in an image.

Common methods:

* Gaussian Blur
* Median Blur
* Bilateral Filter

---

### 13. What is edge detection?

Finding **object boundaries** in an image.

Popular algorithms:

* Sobel
* Laplacian
* Canny

---

### 14. What is Canny edge detection?

A **multi-stage edge detection algorithm** that:

1. Reduces noise
2. Finds intensity gradients
3. Applies non-maximum suppression
4. Uses hysteresis thresholding

---

### 15. What are contours?

Contours are **continuous curves** representing object boundaries.

Used for:

* Shape detection
* Object counting
* Size measurement

---

### 16. Difference between contour and edge?

| Edge         | Contour         |
| ------------ | --------------- |
| Pixel-level  | Object-level    |
| Local change | Closed boundary |

---

## 🔵 Video Processing Questions

### 17. How do you read a video in OpenCV?

Using `cv2.VideoCapture()`.

---

### 18. How do you access a webcam?

```python
cap = cv2.VideoCapture(0)
```

---

### 19. How do you get video FPS?

```python
cap.get(cv2.CAP_PROP_FPS)
```

---

### 20. What is a video frame?

A **single image** in a sequence of images forming a video.

---

### 21. How do you save a video in OpenCV?

Using `cv2.VideoWriter()` with codec, FPS, and frame size.

---

### 22. What is background subtraction?

Technique to **separate moving objects from static background**.

Algorithms:

* MOG
* MOG2
* KNN

---

## 🟣 Object Detection & Features

### 23. What is Haar Cascade?

A **machine-learning-based object detection** method using Haar-like features (commonly for face detection).

---

### 24. Difference between Haar Cascade and HOG?

| Haar                  | HOG            |
| --------------------- | -------------- |
| Faster                | More accurate  |
| Light features        | Gradient-based |
| Sensitive to lighting | Robust         |

---

### 25. What is feature detection?

Identifying **distinct points** in an image that can be matched.

Examples:

* SIFT
* SURF
* ORB

---

### 26. Why is ORB preferred over SIFT?

* ORB is **free**
* Faster
* Works well for real-time applications

---

## 🔴 Advanced & Conceptual Questions

### 27. What is morphological operation?

Operations that process images based on **shape**.

Types:

* Erosion
* Dilation
* Opening
* Closing

---

### 28. What is optical flow?

Technique to estimate **motion between frames**.

Types:

* Sparse (Lucas-Kanade)
* Dense (Farneback)

---

### 29. What is image pyramid?

Multi-scale image representation used in:

* Object detection
* Image blending

---

### 30. How does OpenCV support deep learning?

Using the **DNN module**, OpenCV can load:

* TensorFlow models
* ONNX models
* Caffe models
* Darknet (YOLO)

---

### 31. Difference between traditional CV and deep learning?

| Traditional CV  | Deep Learning      |
| --------------- | ------------------ |
| Manual features | Automatic features |
| Less data       | Large data         |
| Faster setup    | Higher accuracy    |

---

## 🧪 Practical Coding Questions

### 32. How do you convert BGR to RGB?

```python
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
```

---

### 33. How do you draw a bounding box?

```python
cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)
```

---

### 34. How do you detect faces in a video?

1. Capture video
2. Convert frame to grayscale
3. Apply Haar Cascade
4. Draw rectangles

---

### 35. How do you improve OpenCV performance?

* Resize frames
* Use grayscale
* Avoid loops
* Use ROI
* Enable multithreading
* Use GPU (CUDA)

---

## 🧠 Scenario-Based Questions

### 36. How would you handle low-light images?

* Histogram equalization
* CLAHE
* Noise reduction
* Adaptive thresholding

---

### 37. How do you detect moving objects in CCTV footage?

* Background subtraction
* Contours
* Tracking algorithms

---

### 38. How would you build a face recognition system?

* Face detection
* Feature extraction
* Model training
* Prediction
* Validation

---

### 39. How do you count objects in an image?

* Thresholding
* Morphology
* Contour detection
* Area filtering

---

### 40. What are common OpenCV project ideas?

* Face detection system
* Motion detector
* License plate recognition
* Object tracker
* Document scanner
* QR code reader

---
