"""For each day, find how long to wait for a strictly warmer temperature."""


def warmer_day(temperatures):
    result = [0] * len(temperatures)
    waiting = []

    for index, temperature in enumerate(temperatures):
        while waiting and temperature > temperatures[waiting[-1]]:
            previous = waiting.pop()
            result[previous] = index - previous
        waiting.append(index)

    return result


if __name__ == "__main__":
    print(warmer_day([30, 40, 35, 50]))
