from dataclasses import dataclass


@dataclass
class TimeSlot:
    slot_id: str
    service_name: str
    time_label: str
    is_booked: bool = False


@dataclass
class Booking:
    booking_id: str
    slot_id: str
    client_phone: str
    car_plate: str
