def naive_search(text, pattern):
    matches = []

    text_length = len(text)
    pattern_length = len(pattern)

    for i in range(text_length - pattern_length + 1):
        j = 0

        while j < pattern_length and text[i + j] == pattern[j]:
            j += 1

        if j == pattern_length:
            matches.append(i)

    return matches