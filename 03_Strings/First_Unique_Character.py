"""Return the index of the first character that occurs exactly once."""


def first_unique(text):
    counts = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1

    for index, character in enumerate(text):
        if counts[character] == 1:
            return index
    return -1


if __name__ == "__main__":
    print(first_unique("leetcode"))
    print(first_unique("aabb"))
