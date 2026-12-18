-- =====================================================
-- STEP 1: TABLES CREATE PANNURADHU (DDL)
-- =====================================================

DROP TABLE IF EXISTS borrowings;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS members;

CREATE TABLE books (
    book_id   INTEGER PRIMARY KEY,
    title     VARCHAR(100) NOT NULL,
    author    VARCHAR(100) NOT NULL,
    category  VARCHAR(50),
    copies    INTEGER DEFAULT 1
);

CREATE TABLE members (
    member_id INTEGER PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    phone     VARCHAR(15),
    city      VARCHAR(50)
);

CREATE TABLE borrowings (
    borrow_id   INTEGER PRIMARY KEY,
    book_id     INTEGER NOT NULL,
    member_id   INTEGER NOT NULL,
    borrow_date DATE NOT NULL,
    due_date    DATE NOT NULL,
    return_date DATE,                       -- NULL na innum return pannala
    FOREIGN KEY (book_id)   REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);


-- =====================================================
-- STEP 2: DATA INSERT PANNURADHU (DML)
-- =====================================================

INSERT INTO books (book_id, title, author, category, copies) VALUES
(1, 'Ponniyin Selvan',   'Kalki',              'Fiction',   3),
(2, 'Thirukkural',       'Thiruvalluvar',      'Poetry',    2),
(3, 'Wings of Fire',     'APJ Abdul Kalam',    'Biography', 4),
(4, 'Malgudi Days',      'R.K. Narayan',       'Fiction',   2),
(5, 'Atomic Habits',     'James Clear',        'Self-Help', 3),
(6, 'Sapiens',           'Yuval Noah Harari',  'History',   2);

INSERT INTO members (member_id, name, phone, city) VALUES
(101, 'Arun',    '9876500001', 'Chennai'),
(102, 'Priya',   '9876500002', 'Madurai'),
(103, 'Karthik', '9876500003', 'Coimbatore'),
(104, 'Divya',   '9876500004', 'Chennai'),
(105, 'Ravi',    '9876500005', 'Trichy');

INSERT INTO borrowings (borrow_id, book_id, member_id, borrow_date, due_date, return_date) VALUES
(1, 1, 101, '2026-11-01', '2026-11-15', '2026-11-14'),
(2, 3, 102, '2026-11-05', '2026-11-19', '2026-11-25'),
(3, 5, 101, '2026-11-20', '2026-12-04', NULL),
(4, 3, 103, '2026-11-25', '2026-12-09', NULL),
(5, 2, 104, '2026-12-01', '2026-12-15', NULL),
(6, 1, 105, '2026-12-05', '2026-12-19', NULL),
(7, 3, 104, '2026-12-08', '2026-12-22', NULL);


-- =====================================================
-- STEP 3: QUERIES (DATA-VA EDUKKURADHU)
-- =====================================================

-- Q1: Ella books-um paaru
SELECT * FROM books;

-- Q2: Fiction books mattum
SELECT title, author
FROM books
WHERE category = 'Fiction';

-- Q3: Chennai-la irukra members
SELECT name, phone
FROM members
WHERE city = 'Chennai';

-- Q4: Yaaru endha book borrow pannanga? (JOIN)
SELECT m.name AS member_name,
       b.title AS book_title,
       br.borrow_date,
       br.due_date
FROM borrowings br
JOIN members m ON br.member_id = m.member_id
JOIN books   b ON br.book_id   = b.book_id
ORDER BY br.borrow_date;

-- Q5: Innum return pannaadha books (return_date NULL)
SELECT m.name, b.title, br.due_date
FROM borrowings br
JOIN members m ON br.member_id = m.member_id
JOIN books   b ON br.book_id   = b.book_id
WHERE br.return_date IS NULL;

-- Q6: Overdue books (due date kadandhum return pannala)
-- Note: indha project-la "innaiku" date = 2026-12-13
SELECT m.name, b.title, br.due_date
FROM borrowings br
JOIN members m ON br.member_id = m.member_id
JOIN books   b ON br.book_id   = b.book_id
WHERE br.return_date IS NULL
  AND br.due_date < '2026-12-13';

-- Q7: Evlo times oru book borrow aachu? (GROUP BY + COUNT)
SELECT b.title,
       COUNT(br.borrow_id) AS times_borrowed
FROM books b
JOIN borrowings br ON b.book_id = br.book_id
GROUP BY b.title
ORDER BY times_borrowed DESC;

-- Q8: Oru member evlo books borrow pannanga?
SELECT m.name,
       COUNT(br.borrow_id) AS total_books
FROM members m
JOIN borrowings br ON m.member_id = br.member_id
GROUP BY m.name
ORDER BY total_books DESC;

-- Q9: Category-wise evlo books irukku? (SUM)
SELECT category,
       COUNT(*)    AS total_titles,
       SUM(copies) AS total_copies
FROM books
GROUP BY category;


-- =====================================================
-- STEP 4: UPDATE & DELETE
-- =====================================================

-- Q10: Karthik "Wings of Fire" return pannitaru
UPDATE borrowings
SET return_date = '2026-12-12'
WHERE borrow_id = 4;

-- Q11: Oru member-ah delete pannuradhu
-- (borrowings-la irundha foreign key error varum, so borrowings-la illadha member-ah delete pannuvom)
INSERT INTO members (member_id, name, phone, city) VALUES (106, 'Test User', '9999999999', 'Salem');
DELETE FROM members WHERE member_id = 106;
