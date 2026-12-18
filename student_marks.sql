-- STEP 1: TABLE CREATE PANNURADHU
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name       VARCHAR(50) NOT NULL,
    city       VARCHAR(50),
    tamil      INTEGER,
    english    INTEGER,
    maths      INTEGER
);


-- STEP 2: DATA INSERT PANNURADHU
INSERT INTO students (student_id, name, city, tamil, english, maths) VALUES
(1, 'Arun',    'Chennai',    85, 78, 92),
(2, 'Priya',   'Madurai',    90, 88, 95),
(3, 'Karthik', 'Coimbatore', 60, 55, 48),
(4, 'Divya',   'Chennai',    75, 82, 70),
(5, 'Ravi',    'Trichy',     45, 38, 52),
(6, 'Meena',   'Salem',      88, 91, 79);


-- STEP 3: DATA-VA PAARKKURADHU (SELECT)

-- Q1: Ella students-um
SELECT * FROM students;

-- Q2: Name and city mattum
SELECT name, city FROM students;

-- Q3: Chennai students mattum
SELECT name, maths
FROM students
WHERE city = 'Chennai';

-- Q4: Maths-la 80-ku mela vaangunavanga
SELECT name, maths
FROM students
WHERE maths > 80;

-- Q5: Total marks (3 subjects kooti)
SELECT name,
       tamil + english + maths AS total
FROM students;

-- Q6: Total-la high to low (rank list)
SELECT name,
       tamil + english + maths AS total
FROM students
ORDER BY total DESC;

-- Q7: First rank vaangunavar yaaru?
SELECT name,
       tamil + english + maths AS total
FROM students
ORDER BY total DESC
LIMIT 1;

-- Q8: Summary: count, average, highest, lowest
SELECT COUNT(*)   AS total_students,
       AVG(maths) AS avg_maths,
       MAX(maths) AS highest_maths,
       MIN(maths) AS lowest_maths
FROM students;

-- Q9: Pass / Fail (ella subject-layum 40 or adhukku mela irundha Pass)
SELECT name,
       CASE
           WHEN tamil >= 40 AND english >= 40 AND maths >= 40 THEN 'Pass'
           ELSE 'Fail'
       END AS result
FROM students;


-- STEP 4: DATA-VA MAATHURADHU

-- Q10: Pudhu student add pannuradhu
INSERT INTO students (student_id, name, city, tamil, english, maths)
VALUES (7, 'Suresh', 'Erode', 70, 65, 80);

-- Q11: Ravi-oda English mark 38 illa, 45 nu correct pannuradhu
UPDATE students
SET english = 45
WHERE name = 'Ravi';

-- Q12: Suresh-ah delete pannuradhu
DELETE FROM students
WHERE student_id = 7;
