def calculate_plagiarism_percentage(matched_sentences, submitted_text):
    matched_words = 0

    for sentence in matched_sentences:
        words = sentence.split()
        matched_words += len(words)

    total_words = len(submitted_text.split())

    if total_words == 0:
        return 0

    percentage = (matched_words / total_words) * 100

    return round(percentage, 2)


def get_plagiarism_level(percentage):
    if percentage < 30:
        return "Low Plagiarism"
    elif percentage < 60:
        return "Medium Plagiarism"
    else:
        return "High Plagiarism"