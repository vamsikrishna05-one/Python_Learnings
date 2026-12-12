"""Check whether two strings contain the same characters with the same counts."""


def count_characters(text):
    counts = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1
    return counts


def anagram(first, second):
    return count_characters(first) == count_characters(second)


def grouped_anagram(words):
    """Group words that have the same characters, ignoring character order."""
    groups = {}
    for word in words:
        signature = "".join(sorted(word))
        groups.setdefault(signature, []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    print(anagram("listen", "silent"))
    print(anagram("hello", "world"))
    print(grouped_anagram(["eat", "tea", "tan", "ate", "nat", "bat"]))
