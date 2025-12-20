CREATE DATABASE project_tracker;
USE project_tracker;

CREATE TABLE student (
    d_no VARCHAR(10) PRIMARY KEY,
    name VARCHAR(50),
    password VARCHAR(50)
);

CREATE TABLE faculty (
    faculty_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(50),
    password VARCHAR(50)
);

CREATE TABLE admin (
    admin_id VARCHAR(10) PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
);

CREATE TABLE project (
    project_id INT AUTO_INCREMENT PRIMARY KEY,
    student_d_no VARCHAR(10),
    title VARCHAR(100),
    description TEXT,
    file_name VARCHAR(255),
    submission_datetime DATETIME DEFAULT CURRENT_TIMESTAMP,
    mark INT,
    FOREIGN KEY(student_d_no) REFERENCES student(d_no)
);
