from src.file_reader import read_file
from src.preprocessing import clean_text, split_sentences
from src.kmp_matcher import kmp_search
from src.rabin_karp import rabin_karp_search
from src.similarity import calculate_plagiarism_percentage, get_plagiarism_level
from src.report_generator import generate_report

original_text = read_file("documents/original.txt")
submitted_text = read_file("documents/submitted.txt")

submitted_sentences = split_sentences(submitted_text)
clean_original = clean_text(original_text)

matched_sentences = []

for sentence in submitted_sentences:
    clean_sentence = clean_text(sentence)

    kmp_matches = kmp_search(clean_original, clean_sentence)
    rabin_karp_matches = rabin_karp_search(clean_original, clean_sentence)

    if kmp_matches or rabin_karp_matches:
        matched_sentences.append(sentence)

percentage = calculate_plagiarism_percentage(matched_sentences, submitted_text)
level = get_plagiarism_level(percentage)

print("Plagiarism Detection Result")
print("---------------------------")

print("Matched Sentences:")

for sentence in matched_sentences:
    print("-", sentence)

print("\nPlagiarism Percentage:", percentage, "%")
print("Plagiarism Level:", level)

generate_report(
    matched_sentences,
    percentage,
    level,
    "outputs/plagiarism_report.txt"
)