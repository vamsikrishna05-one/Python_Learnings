"""Return the most frequent character or all characters ordered by frequency."""


def most_frequent(text):
    """Return one most-frequent character; ties use first appearance."""
    if not text:
        return -1

    counts = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1

    maximum = max(counts.values())
    for character in text:
        if counts[character] == maximum:
            return character


def characters_by_frequency(text):
    """Return distinct characters sorted from highest to lowest frequency."""
    counts = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1

    return sorted(counts, key=counts.get, reverse=True)


if __name__ == "__main__":
    print(most_frequent("banana"))
    print(characters_by_frequency("banana"))
