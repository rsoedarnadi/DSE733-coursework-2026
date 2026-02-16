
--Query 11
SELECT
	ct.name as city,
    SUM(tk.price) AS total_sales
FROM cinemadb.transactions t
JOIN cinemadb.ticket tk ON tk.transaction_id = t.transaction_id
JOIN cinemadb.showing s ON tk.showing_id = s.showing_id
JOIN cinemadb.movie m ON s.movie_id = m.movie_id
JOIN cinemadb.hall h ON s.hall_id = h.hall_id
JOIN cinemadb.cinema cin ON cin.cinema_id = h.cinema_id
JOIN cinemadb.city ct ON ct.city_id = cin.city_id
WHERE EXTRACT(YEAR FROM t.transaction_date)=2018
GROUP BY ct.name;


-- Query 12
WITH sales_under_40 AS (
    SELECT
        m.director,
        m.title,
        SUM(tk.price) AS total_sales
    FROM cinemadb.ticket tk
    JOIN cinemadb.transactions t ON tk.transaction_id = t.transaction_id
    JOIN cinemadb.customer c ON t.customer_id = c.customer_id
    JOIN cinemadb.showing s ON tk.showing_id = s.showing_id
    JOIN cinemadb.movie m ON s.movie_id = m.movie_id
    WHERE AGE(t.transaction_date, c.date_of_birth) < INTERVAL '40 years'
    GROUP BY m.director, m.title
)
SELECT
    director,
    title,
    total_sales,
    RANK() OVER (PARTITION BY director ORDER BY total_sales DESC) AS movie_rank
FROM sales_under_40
ORDER BY director, movie_rank;

-- Query 13
WITH city_browser_transactions AS (
    SELECT
        ci.city_name,
        t.browser,
        COUNT(t.transaction_id) AS num_transactions
    FROM cinemadb.transactions t
    JOIN cinemadb.ticket tk ON t.transaction_id = tk.transaction_id
    JOIN cinemadb.showing s ON tk.showing_id = s.showing_id
    JOIN cinemadb.cinema c ON s.cinema_id = c.cinema_id
    JOIN cinemadb.city ci ON c.city_id = ci.city_id
    WHERE t.channel = 'online'
    GROUP BY ci.city_name, t.browser
)
SELECT
    city_name,
    browser,
    num_transactions,
    RANK() OVER (
        PARTITION BY city_name
        ORDER BY num_transactions DESC
    ) AS browser_rank
FROM city_browser_transactions
ORDER BY city_name, browser_rank;


-- Query 14
SELECT
    title,
    gender,
    num_tickets
FROM (
    SELECT
        m.title AS title,
        c.gender AS gender,
        COUNT(tk.ticket_id) AS num_tickets,
        ROW_NUMBER() OVER (
            PARTITION BY c.gender
            ORDER BY COUNT(tk.ticket_id) DESC
        ) AS rn
    FROM cinemadb.transactions t
    JOIN cinemadb.customer c
      ON t.customer_id = c.customer_id
    JOIN cinemadb.ticket tk
      ON tk.transaction_id = t.transaction_id
    JOIN cinemadb.showing s
      ON tk.showing_id = s.showing_id
    JOIN cinemadb.movie m
      ON s.movie_id = m.movie_id
    GROUP BY m.title, c.gender
) ranked
WHERE rn <= 10
ORDER BY gender, num_tickets DESC;

-- Query 15
WITH cinema_sales AS (
    SELECT
        ci.city_name,
        c.cinema_id,
        COUNT(tk.ticket_id) AS tickets_sold
    FROM cinemadb.ticket tk
    JOIN cinemadb.showing s ON tk.showing_id = s.showing_id
    JOIN cinemadb.cinema c ON s.cinema_id = c.cinema_id
    JOIN cinemadb.city ci ON c.city_id = ci.city_id
    WHERE EXTRACT(YEAR FROM s.showing_date) BETWEEN 2014 AND 2018
    GROUP BY ci.city_name, c.cinema_id
)
SELECT city_name, cinema_id, tickets_sold
FROM (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY city_name ORDER BY tickets_sold DESC) AS rn
    FROM cinema_sales
) ranked
WHERE rn <= 5
ORDER BY city_name, tickets_sold DESC;

-- Query 16
WITH weekly_sales AS (
    SELECT
        DATE_TRUNC('week', t.transaction_date) AS week,
        SUM(tk.price) AS total_sales
    FROM cinemadb.ticket tk
    JOIN cinemadb.transactions t ON tk.transaction_id = t.transaction_id
    WHERE EXTRACT(YEAR FROM t.transaction_date) = 2018
    GROUP BY week
)
SELECT
    week,
    AVG(total_sales) OVER (
        ORDER BY week
        ROWS BETWEEN 7 PRECEDING AND CURRENT ROW
    ) AS moving_avg_8_weeks
FROM weekly_sales
ORDER BY week;

-- Query 17
WITH weekly_sales AS (
    SELECT
        DATE_TRUNC('week', t.transaction_date) AS week,
        SUM(tk.price) AS total_sales
    FROM cinemadb.ticket tk
    JOIN cinemadb.transactions t ON tk.transaction_id = t.transaction_id
    WHERE EXTRACT(YEAR FROM t.transaction_date) = 2018
    GROUP BY week
),
moving_avg AS (
    SELECT
        week,
        AVG(total_sales) OVER (
            ORDER BY week
            ROWS BETWEEN 3 PRECEDING AND CURRENT ROW
        ) AS avg_4_weeks
    FROM weekly_sales
)
SELECT *
FROM moving_avg
ORDER BY avg_4_weeks DESC
LIMIT 3;

-- Query 18
WITH weekly_city_sales AS (
    SELECT
        ci.city_name,
        DATE_TRUNC('week', t.transaction_date) AS week,
        SUM(tk.price) AS total_sales
    FROM cinemadb.ticket tk
    JOIN cinemadb.transactions t ON tk.transaction_id = t.transaction_id
    JOIN cinemadb.showing s ON tk.showing_id = s.showing_id
    JOIN cinemadb.cinema c ON s.cinema_id = c.cinema_id
    JOIN cinemadb.city ci ON c.city_id = ci.city_id
    WHERE EXTRACT(YEAR FROM t.transaction_date) BETWEEN 2010 AND 2018
    GROUP BY ci.city_name, week
),
moving_avg AS (
    SELECT
        city_name,
        week,
        AVG(total_sales) OVER (
            PARTITION BY city_name
            ORDER BY week
            ROWS BETWEEN 3 PRECEDING AND CURRENT ROW
        ) AS avg_4_weeks
    FROM weekly_city_sales
)
SELECT city_name, MAX(avg_4_weeks) AS max_4_week_avg
FROM moving_avg
GROUP BY city_name
ORDER BY max_4_week_avg DESC;


