-- Use the database
USE hireinsight;

-- Insert sample students
INSERT INTO students (name, email, password, skills) VALUES
('John Doe', 'john@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj2N/LH.example', 'Python, Java, SQL, JavaScript'),
('Jane Smith', 'jane@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj2N/LH.example', 'HTML, CSS, JavaScript, React'),
('Bob Wilson', 'bob@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj2N/LH.example', 'Python, Data Science, Machine Learning, SQL'),
('Alice Brown', 'alice@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj2N/LH.example', 'Java, Spring, Hibernate, SQL'),
('Charlie Davis', 'charlie@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj2N/LH.example', 'C++, Python, Algorithms, Data Structures');

-- Insert sample applications
INSERT INTO applications (student_id, company_id, status) VALUES
(1, 1, 'Applied'),
(1, 2, 'Shortlisted'),
(2, 3, 'Applied'),
(3, 1, 'Rejected'),
(4, 4, 'Applied'),
(5, 5, 'Selected');

-- Note: The passwords above are hashed version of 'password123'
-- You'll need to generate proper hashes using Flask-Bcrypt