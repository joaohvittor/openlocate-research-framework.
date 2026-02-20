"""
Domain entities represent structured case metadata.

IMPORTANT:
This module does NOT implement database storage.
It only defines data models for controlled environments.
"""

from dataclasses import dataclass

@dataclass
class MissingPersonCase:
    case_id: str
    age_at_disappearance: int
    estimated_current_age: int
    last_known_city: str
    authorized_institution: str
    investigation_reference: str