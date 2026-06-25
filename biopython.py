from Bio.SeqRecord import SeqRecord
from Bio.Seq import Seq 
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
seq1 = Seq("ATATATATATCGCGAGTCTAGCT")
seq2 = Seq("GCGCGCGCGCATACAGCTAGTCA")
seq3= Seq("ATGCGCATATCAGTAGCATGACTA")
record = [
    (SeqRecord(seq1,id= "seq1",description="man1")),
    (SeqRecord(seq2, id = "seq2",description="man2")),
    (SeqRecord(seq3, id = "seq3",description="man3"))
]
SeqIO.write(record,"me.fasta","fasta")
rec = list(SeqIO.parse("me.fasta","fasta"))
for recor in rec:
    print(recor.id)
    print(recor.seq)
    print(recor.description)
seq01 = rec[0].seq
seq02 = rec[1].seq
seq03 = rec[2].seq

max_gc = 0.0
best_id = ""

# Your existing loop
for r in rec:
    # Calculate GC fraction directly from the sequence object
    gc_percent = gc_fraction(r.seq) * 100
    
    # Print the record ID and its matching GC percentage
    print(f"Sequence {r.id}: {gc_percent:.2f}%")
    
    # 2. Check and update the maximum value on each iteration
    if gc_percent > max_gc:
        max_gc = gc_percent
        best_id = r.id
print(f"\nTotal Sequence: {len(rec)}")
# 3. Print the final maximum result
print(f"\nHighest GC Sequence: {best_id}\n\nGC Content: {max_gc:.2f}% ")
