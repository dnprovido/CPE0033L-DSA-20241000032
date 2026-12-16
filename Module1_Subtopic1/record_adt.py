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
    def __init__(self, student_id, capacity, full_name):
        self._data = []
        self._capacity = capacity
        self.student_id = student_id
        self.full_name = full_name

    def initialize(self):
        self._data = []

    def insert_record(self, value):
        if len(self._data) < self._capacity:
            self._data.append(value)
        else:
            print("Capacity reached: cannot insert overflow record")

    def compute_refined_metric(self):
        if len(self._data) == 0:
            return {"average": 0, "maximum": None}
        total = sum(self._data)
        avg = total / len(self._data)
        max_val = max(self._data)
        return {"average": avg, "maximum": max_val}

    def display_all(self):
        checksum = sum(self._data) % 97
        print("Name:", self.full_name)
        print("Student ID:", self.student_id)
        print("Checksum:", checksum)
        print("Data:", self._data)