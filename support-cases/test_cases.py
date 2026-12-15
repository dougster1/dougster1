"""Small, independent examples using fictional data."""
import sqlite3
import unittest
from decimal import Decimal, ROUND_HALF_UP


def apply_stock(stock, item, revision, units):
    previous = stock.get(item)
    if previous is None or revision > previous[0]:
        stock[item] = (revision, units)


def invoice(round_trip_km):
    distance = Decimal(round_trip_km)
    if distance < 0:
        raise ValueError("Distance cannot be negative")
    mileage = (distance / 2 * Decimal("2.25")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return Decimal("40.00") + mileage


class SupportCases(unittest.TestCase):
    def test_delayed_retry(self):
        stock = {}
        for revision, units in [(7, 6), (8, 4), (7, 6), (8, 4)]:
            apply_stock(stock, "sample", revision, units)
        self.assertEqual(stock["sample"], (8, 4))

    def test_revisions_are_per_item(self):
        stock = {}
        apply_stock(stock, "A", 8, 4)
        apply_stock(stock, "B", 1, 0)
        self.assertEqual(stock["B"], (1, 0))

    def test_one_way_charge(self):
        self.assertEqual(invoice("60"), Decimal("107.50"))

    def test_half_cent(self):
        self.assertEqual(invoice("1"), Decimal("41.13"))

    def test_invalid_distance(self):
        with self.assertRaises(ValueError):
            invoice("-1")

    def test_workspace_filter(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("CREATE TABLE reports (id INTEGER PRIMARY KEY, workspace TEXT, status TEXT)")
        db.execute("INSERT INTO reports VALUES (1, 'east', 'complete')")
        status = db.execute("SELECT status FROM reports WHERE id = ?", (1,)).fetchone()
        self.assertEqual(status, ("complete",))
        query = "SELECT id FROM reports WHERE workspace = ? AND status = 'complete'"
        self.assertEqual(db.execute(query, ("west",)).fetchall(), [])
        self.assertEqual(db.execute(query, ("east",)).fetchall(), [(1,)])

