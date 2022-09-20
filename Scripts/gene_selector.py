from Tools import hmmPandas
from Tools import ls
from Bio import SeqIO
import re
_path='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/ec_genes/protein_name_corrected/'
_protein='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/Proteins'
def main():
    for i in ls(_path):
        filehander= open(_path+'name_corrected/'+i,'a')
        val=SeqIO.to_dict(SeqIO.parse(_path+'/'+i,'fasta'))
        for j in val.keys():
            if 'sample' in j:
                pass
            elif 'tr|' in j:
                y=re.findall(r'taxid=\d+',str(val[j].description))[0].replace('taxid=','')
                content='>'+y+'\n'+str(val[j].seq)+'\n'
            else:
                y=other_prepare(i)
                content='>'+y+'\n'+str(val[j].seq)+'\n'
            filehander.write(content)
        filehander.close()



def other_prepare(key):
    _dict={i:SeqIO.to_dict(SeqIO.parse('/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/'+i+'/'+i+'.faa','fasta')) for i in ls('/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/') if 'GCF' in i}
    for i in _dict.keys():
        if key in _dict[i].keys():
            val='_'.join(i.split('_')[0:2])
            return val