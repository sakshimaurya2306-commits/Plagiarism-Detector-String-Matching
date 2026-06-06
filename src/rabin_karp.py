def rabin_karp_search(text, pattern):
    matches = []

    if not pattern:
        return matches

    text_length = len(text)
    pattern_length = len(pattern)

    if pattern_length > text_length:
        return matches

    base = 256
    prime = 101

    pattern_hash = 0
    text_hash = 0
    power = 1

    for i in range(pattern_length - 1):
        power = (power * base) % prime

    for i in range(pattern_length):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % prime
        text_hash = (base * text_hash + ord(text[i])) % prime

    for i in range(text_length - pattern_length + 1):
        if pattern_hash == text_hash:
            if text[i:i + pattern_length] == pattern:
                matches.append(i)

        if i < text_length - pattern_length:
            text_hash = (
                base * (text_hash - ord(text[i]) * power)
                + ord(text[i + pattern_length])
            ) % prime

            if text_hash < 0:
                text_hash += prime

    return matches