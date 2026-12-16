"""
pseudocode:
FUNCTION compute_refined_metric():
    IF list of stored records is empty THEN
        RETURN {"average": 0, "maximum": None}
    END IF

    SET total = sum of all items in stored records
    SET count = number of items in stored records
    SET avg = total / count
    SET max_val = largest item in stored records

    RETURN {"average": avg, "maximum": max_val}
END FUNCTION
"""


class SensorNodeADT:  # Change to LibraryBookADT, SensorNodeADT, or LabGearADT based on D9 mod 3
    def __init__(self, student_id: str, capacity: int, full_name: str) -> None:
        # Refined: Enforced a non-negative capacity so negative values cannot
        # silently create an impossible or confusing buffer limit.
        if capacity < 0:
            raise ValueError("Capacity must be zero or greater.")

        # Refined: Added type hints to clarify expected parameter types while
        # preserving exact attribute names (_data, _capacity, student_id, full_name).
        self._data: list[int | float] = []
        self._capacity: int = capacity
        self.student_id: str = student_id
        self.full_name: str = full_name

    def initialize(self) -> None:
        # Refined: Explicit return annotation (-> None) for clarity; resets the
        # internal record list cleanly to an empty state.
        self._data = []

    def insert_record(self, value: int | float) -> bool:
        # Refined: Preserved the exact overflow message while returning a boolean
        # so callers know whether the record was stored or rejected.
        if len(self._data) < self._capacity:
            self._data.append(value)
            return True

        print("Capacity reached: cannot insert overflow record")
        return False

    def compute_refined_metric(self) -> dict[str, int | float | None]:
        # Refined: Used `if not self._data:` (more Pythonic than `len(...) == 0`)
        # as an early exit when no records are stored.
        if not self._data:
            return {"average": 0, "maximum": None}

        # Refined: Stored `sum(self._data)` in `total` and divided by `len(self._data)`
        # directly, avoiding an extra variable while matching the pseudocode logic.
        total = sum(self._data)
        avg = total / len(self._data)
        max_val = max(self._data)
        return {"average": avg, "maximum": max_val}

    def display_all(self) -> None:
        # Refined: Reused `sum(self._data)` in a single `total` pass so the MOD 97
        # checksum does not traverse `_data` twice.
        total = sum(self._data)
        checksum = total % 97

        print("Name:", self.full_name)
        print("Student ID:", self.student_id)
        print("Checksum:", checksum)
        print("Data:", self._data)
