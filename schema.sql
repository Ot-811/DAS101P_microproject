CREATE TABLE Employee (
employee_id INT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
phone VARCHAR(15) UNIQUE
);

CREATE TABLE Manager (
employee_id INT PRIMARY KEY
);

CREATE TABLE Staff (
employee_id INT PRIMARY KEY,
role VARCHAR(50) NOT NULL
);

CREATE TABLE Shift (
shift_id INT PRIMARY KEY,
date DATE NOT NULL,
start_time TIME NOT NULL,
end_time TIME NOT NULL,
CHECK (start_time < end_time)
);

CREATE TABLE Attendance (
attendance_id INT PRIMARY KEY,
status VARCHAR(10) NOT NULL CHECK (status IN ('Present', 'Absent', 'Late')),
check_in_time TIME,
check_out_time TIME
);

CREATE TABLE Assignment (
employee_id INT NOT NULL,
shift_id INT NOT NULL,
PRIMARY KEY (employee_id, shift_id)
);

ALTER TABLE Attendance
ADD COLUMN employee_id INT NOT NULL,
ADD COLUMN shift_id INT NOT NULL;
