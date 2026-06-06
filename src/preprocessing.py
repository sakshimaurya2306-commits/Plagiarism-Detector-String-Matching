import string


def clean_text(text):
    text = text.lower()

    for punctuation in string.punctuation:
        text = text.replace(punctuation, "")

    text = " ".join(text.split())

    return text


def tokenize_text(text):
    return text.split()


def split_sentences(text):
    sentences = text.split(".")
    cleaned_sentences = []

    for sentence in sentences:
        sentence = sentence.strip()

        if sentence:
            cleaned_sentences.append(sentence)

    return cleaned_sentences