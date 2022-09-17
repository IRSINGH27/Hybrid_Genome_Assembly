import sys
sys.path.insert(0,"../Scripts")
from Tools import _folderCreation
from Tools import ls
from Tools import _bashWriterMuscle
from Tools import hmmPandas
import FilePath
import pandas as pd

class Muscle(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
        self.__preprocess()
    def __preprocess(self):
        self.genetree={i:self.parentResult+'/Tree/Proteins/'+i for i in ls(self.parentResult+'/Tree/Proteins') if '.fasta' in i}
        self.ec_count=pd.DataFrame.from_dict({i:count_process(self.genetree[i],n=1) for i in self.genetree.keys()},orient='index')
        self.ec_count=self.ec_count[self.ec_count[0]>9]
        self.taxid_count=pd.DataFrame.from_dict(taxid_process({i:count_process(self.genetree[i],n=0) for i in self.genetree.keys()}),orient='index')
        self.sampleAnnotation={i:self.parentResult+'/Genome_Annotation/'+i+'/'+i+'_assembly_annotation.faa' for i in ls(self.parentResult+'/Genome_Annotation/') if '.' not in i}
    def muscle_writter(self):
        _file=self.parentScripts+'/muscle_1.sh'
        _folderCreation(self.parentResult+'/Tree/MSA_proteins/After_adding_sample/')
        command='muscle -align [fasta_file] -output [MSA_file] -amino -threads 20\n'
        for i in self.ec_count.index:
            _fasta=self.genetree[i]
            _output=self.parentResult+'/Tree/MSA_proteins/After_adding_sample/'+i.replace('.fasta','.msa')
            _temp_command=command.replace('[fasta_file]',_fasta).replace('[MSA_file]',_output)
            _bashWriterMuscle(command=_temp_command,fileName=_file,muscle=True)
    def hmmprofileBuilder(self):
        _file=self.parentScripts+'/hmmbuilding_.sh'
        _files={i:self.parentResult+'/Tree/MSA_proteins/'+i for i in ls(self.parentResult+'/Tree/MSA_proteins/') if '.msa' in i}
        _output=self.parentResult+'/Tree/hmm_profile/'
        for i in _files.keys():
            _n=i.replace('.msa','')
            _o=_output+i.replace('.msa','.hmm')
            _command=f'hmmbuild --amino -n {_n} --cpu 20 {_o} {_files[i]};\n'
            _bashWriterMuscle(command=_command,fileName=_file,muscle=True)
    def hmmsearchGene(self):
        _file=self.parentScripts+'/'+'hmmsearchGene_.sh'
        _files={i:self.parentResult+'/Tree/hmm_profile/'+i for i in ls(self.parentResult+'/Tree/hmm_profile/') if '.hmm' in i}
        for i in self.sampleAnnotation.keys():
            _folderCreation(self.parentResult+'/Tree/Genes/'+i+'/hmm_result')
            _seqfile=self.sampleAnnotation[i]
            for j in _files.keys():
                _o=self.parentResult+'/Tree/Genes/'+i+'/hmm_result/'+j.replace('.hmm','.tsv')
                _command=f'hmmpress -f {_files[j]};\nhmmscan --tblout {_o} --cpu 20 {_files[j]} {_seqfile};\n'
                _bashWriterMuscle(command=_command,fileName=_file,muscle=True)

class GeneHmmer(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.__preprocess()
    def __preprocess(self):
        self.genetree={i.replace('.fasta',''):self.parentResult+'/Tree/Proteins/'+i for i in ls(self.parentResult+'/Tree/Proteins') if '.fasta' in i}
        self.sampleAnnotation={i:self.parentResult+'/Genome_Annotation/'+i+'/'+i+'_assembly_annotation.faa' for i in ls(self.parentResult+'/Genome_Annotation/') if '.' not in i}
        self.sample_hmm_folder={i:self.parentResult+'/Tree/Genes/'+i+'/hmm_result' for i in ls(self.parentResult+'/Tree/Genes/')}
        self.sample_hmm={}
        for i in self.sample_hmm_folder.keys():
            val=self.sample_hmm_folder[i]
            self.sample_hmm[i]={i.replace('.tsv',''):val+'/'+i for i in ls(val) if '.tsv' in i}

    def GeneSelector(self):
        for i in self.sample_hmm.keys():
            for j in self.sample_hmm[i].keys():
                try:
                    self.sample_hmm[i][j]=hmmPandas(self.sample_hmm[i][j])
                    self.sample_hmm[i][j]=self.seq_writter_process(sample_id=i,df=self.sample_hmm[i][j],ec=j)
                except:
                    self.sample_hmm[i][j]='None'
    def seq_retrival_process(self,df,sample_id):
        from Bio import SeqIO
        _df=df.sort_values(by=['e_value','score'],ascending=[True,False])
        protein_name=str(_df.iat[0,2])
        proteins_file=SeqIO.to_dict(SeqIO.parse(self.sampleAnnotation[sample_id],'fasta'))
        protein=proteins_file[protein_name]
        return protein
    def seq_writter_process(self,sample_id,df,ec):
            protein=self.seq_retrival_process(df=df,sample_id=sample_id)
            _description=str(protein.description)+' (EC:'+ec+')'
            _seq=str(protein.seq)
            content=f'\n>{sample_id} {_description}\n{str(protein.seq)}\n'
            with open(self.genetree[ec],'a') as filehandler:
                filehandler.write(content)



def count_process(_file,n):
    from Bio import SeqIO
    _fasta=SeqIO.to_dict(SeqIO.parse(_file,'fasta'))
    if n==0:
        return _fasta
    else:	
        return len(_fasta)
def taxid_process(_dict):
    import re
    _taxid={}
    for i in _dict.keys():
        for j in _dict[i].keys():
            try:
                _val=re.findall(r'taxid[=]\d+',_dict[i][j].description)[0]
            except:
                _val=re.findall(r'sample_\d+',_dict[i][j].description)[0]
            if _val in _taxid.keys():
                _taxid[_val]+=1
            else:
                _taxid[_val]=0
    return _taxid
