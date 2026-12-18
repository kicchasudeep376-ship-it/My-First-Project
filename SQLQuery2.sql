





CREATE TABLE Students (
    StudentID INT PRIMARY KEY IDENTITY(1,1),
    FullName NVARCHAR(100),
    RollNumber NVARCHAR(50),
    DOB DATE,
    Email NVARCHAR(100),
    Phone NVARCHAR(15),
    Department NVARCHAR(50)
);

create database register
use register

INSERT INTO Students (FullName, RollNumber, DOB, Email, Phone, Department)
VALUES ('Iranna Suggi', 'R001', '2000-01-01', 'iranna@example.com', '9876543210', 'Mechanical');

SELECT * FROM Students;

