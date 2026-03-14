
# Image Cartoonifier using Python and OpenCV

This project converts a real image into a **cartoon-style image** using Python and OpenCV.

## Features

- Upload any image
- Convert to grayscale
- Edge detection
- Bilateral filtering
- Cartoon-style output
- Save the cartoon image

## Install Dependencies

pip install -r requirements.txt

## Run

python cartoonify.py

## Steps Used

1. Convert image to grayscale
2. Apply median blur
3. Detect edges using adaptive threshold
4. Apply bilateral filter for smooth colors
5. Combine edges and colors to create cartoon effect

## Technologies

- Python
- OpenCV
- NumPy
- Matplotlib
- Tkinter
