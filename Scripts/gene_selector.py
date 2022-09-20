from Tools import hmmPandas
from Tools import ls
from Bio import SeqIO
import re
_path='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/ec_genes'
_protein='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/Proteins'
def main():
    for i in ls(_path):
        if '.fasta' in i:
            content=''
            lis=list(SeqIO.parse(_path+'/'+i,'fasta'))
            lis_=correction(lis)
            del lis
            for j in lis_:
                if 'taxid=' in j:
                    val=taxi(j)
                    with open(_path+'/protein_name_corrected/'+i,'a') as f:
                        f.write(val)
                elif 'sample' in j:
                    val=j
                    with open(_path+'/protein_name_corrected/'+i,'a') as f:
                        f.write(val)
                else:
                    val=other(j)
                    with open(_path+'/protein_name_corrected/'+i,'a') as f:
                        f.write(val)

def correction(lis_):
    y=[]
    for i in lis_:
        content='>'+str(i.description)+'\n'+str(i.seq)+'\n'
        y.append(content)
    y=list(set(y))
    return y

def taxi(item):
    y=item.split('\n')[0:-1]
    # print(y)
    k=y[0]
    try:
        taxid='>'+re.findall(r'taxid=\d+',k)[0].replace('taxid=','')+'\n'
        content=taxid+'\n'+y[-1]+'\n'
        return content
    except:
        content=+'>'+other(item)+'\n'+y[-1]+'\n'
        return content

def other(item):
    y=item.split('\n')[0:-1]
    k=y[0].split(' ')[0].replace('>','')
    name_gcf=other_prepare(k)
    content=name_gcf+'\n'+y[-1]+'\n'
    return content


def other_prepare(key):
    _dict={i:SeqIO.to_dict(SeqIO.parse('/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/'+i+'/'+i+'.faa','fasta')) for i in ls('/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes/') if 'GCF' in i}
    for i in _dict.keys():
        if key in _dict[i].keys():
            return '_'.join(i.split('_')[0:2])