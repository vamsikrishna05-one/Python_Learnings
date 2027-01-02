readings = [215, 243, -999, 280, 316, 339, -999, 262, 305]
average_temperature = 28.0


def analyze_temperatures(readings, average):
    valid_readings = list(filter(lambda reading: reading != -999, readings))
    temperatures = list(map(lambda reading: reading / 10, valid_readings))
    differences = [round(temperature - average, 1) for temperature in temperatures]

    difference_labels = [
        f"+{difference} °C" if difference > 0
        else f"{difference} °C" if difference < 0
        else "average"
        for difference in differences
    ]

    report = list(map(
        lambda temperature, difference_label: (
            f"{temperature} °C ({difference_label})"
        ),
        temperatures,
        difference_labels
    ))

    return average, report


average, report = analyze_temperatures(readings, average_temperature)

print(f"Average temperature: {average} °C")
print("\n".join(report))
