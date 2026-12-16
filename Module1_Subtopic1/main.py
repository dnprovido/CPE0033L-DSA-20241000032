from record_adt import SensorNodeADT  # Match your assigned class name

student_id = "20241000032"
full_name = "Provido, Dennis Megan N."
capacity = 7
sample_values = [10, 15, 20, 25, 30, 35, 40]
extra_value = 99

adt = SensorNodeADT(student_id, capacity, full_name)
adt.initialize()

for val in sample_values:
    adt.insert_record(val)

# Test N + 1 overflow
adt.insert_record(extra_value)

adt.display_all()
metrics = adt.compute_refined_metric()
print("Metrics:", metrics)