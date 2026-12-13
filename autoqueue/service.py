from autoqueue.models import Booking, TimeSlot


class BookingService:
    def __init__(self) -> None:
        self.slots: dict[str, TimeSlot] = {}
        self.bookings: dict[str, Booking] = {}

    def add_slot(self, slot: TimeSlot) -> None:
        self.slots[slot.slot_id] = slot

    def book_slot(self, booking_id: str, slot_id: str, client_phone: str, car_plate: str) -> Booking:
        slot = self.slots.get(slot_id)
        if slot is None:
            raise ValueError(f"Slot {slot_id} not found")
        if slot.is_booked:
            raise RuntimeError(f"Slot {slot_id} is already booked")

        slot.is_booked = True
        booking = Booking(
            booking_id=booking_id,
            slot_id=slot_id,
            client_phone=client_phone,
            car_plate=car_plate,
        )
        self.bookings[booking_id] = booking
        return booking

    def cancel_booking(self, booking_id: str) -> None:
        booking = self.bookings.pop(booking_id, None)
        if booking and booking.slot_id in self.slots:
            self.slots[booking.slot_id].is_booked = False
