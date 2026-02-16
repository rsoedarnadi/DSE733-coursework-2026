import psycopg2

conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="changeme",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

conn.commit()

'''
cinemas = [
    # Saudi Arabia
    ('VOX Cinemas – Riyadh Park'),
    ('AMC Cinemas – King Abdullah Financial District'),
    ('Muvi Cinemas – Red Sea Mall'),
    ('VOX Cinemas – Al Nakheel Mall'),
    ('Cinépolis – Dhahran Mall'),
    ('Muvi Cinemas – Mall of Dhahran'),
    ('VOX Cinemas – Mall of Arabia'),

    # United Arab Emirates
    ('VOX Cinemas – Mall of the Emirates'),
    ('Reel Cinemas – Dubai Mall'),
    ('Novo Cinemas – Yas Mall'),
    ('VOX Cinemas – Ibn Battuta Mall'),
    ('Reel Cinemas – City Centre Deira'),
    ('Novo Cinemas – Marina Mall'),
    ('VOX Cinemas – City Centre Ajman'),

    # Oman
    ('VOX Cinemas – Mall of Oman'),
    ('Novo Cinemas – Muscat Grand Mall'),
    ('VOX Cinemas – City Centre Qurum'),
    ('Cinemacity – Oman Avenues Mall'),
    ('Novo Cinemas – Al Araimi Mall'),
    ('VOX Cinemas – Oman Mall')
]


cursor.executemany("""
    INSERT INTO cinemadb.cinema (address)
    VALUES (%s)
""", [(cinema,) for cinema in cinemas])

conn.commit()


import random

halls = []
hall_id = 1

for cinema_id in range(1, 6):
    for _ in range(5):  # 5 halls per cinema
        halls.append((cinema_id, random.randint(50, 300)))

cursor.executemany("""
    INSERT INTO cinemadb.hall (cinema_id, hall_size)
    VALUES (%s, %s)
""", halls)

conn.commit()


for i in range(1, 31):
    cursor.execute("""
        UPDATE cinemadb.cinema
        SET city_id = %s
        WHERE cinema_id = %s
    """, (i, i))

conn.commit()



cursor.executemany("""
    UPDATE cinemadb.cinema SET city_id = %s WHERE cinema_id = %s
""", [(city_id[i], i + 1) for i in range(len(city_id)), range(1, len(city_id) + 1)])




import random
from faker import Faker
fake = Faker()

NUM_CUSTOMERS = 100_000
customers = []

for _ in range(NUM_CUSTOMERS):
    customers.append((
        fake.name(),
        fake.date_of_birth(minimum_age=10, maximum_age=80),
        fake.address(),
        random.choice(['Male', 'Female'])
    ))

cursor.executemany("""
    INSERT INTO cinemadb.customer (customer_name, dob, address, gender)
    VALUES (%s, %s, %s, %s)
""", customers)

conn.commit()



import random

from datetime import date, timedelta

start_date = date(2014, 1, 1)
end_date = date(2026, 12, 31)
days_range = (end_date - start_date).days

showings = []

for _ in range(50_000):
    show_date = start_date + timedelta(days=random.randint(0, days_range))
    show_time = random.choice(['10:00', '14:00', '18:00', '21:00'])

    showings.append((
        show_date,
        show_time,
        random.randint(1, 1010),   # movie_id
        random.randint(1, 35)     # hall_id
    ))

cursor.executemany("""
    INSERT INTO cinemadb.showing (showing_date, showing_time, movie_id, hall_id)
    VALUES (%s, %s, %s, %s)
""", showings)

conn.commit()



import random
from faker import Faker
from datetime import date, timedelta

fake = Faker()
start_date = date(1995, 1, 1)
end_date = date(2025, 12, 31)
days_range = (end_date - start_date).days
genres = ['Action', 'Drama', 'Comedy', 'Romance', 'Sci-Fi', 'Horror', 'Thriller', 'Animation', 'Fantasy', 'Documentary']
countries = ['USA', 'UK', 'France', 'Germany', 'India', 'Japan', 'China', 'Australia', 'Canada', 'Italy']
movies = []

for _ in range(1000):
    release_date = start_date + timedelta(days=random.randint(0, days_range))

    movies.append((
        random.choice(genres),
        release_date,
        round(random.randint(10_000, 500_000_000), -3), 
        random.choice(countries),
        fake.sentence(nb_words=3).rstrip('.')
    ))

cursor.executemany("""
    INSERT INTO cinemadb.movie (genre_id, release_date, movie_cost, country, title)
    VALUES (%s, %s, %s, %s, %s)
""", movies)

conn.commit()


import random
from faker import Faker
from datetime import date, timedelta

fake = Faker()
start_date = date(2014, 1, 1)
end_date = date(2026, 12, 31)
days_range = (end_date - start_date).days

NUM_CUSTOMERS = 100_000
NUM_TRANSACTIONS = 300_000
transactions = []

for _ in range(NUM_TRANSACTIONS):
    transactions.append((
        start_date + timedelta(days=random.randint(0, days_range)),
        fake.time(),
        random.randint(20, 200),
        random.choice(['Card', 'Cash', 'Online']),
        random.randint(21, NUM_CUSTOMERS),
        random.randint(1, 10), 
        random.choice([True, False])
    ))

cursor.executemany("""
    INSERT INTO cinemadb.transactions (
        transaction_date,
        transaction_time,
        total_price,
        pay_method,
        customer_id,
        promotion_id,
        is_online
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
""", transactions)

conn.commit()



import random
from faker import Faker
from tqdm import tqdm

fake = Faker()

TOTAL_TICKETS = 1_000_000
BATCH_SIZE = 10_000
NUM_TRANSACTIONS = 300_000

NUM_SHOWINGS = 50_010

ticket_id = 1

for _ in tqdm(range(TOTAL_TICKETS // BATCH_SIZE)):
    batch = []

    for _ in range(BATCH_SIZE):
        batch.append((
            random.randint(9932, NUM_TRANSACTIONS),
            random.randint(12, NUM_SHOWINGS),
            fake.random_uppercase_letter(),
            random.randint(1, 30),
            round(random.uniform(25, 75), 2)
        ))

    cursor.executemany("""
        INSERT INTO cinemadb.ticket (
            transaction_id,
            showing_id,
            seat_row,
            seat_number,
            price
        )
        VALUES (%s, %s, %s, %s, %s)
    """, batch)

    conn.commit()
'''

import numpy as np

# Execute the query
cursor.execute("SELECT transaction_id, SUM(price) FROM cinemadb.ticket GROUP BY transaction_id;")

# Store all results in a variable
results = np.array(cursor.fetchall())


trans_id = results[:,0]
total_price = results[:,1]
cursor.executemany("""UPDATE cinemadb.transactions SET total_price = %s WHERE transaction_id = %s;""", list(zip(total_price, trans_id)))
conn.commit()


cursor.execute("SELECT movie_id FROM cinemadb.movie;")

movie_ids = cursor.fetchall()

directors = []

for _ in range(1200):
    directors.append((
        fake.name(),
        fake.date_of_birth(minimum_age=10, maximum_age=80),
        random.choice(['Male', 'Female'])
    ))


cursor.executemany("""
    INSERT INTO cinemadb.director (director_name, dob, gender)
    VALUES (%s, %s, %s)
""", directors)

conn.commit()

import random
trans_id = results[:,0]
is_online = results[:,1]

systems = ['Web', 'Mobile App']
browsers = ['Safari', 'Chrome', 'Firefox', 'Edge', 'Opera', 'Other']

for i in range(len(trans_id)):
    if is_online[i] == True:
        cursor.execute("""INSERT INTO cinemadb.online_transaction (transaction_id, online_system, online_browser) VALUES (%s, %s, %s)""", (int(trans_id[i]), random.choice(systems), random.choice(browsers)))
    else:
        cursor.execute("""INSERT INTO cinemadb.offline_transaction (transaction_id, cinema_id) VALUES (%s, %s)""", (int(trans_id[i]), random.choice(cinemas)[0]))
conn.commit()

stars = []

for _ in range(2000):
    stars.append((
        fake.name(),
        fake.date_of_birth(minimum_age=10, maximum_age=80),
        random.choice(['Male', 'Female'])
    ))


cursor.executemany("""
    INSERT INTO cinemadb.star (star_name, dob, gender)
    VALUES (%s, %s, %s)
""", stars)

conn.commit()