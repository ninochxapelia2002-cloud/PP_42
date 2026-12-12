
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(120) NOT NULL,
    price NUMERIC(8, 2) NOT NULL,
    published_year INT NOT NULL,
    in_stock BOOLEAN NOT NULL
);

INSERT INTO books (title, author, price, published_year, in_stock) VALUES
('Python for Data Analysis', 'Wes McKinney', 65.00, 2022, TRUE),
('Fluent Python', 'Luciano Ramalho', 72.50, 2022, TRUE),
('Clean Code', 'Robert C. Martin', 45.00, 2008, FALSE),
('Data Science from Scratch', 'Joel Grus', 24.00, 2019, TRUE),
('The Pragmatic Programmer', 'Andrew Hunt', 28.00, 1999, FALSE),
('Database Internals', 'Alex Petrov', 58.00, 2019, TRUE);

SELECT * FROM books;

#1.2
SELECT *
FROM books
WHERE price > 50 AND published_year > 2020;

#1.3

SELECT *
FROM books
WHERE title ILIKE '%Python%' OR title ILIKE '%Data%';

SELECT *
FROM books
WHERE author LIKE 'G%';

SELECT * FROM books WHERE title LIKE '%python%';
SELECT * FROM books WHERE title ILIKE '%python%';


#1.4
UPDATE books
SET price = ROUND(price * 1.10, 2)
WHERE in_stock = TRUE AND price < 30;

SELECT * FROM books WHERE in_stock = TRUE;

#1.5

SELECT *
FROM books
WHERE in_stock = FALSE AND published_year < 2015;


DELETE FROM books
WHERE in_stock = FALSE AND published_year < 2015;

SELECT * FROM books;