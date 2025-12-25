 3. INSERTING SAMPLE DATA

-- Admin
INSERT INTO admin (username, password) VALUES ('admin1', 'pass123');

-- Faculty (2 Faculties)
INSERT INTO faculty (faculty_id, name, password) VALUES 
('f01', 'Dr. Arul', 'pass123'),
('f02', 'Prof. Priya', 'pass123');

-- Students for Faculty f01 (5 Records)
INSERT INTO students (d_no, name, password, faculty_id) VALUES 
('23ubc510', 'Viswa', 'pass123', 'f01'),
('23ubc511', 'Rahul', 'pass123', 'f01'),
('23ubc512', 'Sneha', 'pass123', 'f01'),
('23ubc513', 'John', 'pass123', 'f01'),
('23ubc514', 'Ananya', 'pass123', 'f01');

-- Students for Faculty f02 (5 Records)
INSERT INTO students (d_no, name, password, faculty_id) VALUES 
('23ubc520', 'Karthik', 'pass123', 'f02'),
('23ubc521', 'Meera', 'pass123', 'f02'),
('23ubc522', 'Suresh', 'pass123', 'f02'),
('23ubc523', 'Divya', 'pass123', 'f02'),
('23ubc524', 'Arjun', 'pass123', 'f02');

-- Initialize Marks for all 10 students (Setting some sample scores)
-- Note: Math: (Mid+End) + (Assig+Test+Jostel+Lib)
INSERT INTO marks (d_no, mid_sem, end_sem, assignment, test, jostel, library_assignment) VALUES 
('23ubc510', 25, 25, 8, 7, 12, 4), -- Total 81 (Eligible)
('23ubc511', 10, 10, 5, 5, 5, 2),  -- Total 37 (Not Eligible)
('23ubc512', 20, 20, 9, 8, 14, 5), -- Total 76 (Eligible)
('23ubc513', 15, 12, 4, 3, 2, 1),  -- Total 37 (Not Eligible)
('23ubc514', 28, 27, 10, 10, 15, 5),-- Total 95 (Eligible)
('23ubc520', 20, 20, 7, 7, 10, 3), -- Total 67 (Eligible)
('23ubc521', 5, 5, 2, 2, 5, 1),    -- Total 20 (Not Eligible)
('23ubc522', 22, 21, 8, 8, 12, 4), -- Total 75 (Eligible)
('23ubc523', 12, 10, 5, 5, 10, 2), -- Total 44 (Eligible)
('23ubc524', 18, 18, 6, 6, 8, 3);  -- Total 59 (Eligible)

INSERT INTO feedback (d_no, feedback, assignment_marks) VALUES 
('23ubc510', 'Excellent work on the component tracker logic. Keep it up!', 8),
('23ubc512', 'Good effort, but there is room for improvement in code structure.', 7),
('23ubc514', 'Outstanding performance! Your project exceeded expectations.', 10),
('23ubc520', 'Satisfactory work, but consider optimizing your database queries.', 6),
('23ubc522', 'Well done! Your UI design is user-friendly and intuitive.', 8),
('23ubc523', 'Average performance. Focus more on backend functionality.', 5),
('23ubc524', 'Good job! However, pay attention to code comments and documentation.', 7);