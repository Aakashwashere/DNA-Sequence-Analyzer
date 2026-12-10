from pathlib import Path
from Bio import SeqIO

# Automatically find the folder where this script is located
script_dir = Path(__file__).parent
target_file = script_dir / "sample_data.fasta"

print(f"Looking for data file at: {target_file}\n")

try:
    records = list(SeqIO.parse(target_file, "fasta"))
    if not records:
        print("The file opened, but no FASTA records were found.")
        
    for record in records:
        seq = record.seq
        length = len(seq)
        
        # Calculate GC content percentage
        g_count = seq.count("G") + seq.count("g")
        c_count = seq.count("C") + seq.count("c")
        gc_content = ((g_count + c_count) / length) * 100 if length > 0 else 0
        
        # Translate DNA to protein
        protein_seq = seq.translate(to_stop=True)
        
        # Print formatted results
        print(f"=== Record ID: {record.id} ===")
        print(f"Description: {record.description}")
        print(f"Sequence Length: {length} base pairs")
        print(f"GC Content: {gc_content:.2f}%")
        print(f"Translated Protein: {protein_seq}")
        print("-" * 50 + "\n")
            
except FileNotFoundError:
    print(f"Error: Could not find 'sample_data.fasta' in {script_dir}")
    print("Make sure both main.py and sample_data.fasta are saved in the exact same folder.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")from pathlib import Path
from Bio import SeqIO

# Automatically find the folder where this script is located
script_dir = Path(__file__).parent
target_file = script_dir / "sample_data.fasta"

print(f"Looking for data file at: {target_file}\n")

try:
    records = list(SeqIO.parse(target_file, "fasta"))
    if not records:
        print("The file opened, but no FASTA records were found.")
        
    for record in records:
        seq = record.seq
        length = len(seq)
        
        # Calculate GC content percentage
        g_count = seq.count("G") + seq.count("g")
        c_count = seq.count("C") + seq.count("c")
        gc_content = ((g_count + c_count) / length) * 100 if length > 0 else 0
        
        # Translate DNA to protein
        protein_seq = seq.translate(to_stop=True)
        
        # Print formatted results
        print(f"=== Record ID: {record.id} ===")
        print(f"Description: {record.description}")
        print(f"Sequence Length: {length} base pairs")
        print(f"GC Content: {gc_content:.2f}%")
        print(f"Translated Protein: {protein_seq}")
        print("-" * 50 + "\n")
            
except FileNotFoundError:
    print(f"Error: Could not find 'sample_data.fasta' in {script_dir}")
    print("Make sure both main.py and sample_data.fasta are saved in the exact same folder.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")