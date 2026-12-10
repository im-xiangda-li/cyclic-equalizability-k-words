"""Check the finite examples of the three-word note with Python 3."""

from collections import Counter
from itertools import combinations, product


BIT_FLIP = str.maketrans("01", "10")


def rotate(word, offset):
    return word[offset:] + word[:offset]


def same_rotation_orbit(words):
    first = words[0]
    rotations = first + first
    return all(len(word) == len(first) and word in rotations for word in words)


def triple_orbit(words):
    return {
        tuple(sorted(rotate(word, cut) for word in inputs))
        for cut in range(len(words[0]))
        for inputs in (words, tuple(word.translate(BIT_FLIP) for word in words))
    }


def insert(word, gaps):
    # gaps[0] comes before the first letter; gaps[-1] comes after the last.
    return gaps[0] + "".join(letter + gap for letter, gap in zip(word, gaps[1:]))


def xor_words(left, right):
    return "".join(str(int(a) ^ int(b)) for a, b in zip(left, right))


def main():
    for length in range(4):
        words = ["".join(letters) for letters in product("01", repeat=length)]
        for weight in range(length + 1):
            assert same_rotation_orbit([word for word in words if word.count("1") == weight])

    counterexample = ("0011", "0101", "1100")
    representatives = (
        (("0011", "0110", "1100"), ("", "", "", "", ""), ("0011", "0110", "1100")),
        (("0011", "0101", "1010"), ("", "", "", "0", ""), ("00101", "01001", "10100")),
        (("0011", "0101", "0110"), ("", "", "0", "0", ""), ("000101", "010001", "010100")),
    )
    orbits = [triple_orbit(counterexample)]
    for words, gaps, expected in representatives:
        expanded = tuple(insert(word, gaps) for word in words)
        assert expanded == expected and same_rotation_orbit(expanded)
        orbits.append(triple_orbit(words))

    weight_two = ["".join(bits) for bits in product("01", repeat=4) if bits.count("1") == 2]
    memberships = Counter(triple for orbit in orbits for triple in orbit)
    assert dict(memberships) == dict.fromkeys(combinations(weight_two, 3), 1)
    print(f"Length four: {len(memberships)} distinct unordered triples in four orbits.")
    print(f"Orbit sizes (counterexample first): {[len(orbit) for orbit in orbits]}.")

    original_example = ("1001", "1010", "1100")
    expanded = tuple(insert(word, ("", "", "1", "1", "")) for word in original_example)
    assert expanded == ("101011", "101110", "111010") and same_rotation_orbit(expanded)

    positive = ("1010", "1100", "0101")
    gaps = ("", "", "", "1", "")
    expanded = tuple(insert(word, gaps) for word in positive)
    assert expanded == ("10110", "11010", "01011")
    assert expanded[1:] == (rotate(expanded[0], 2), rotate(expanded[0], 4))
    for index, shift, expected in ((1, 2, "0110"), (2, 4, "1111")):
        assert xor_words(positive[0], positive[index]) == expected
        assert xor_words(counterexample[0], counterexample[index]) == expected
        diff_with_common_position = insert(expected, ("", "", "", "0", ""))
        assert xor_words(expanded[0], rotate(expanded[0], shift)) == diff_with_common_position
    print("All insertion witnesses and both characteristic-two shift equations checked.")
    print("The all-length obstruction is proved in the manuscript.")


if __name__ == "__main__":
    main()
