def generate_report(matched_sentences, percentage, level, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Plagiarism Detection Report\n")
        file.write("===========================\n\n")

        file.write(f"Plagiarism Percentage: {percentage}%\n")
        file.write(f"Plagiarism Level: {level}\n\n")

        file.write("Matched Sentences:\n")

        if matched_sentences:
            for sentence in matched_sentences:
                file.write(f"- {sentence}\n")
        else:
            file.write("No matched sentences found.\n")

    print(f"\nReport generated successfully: {output_path}")