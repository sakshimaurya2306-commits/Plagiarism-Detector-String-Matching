# Plagiarism Detector Using String Matching Algorithms

A DSA-based plagiarism detection project that compares an original document with a submitted document and detects copied or modified content using string matching algorithms.

DSA concepts used in this project:

KMP Algorithm:
I used the Knuth-Morris-Pratt algorithm to search for matching text patterns efficiently. Instead of checking the same characters again and again, KMP uses an LPS array to skip unnecessary comparisons.

Rabin-Karp Algorithm:
I used Rabin-Karp for string matching using hashing. It compares hash values of text patterns first, and then verifies actual matches. This helped me understand how hashing can improve text comparison.

Hashing:
Hashing is useful for comparing text patterns quickly. It is widely used in real-world systems where large amounts of data need to be compared.

String Matching:
The core idea of this project is based on string matching, which is used in search engines, plagiarism detection tools, spell checkers, DNA sequence matching, and text processing applications.

Similarity Calculation:
After detecting matched content, the project calculates the plagiarism percentage based on how much submitted text matches the original document.

## Features

- Original and submitted document input
- Text preprocessing
- KMP string matching
- Rabin-Karp string matching
- Similarity calculation
- Plagiarism percentage
- Highlighted matched content
- Final plagiarism report
- Downloadable report

## Algorithms Used

- KMP Algorithm
- Rabin-Karp Algorithm
- Jaccard Similarity

## Project Workflow

```text
Input Documents
        ↓
Text Preprocessing
        ↓
String Matching
        ↓
Similarity Calculation
        ↓
Plagiarism Percentage
        ↓
Highlighted Matched Content
        ↓
Final Report
```
```
## Folder Structure
Plagiarism-Detector-String-Matching/
│
├── documents/
├── src/
├── outputs/
├── images/
├── reports/
├── main.py
├── dashboard.html
├── README.md
├── requirements.txt
└── .gitignore
```
## How To Run
Run Website Dashboard
Open this file in browser:

dashboard.html

Then:

- Paste original document
- Paste submitted document
- Click Run String Matching
- View plagiarism percentage
- Check highlighted matched content
- Download final report

## Run Python Version
python main.py

## Screenshots

### Dashboard
![Dashboard](images/dashboard.jpeg)

### Plagiarism Result
![Plagiarism Result](images/plagiarism-result.jpeg)

### Final Report
![Final Report](images/final-report.jpeg)


## Learning Outcomes

- Learned how plagiarism detection works
- Implemented KMP algorithm
- Implemented Rabin-Karp algorithm
- Used hashing and string matching
- Built a simple dashboard
- Generated plagiarism report
- Created a GitHub-ready DSA project

## Use Cases
- Academic plagiarism checking
- Assignment similarity detection
- Content duplication detection
- DSA project demonstration

## Author
Sakshi Ramakabal Maurya B.Tech in Information Technology at K.j. Somaiya institute of technology
