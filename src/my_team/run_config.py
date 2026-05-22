"""Product brief and artifact names passed into the crew at kickoff."""

from pathlib import Path

OUTPUT_DIR = Path("deliverables")
TARGET_MODULE = "membership.py"
TARGET_CLASS = "StudioMember"

PRODUCT_BRIEF = """
A boutique fitness studio needs a lightweight in-memory membership system.

Members register with a unique member_id and display name.
Each member has a tier: "basic" (4 classes/month) or "premium" (12 classes/month).

The system must:
- Let members book a class session (class_id, scheduled_at as ISO datetime string).
- Let members cancel a booking they actually hold.
- Track monthly usage and reset counts when the calendar month changes (use scheduled_at month).
- List upcoming bookings for a member, sorted by scheduled_at.
- Report how many classes remain this month for their tier.
- Reject booking when monthly limit is reached, when the class is at capacity, or when the member
  already holds a booking for the same class_id and scheduled_at slot.
- Reject cancellation when no matching booking exists.

Provide a helper get_class_capacity(class_id) returning fixed capacities for test classes:
  PILATES-101 -> 8, YOGA-FLOW -> 15, SPIN-45 -> 10
"""


def kickoff_inputs() -> dict[str, str]:
    return {
        "requirements": PRODUCT_BRIEF.strip(),
        "module_name": TARGET_MODULE,
        "class_name": TARGET_CLASS,
    }
