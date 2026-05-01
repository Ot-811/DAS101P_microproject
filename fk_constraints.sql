ALTER TABLE Manager
ADD CONSTRAINT fk_manager_employee
FOREIGN KEY (employee_id)
REFERENCES Employee(employee_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Staff
ADD CONSTRAINT fk_staff_employee
FOREIGN KEY (employee_id)
REFERENCES Employee(employee_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Assignment
ADD CONSTRAINT fk_assignment_employee
FOREIGN KEY (employee_id)
REFERENCES Employee(employee_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Assignment
ADD CONSTRAINT fk_assignment_shift
FOREIGN KEY (shift_id)
REFERENCES Shift(shift_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Attendance
ADD CONSTRAINT fk_attendance_employee
FOREIGN KEY (employee_id)
REFERENCES Employee(employee_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Attendance
ADD CONSTRAINT fk_attendance_shift
FOREIGN KEY (shift_id)
REFERENCES Shift(shift_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Attendance
MODIFY attendance_id INT AUTO_INCREMENT;
