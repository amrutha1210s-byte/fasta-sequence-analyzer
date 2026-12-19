import csv
import sys
def parse_fasta(filename):
    sequences = []
    header = None
    sequence = ""
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, sequence))
                header = line[1:]
                sequence = ""
            else:
                if header is None:
                    raise ValueError("Invalid FASTA format")
                sequence += line.upper()
    if header is not None:
        sequences.append((header, sequence))
    if not sequences:
        raise ValueError("No sequences found")
    return sequences

def analyze_sequence(sequence):
    length = len(sequence)
    a = sequence.count("A")
    t = sequence.count("T")
    g = sequence.count("G")
    c = sequence.count("C")
    n = sequence.count("N")
    total = a + t + g + c
    gc_content = 0
    if total > 0:
        gc_content = ((g + c) / total) * 100
    return {
        "Length": length,
        "A": a,
        "T": t,
        "G": g,
        "C": c,
        "N": n,
        "A_Percent": round(a / total * 100, 2) if total else 0,
        "T_Percent": round(t / total * 100, 2) if total else 0,
        "G_Percent": round(g / total * 100, 2) if total else 0,
        "C_Percent": round(c / total * 100, 2) if total else 0,
        "GC_Content": round(gc_content, 2)
    }

def main():
    if len(sys.argv) != 2:
        print("Usage: python sequence_analyzer.py input.fasta")
        return
    filename = sys.argv[1]
    sequences = parse_fasta(filename)
    with open("sequence_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        headers = [
            "Sequence_ID", "Length",
            "A", "T", "G", "C", "N",
            "A_Percent", "T_Percent",
            "G_Percent", "C_Percent",
            "GC_Content"
        ]
        writer.writerow(headers)
        for header, sequence in sequences:
            result = analyze_sequence(sequence)
            writer.writerow([
                header,
                result["Length"],
                result["A"],
                result["T"],
                result["G"],
                result["C"],
                result["N"],
                result["A_Percent"],
                result["T_Percent"],
                result["G_Percent"],
                result["C_Percent"],
                result["GC_Content"]
            ])
    print("FASTA analysis completed!")
    print("CSV report generated successfully!")

if __name__ == "__main__":
    main()