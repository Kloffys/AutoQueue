import unittest

from autoqueue.models import TimeSlot
from autoqueue.service import BookingService


class BookingServiceTests(unittest.TestCase):
    def test_prevent_double_booking(self) -> None:
        service = BookingService()
        service.add_slot(TimeSlot("s1", "Tire change", "14:00"))
        service.book_slot("b1", "s1", "+380501112233", "AX1234BC")

        with self.assertRaises(RuntimeError):
            service.book_slot("b2", "s1", "+380679998877", "AX5678DE")


if __name__ == "__main__":
    unittest.main()
