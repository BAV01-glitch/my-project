from Bio.Seq import Seq
from Bio.Seq import MutableSeq
from Bio.SeqRecord import SeqRecord
from Bio.Align import MultipleSeqAlignment
seq = Seq('AUGATCAGAUGA')
DNA = MutableSeq(str(seq))
DNA[0] = 'C'
seq1 = MutableSeq(str(seq))
seq1[2] = 'C'
seq2 = Seq('AUGAGTAGATAT')
RNA = DNA.transcribe()
Protein = DNA.translate()
print(DNA)
print(RNA)
print(Protein)
seq_record_1 = SeqRecord(DNA,id= '001',name= 'Dna' )
seq_record_2 = SeqRecord(seq, id='221', name= 'mon')
seq_record_3 = SeqRecord(seq1,id= '133',name='han')
seq_record_4 = SeqRecord(seq2,id='222',name='ede')
align = MultipleSeqAlignment([seq_record_1,seq_record_2,seq_record_3,])
align.append(seq_record_4)
print(align)