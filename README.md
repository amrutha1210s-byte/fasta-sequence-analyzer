# FASTA Sequence Analyzer
## 1. Project Overview

FASTA Sequence Analyzer is a Python-based Bioinformatics project that reads biological sequences from FASTA files and calculates their basic properties.

The program automatically parses sequences and generates a CSV report containing sequence length, nucleotide composition and GC content.

## 2. Features

- Automatically parses FASTA files.
- Supports multiple sequences in one FASTA file.
- Calculates sequence length.
- Counts A, T, G, C and N nucleotides.
- Calculates nucleotide composition percentages.
- Calculates GC content.
- Generates a CSV output report.
- Accepts different FASTA filenames as input.

## 3. Technologies Used

- Python 3
- CSV module
- Sys module

## 4. Dataset

**Dataset:** SARS-CoV-2 Wuhan-Hu-1 Reference Genome

**NCBI Accession:** NC_045512.2

**Source:** https://www.ncbi.nlm.nih.gov/nuccore/NC_045512.2?report=fasta

## 5. GC Content Formula

GC Content (%) = (G + C) / (A + T + G + C) × 100

Ambiguous nucleotide characters are excluded from the GC calculation.

## 6. Project Structure

- `sequence_analyzer.py` – Python source code.
- `sequences.fasta` – Input biological sequence.
- `sequence_report.csv` – Generated analysis report.
- `README.md` – Project documentation.

## 7. How to Run

### Requirements
Python 3 installed on your system.

No external Python libraries are required.

### Execution

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

`python sequence_analyzer.py sequences.fasta`

5. The program generates `sequence_report.csv`.

You can also provide another FASTA filename:

`python sequence_analyzer.py test.fasta`

## 8. Expected Output

The CSV report contains:

- Sequence ID
- Sequence Length
- A, T, G and C counts
- Nucleotide composition percentages
- GC Content

## 9. Conclusion

This project demonstrates basic biological sequence handling, FASTA parsing, nucleotide composition analysis and automated report generation using Python.