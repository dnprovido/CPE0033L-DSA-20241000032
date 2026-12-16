from record_adt import SensorNodeADT  # Match your assigned class name

# Refined: Grouped test configuration constants together so capacity and
# sample input sizes are easy to verify at a glance.
student_id = "20241000032"
full_name = "Provido, Dennis Megan N."
capacity = 7
sample_values = [10, 15, 20, 25, 30, 35, 40]
extra_value = 99

# Refined: Verified that sample_values supplies exact N records matching capacity
# before exercising the overflow boundary.
if len(sample_values) != capacity:
    raise ValueError(
        f"Expected {capacity} sample values to match capacity, got {len(sample_values)}."
    )

# Refined: Initialized the ADT instance and explicitly called initialize() to
# ensure a clean starting state before inserting test records.
adt = SensorNodeADT(student_id, capacity, full_name)
adt.initialize()

# Refined: Inserted all N sample values up to capacity.
for val in sample_values:
    adt.insert_record(val)

# Refined: Attempted one extra insertion (N + 1) to verify capacity boundary
# enforcement and overflow messaging.
adt.insert_record(extra_value)

# Refined: Displayed full record metadata and computed metrics after testing
# both valid insertions and overflow rejection.
adt.display_all()
metrics = adt.compute_refined_metric()
print("Metrics:", metrics)
