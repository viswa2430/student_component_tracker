-- 1. DATABASE INITIALIZATION
CREATE DATABASE student_component_tracker;
USE student_component_tracker;

-- 2. TABLE STRUCTURES
CREATE TABLE faculty (
    faculty_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE students (
    d_no VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    faculty_id VARCHAR(50),
    FOREIGN KEY (faculty_id) REFERENCES faculty(faculty_id) ON DELETE SET NULL
);

CREATE TABLE marks (
    d_no VARCHAR(50) PRIMARY KEY,
    mid_sem INT DEFAULT 0,          -- Max 30
    end_sem INT DEFAULT 0,          -- Max 30
    assignment INT DEFAULT 0,       -- Max 10
    test INT DEFAULT 0,             -- Max 10
    jostel INT DEFAULT 0,           -- Max 15
    library_assignment INT DEFAULT 0, -- Max 5
    FOREIGN KEY (d_no) REFERENCES students(d_no) ON DELETE CASCADE
);

CREATE TABLE submissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    d_no VARCHAR(50) UNIQUE,
    file_path VARCHAR(255),
    submitted_on DATETIME,
    FOREIGN KEY (d_no) REFERENCES students(d_no) ON DELETE CASCADE
);

CREATE TABLE admin (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE feedback (
    d_no VARCHAR(50) PRIMARY KEY,
    feedback TEXT,
    assignment_marks INT DEFAULT 0,
    FOREIGN KEY (d_no) REFERENCES students(d_no) ON DELETE CASCADE
);