import sqlite3
import unittest
from app import queue_health

class QueueHealthTests(unittest.TestCase):
    def test_summary_handles_empty_rows_and_deadlines(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE events(status TEXT, attempts INTEGER, next_attempt_at REAL)')
            self.assertEqual(queue_health(db, now=2)['next_pending_at'], None)
            db.executemany('INSERT INTO events VALUES(?,?,?)',[('pending',1,2),('pending',2,3),('done',4,1)])
            result=queue_health(db, now=2)
            self.assertEqual((result['total'],result['done'],result['due'],result['delayed'],result['attempts']),(3,1,1,1,7))
