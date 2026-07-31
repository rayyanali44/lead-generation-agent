from dataclasses import dataclass


@dataclass
class Lead:
    name: str
    email: str
    phone: str
    website: str
    location: str