-- Create database
CREATE DATABASE IF NOT EXISTS hireinsight;
USE hireinsight;

-- Students table
CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(200) NOT NULL,
    skills TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Companies table
CREATE TABLE IF NOT EXISTS companies (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    package DECIMAL(10,2),
    required_skills TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Applications table
CREATE TABLE IF NOT EXISTS applications (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    company_id INT NOT NULL,
    status VARCHAR(50) DEFAULT 'Applied',
    applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
    UNIQUE KEY unique_application (student_id, company_id)
);

-- Duplicate logs table
CREATE TABLE IF NOT EXISTS duplicate_logs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    company_id INT,
    attempted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample companies
INSERT INTO companies (name, description, package, required_skills) VALUES
('Google', 'Tech giant specializing in internet services', 2500000, 'Python, Java, Data Structures, Algorithms, System Design'),
('Microsoft', 'Multinational technology corporation', 2200000, 'C#, .NET, Azure, SQL, JavaScript'),
('Amazon', 'E-commerce and cloud computing company', 2100000, 'Java, AWS, Distributed Systems, SQL, Python'),
('Meta', 'Social media and technology company', 2400000, 'Python, React, PHP, System Design, JavaScript'),
('Apple', 'Consumer electronics and software company', 2300000, 'Swift, iOS, macOS, C++, Objective-C'),
('Infosys', 'Global consulting and IT services', 650000, 'Java, SQL, Web Technologies, Python'),
('TCS', 'IT services and consulting company', 700000, 'Java, SQL, .NET, Web Development'),
('Wipro', 'IT consulting and services', 600000, 'Python, Java, SQL, Web Technologies');