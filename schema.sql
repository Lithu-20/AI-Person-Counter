-- Database Setup Schema
CREATE DATABASE IF NOT EXISTS security_gate;
USE security_gate;

CREATE TABLE IF NOT EXISTS access_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    people_count INT NOT NULL,
    log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);