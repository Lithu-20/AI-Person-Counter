import cv2
import numpy as np
import time
import webbrowser
import os
from flask import Flask, render_template, Response, jsonify

# Flask Configuration
base_dir = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(base_dir, 'templates')
app = Flask(__name__, template_folder=template_dir)

# State Variables
current_people_count = 0
last_db_log_time = time.time()
db = None

# Safe Database Connection Block
try:
    import mysql.connector
    db = mysql.connector.connect(
        host="localhost", 
        user="root", 
        password="", 
        database="security_gate"
    )
    cursor = db.cursor()
    print("[SUCCESS] XAMPP MySQL Database Linked!")
except Exception as e:
    print(f"[WARNING] Running without Database Sync: {e}")

# Load AI Network Files Safely
prototxt_path = os.path.join(base_dir, "MobileNetSSD_deploy.prototxt")
model_path = os.path.join(base_dir, "MobileNetSSD_deploy.caffemodel")

if os.path.exists(prototxt_path) and os.path.exists(model_path):
    net = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)
else:
    print("[ERROR] Model files missing! Place MobileNetSSD files in the folder.")

CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair", "cow", "diningtable", "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "sofa", "train", "tvmonitor"]

def generate_frames():
    global current_people_count, last_db_log_time
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret: 
            break

        (h, w) = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 0.007843, (300, 300), 127.5)
        net.setInput(blob)
        detections = net.forward()

        temp_count = 0

        for i in range(0, detections.shape[2]):
            confidence = detections[0, 0, i, 2]
            if confidence > 0.60: 
                class_idx = int(detections[0, 0, i, 1])
                if CLASSES[class_idx] == "person":
                    temp_count += 1
                    box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                    (startX, startY, endX, endY) = box.astype("int")
                    cv2.rectangle(frame, (startX, startY), (endX, endY), (16, 185, 129), 2)

        current_people_count = temp_count

        # Safe DB Sync Loop
        if db and (time.time() - last_db_log_time >= 5):
            try:
                cursor.execute("INSERT INTO access_logs (people_count) VALUES (%s)", (current_people_count,))
                db.commit()
                last_db_log_time = time.time()
            except Exception:
                pass

        ret, buffer = cv2.imencode('.jpg', frame)
        yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

    cap.release()

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/video_feed')
def video_feed(): 
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/count')
def api_count(): 
    return jsonify({'current_count': current_people_count})

if __name__ == '__main__':
    webbrowser.open("http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=False)