from Tools import hmmPandas
from Tools import ls

_path='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/addition_genomes'
_protein='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/Proteins'
def main():
    tsv_getter()
    
def tsv_getter():
    # _dict={}
    for i in ls(_path):
        try:
        # temp_dict={}
            if 'GCF' in i:
                for j in ls(_path+'/'+i):
                    if '.tsv' in j:
                        _genome=_path+'/'+i+'/'+i+'.faa'
                        try:
                            df=hmmPandas(_path+'/'+i+'/'+j)
                        except:
                            print(i,j)
                            raise expection
                        val=val_getter(df=df,genome=_genome)
                        writter(val=val,j=j)
                        # temp_dict[j.replace('.tsv','')]=val
                # _dict[i]=temp_dict
            else:
                continue
        except:
            break

def val_getter(df,genome):
    _df=df.sort_values(by=['e_value','score'],ascending=[True,False])
    protein_name=str(_df.iat[0,2])
    protein=fasta_getter(genomes=genome,key=protein_name)
    return protein

def fasta_getter(genomes,key):
    from Bio import SeqIO
    val=SeqIO.to_dict(SeqIO.parse(genomes,'fasta'))
    content='>'+str(val[key].description)+'\n'+str(val[key].seq)
    return content

def writter(val,j):
    with open(_protein+'/'+j.replace('.tsv','')+'.fasta','r') as f:
        content=f.read()
    with open(_path+'/'+'ec_genes/'+j.replace('.tsv','')+'.fasta','a') as f:
        content_2=content+'\n'+val
        f.write(content_2)

