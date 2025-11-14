-- Useful SQL queries for the Student Result Management System
-- 1. Top 5 students by average marks (across all subjects)
SELECT s.id, s.roll, s.name, AVG(m.marks) AS avg_marks
FROM students s JOIN marks m ON s.id = m.student_id
GROUP BY s.id ORDER BY avg_marks DESC LIMIT 5;

-- 2. Topper per semester
SELECT t.student_id, st.name, t.semester, t.avg_marks FROM (
  SELECT student_id, semester, AVG(marks) AS avg_marks,
  RANK() OVER (PARTITION BY semester ORDER BY AVG(marks) DESC) rk
  FROM marks GROUP BY student_id, semester
) t JOIN students st ON t.student_id = st.id WHERE t.rk = 1;

-- 3. Students who failed (marks < 35) in any subject
SELECT DISTINCT student_id FROM marks WHERE marks < 35;

-- 4. Average marks per subject
SELECT subj.name, AVG(m.marks) avg_marks FROM marks m JOIN subjects subj ON m.subject_id = subj.id GROUP BY subj.id;

-- 5. Count of students per department
SELECT department, COUNT(*) FROM students GROUP BY department;
