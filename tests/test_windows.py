import sqlite3, subprocess, sys, os, pytest

@pytest.fixture(scope="module")
def con():
    c = sqlite3.connect(":memory:")
    c.executescript("""
    CREATE TABLE t(g TEXT, x INT);
    INSERT INTO t VALUES ('a',10),('a',20),('a',30),('b',5),('b',15);
    """)
    yield c

def test_running_total(con):
    rows = con.execute("SELECT g, x, SUM(x) OVER (PARTITION BY g ORDER BY x) rt FROM t ORDER BY g, x").fetchall()
    assert [r[2] for r in rows] == [10, 30, 60, 5, 20]

def test_lag(con):
    rows = con.execute("SELECT x - LAG(x) OVER (ORDER BY x) d FROM t WHERE g='a' ORDER BY x").fetchall()
    assert rows[1:] == [(10,), (10,)] and rows[0] == (None,)

def test_dense_rank_ties(con):
    con.execute("INSERT INTO t VALUES ('c', 7)"); con.execute("INSERT INTO t VALUES ('c', 7)")
    rows = con.execute("SELECT x, DENSE_RANK() OVER (ORDER BY x DESC) r FROM t WHERE g='c'").fetchall()
    assert rows == [(7, 1), (7, 1)]

def test_moving_avg(con):
    rows = con.execute("""SELECT ROUND(AVG(x) OVER (ORDER BY x ROWS BETWEEN 1 PRECEDING AND CURRENT ROW),1)
                          FROM t WHERE g='a' ORDER BY x""").fetchall()
    assert rows == [(10.0,), (15.0,), (25.0,)]

def test_demo_runs_clean():
    demo = os.path.join(os.path.dirname(__file__), "..", "demo.py")
    out = subprocess.run([sys.executable, demo], capture_output=True, text=True)
    assert out.returncode == 0 and "running total" in out.stdout
