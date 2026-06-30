-- QR Driver Document Verification System - Database Schema

CREATE TABLE IF NOT EXISTS officers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    badge_id VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS drivers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    reference_id VARCHAR(36) UNIQUE NOT NULL,   -- UUID encoded in the QR code
    full_name VARCHAR(150) NOT NULL,
    phone_number VARCHAR(20),
    address VARCHAR(255),
    photo_path VARCHAR(255),
    date_registered TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    registered_by INT,
    FOREIGN KEY (registered_by) REFERENCES officers(id)
);

CREATE TABLE IF NOT EXISTS driver_license (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    license_class VARCHAR(10),                  -- e.g. Class B, Class C
    date_issued DATE,
    date_expiry DATE,
    status VARCHAR(20) DEFAULT 'Active',         -- Active, Suspended, Revoked
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS vehicle_particulars (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT NOT NULL,
    plate_number VARCHAR(20) NOT NULL,
    vehicle_make VARCHAR(50),
    vehicle_model VARCHAR(50),
    vehicle_color VARCHAR(30),
    chassis_number VARCHAR(50),
    date_issued DATE,
    date_expiry DATE,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS road_worthiness (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT NOT NULL,
    certificate_number VARCHAR(50) UNIQUE NOT NULL,
    date_issued DATE,
    date_expiry DATE,
    inspection_center VARCHAR(100),
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS insurance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT NOT NULL,
    policy_number VARCHAR(50) UNIQUE NOT NULL,
    provider_name VARCHAR(100),
    policy_type VARCHAR(50),                     -- Third Party, Comprehensive
    date_issued DATE,
    date_expiry DATE,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS scan_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT,
    scanned_by INT,
    scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    location_note VARCHAR(150),
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE SET NULL,
    FOREIGN KEY (scanned_by) REFERENCES officers(id) ON DELETE SET NULL
);
