from flask import Flask, request, render_template, redirect, url_for, send_from_directory
import cv2
import numpy as np
from PIL import Image
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

def detect_jaundice(image_path):
    # Simple jaundice detection based on color analysis
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Assume eye white region (this is simplistic)
    # In real implementation, use eye detection
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    lower_yellow = np.array([20, 50, 50])
    upper_yellow = np.array([40, 255, 255])
    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    yellow_pixels = cv2.countNonZero(mask)
    total_pixels = image.shape[0] * image.shape[1]
    yellow_ratio = yellow_pixels / total_pixels
    
    if yellow_ratio > 0.1:  # Threshold
        return "Jaundice Detected"
    else:
        return "Normal"

def detect_face_condition(image_path):
    # Placeholder for face condition detection
    # In real implementation, use trained model
    return "Detected: Acne"  # Placeholder

def detect_nail_condition(image_path):
    # Placeholder for nail condition detection
    return "Detected: Healthy"  # Placeholder

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    detection_type = request.form['detection_type']
    if file.filename == '':
        return redirect(request.url)
    if file:
        filename = file.filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        if detection_type == 'jaundice':
            result = detect_jaundice(file_path)
        elif detection_type == 'face':
            result = detect_face_condition(file_path)
        elif detection_type == 'nail':
            result = detect_nail_condition(file_path)
        else:
            result = "Unknown detection type"
        
        return render_template('result.html', result=result, image=filename)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)