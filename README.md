# Real-Time AI Person Counter

A computer vision application built with Python, OpenCV, and Flask that tracks occupancy density using a MobileNet-SSD neural network model and logs real-time entries to a MySQL database backend.

## 🛠️ Tech Stack
- **Backend:** Python, Flask
- **Machine Learning:** OpenCV DNN (MobileNet-SSD)
- **Database:** MySQL / XAMPP
- **Frontend:** HTML5, CSS3 (Modern Dark Dashboard Layout)

## 🚀 Local Run Instructions
1. Open XAMPP and start **Apache** and **MySQL**.
2. Import the `schema.sql` database file via phpMyAdmin.
3. Open a terminal in the project directory and run:
   ```bash
   python counter.py