sensor_values = [28, 32, 35, 40, 30]

print("Sensor Readings:", sensor_values)

maximum = max(sensor_values)
minimum = min(sensor_values)
average = sum(sensor_values) / len(sensor_values)

print("Maximum Temperature:", maximum)
print("Minimum Temperature:", minimum)
print("Average Temperature:", average)

for value in sensor_values:
    if value > 35:
        print("Warning: High Temperature", value)
    else:
        print("Temperature Normal:", value)