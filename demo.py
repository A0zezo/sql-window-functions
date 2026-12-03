"""Window function patterns in SQLite: running totals, ranking, lag/lead, moving averages."""
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE sales(day TEXT, region TEXT, amount REAL);
INSERT INTO sales VALUES
 ('2026-01-01','east',120),('2026-01-01','west',200),('2026-01-02','east',90),
 ('2026-01-02','west',150),('2026-01-03','east',300),('2026-01-03','west',80),
 ('2026-01-04','east',210),('2026-01-04','west',240),('2026-01-05','east',60),
 ('2026-01-05','west',190);
""")

def show(title, sql):
    print(f"-- {title}")
    for row in con.execute(sql):
        print("   ", " | ".join(str(x) for x in row))
    print()

show("running total per region", """
SELECT day, region, amount,
       SUM(amount) OVER (PARTITION BY region ORDER BY day) AS running_total
FROM sales ORDER BY region, day LIMIT 6""")

show("dense rank of days by amount within region", """
SELECT day, region, amount,
       DENSE_RANK() OVER (PARTITION BY region ORDER BY amount DESC) AS rnk
FROM sales ORDER BY region, rnk LIMIT 6""")

show("day-over-day change with LAG", """
SELECT day, region, amount,
       amount - LAG(amount) OVER (PARTITION BY region ORDER BY day) AS delta
FROM sales WHERE region='east' ORDER BY day""")

show("3-row moving average per region", """
SELECT day, region,
       ROUND(AVG(amount) OVER (PARTITION BY region ORDER BY day
             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS moving_avg
FROM sales WHERE region='west' ORDER BY day""")

show("next-day amount with LEAD", """
SELECT day, amount,
       LEAD(amount) OVER (ORDER BY day) AS next_amount
FROM sales WHERE region='east' ORDER BY day""")
