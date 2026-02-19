-- Use the database
USE hireinsight;

-- Drop trigger if exists
DROP TRIGGER IF EXISTS prevent_duplicate_application;

-- Change delimiter
DELIMITER $$

-- Create trigger to prevent duplicate applications
CREATE TRIGGER prevent_duplicate_application
BEFORE INSERT ON applications
FOR EACH ROW
BEGIN
    DECLARE existing_count INT;
    
    -- Check if application already exists
    SELECT COUNT(*) INTO existing_count
    FROM applications
    WHERE student_id = NEW.student_id 
    AND company_id = NEW.company_id;
    
    -- If exists, log and prevent insertion
    IF existing_count > 0 THEN
        -- Log the duplicate attempt
        INSERT INTO duplicate_logs (student_id, company_id, attempted_date)
        VALUES (NEW.student_id, NEW.company_id, NOW());
        
        -- Raise error
        SIGNAL SQLSTATE '45000' 
        SET MESSAGE_TEXT = 'Duplicate application not allowed. You have already applied to this company.';
    END IF;
END$$

-- Reset delimiter
DELIMITER ;

-- Create indexes for better performance
CREATE INDEX idx_student_company ON applications(student_id, company_id);
CREATE INDEX idx_duplicate_logs ON duplicate_logs(student_id, company_id);
CREATE INDEX idx_applied_date ON applications(applied_date);