import sys
sys.path.insert(0,"../Scripts")
from Tools import _folderCreation
from Tools import ls
from Tools import _bashWriterMuscle
import FilePath
import pandas as pd

class BMGE(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.__preprocess()
    
    def __preprocess(self):
        self.msa_files={i.replace('.msa',''):self.parentResult+'/Tree/MSA_proteins/After_adding_sample/'+i for i in ls(self.parentResult+'/Tree/MSA_proteins/After_adding_sample') if '.msa' in i}
    def worker(self):
        _name='bmge_.sh'
        for ec in self.msa_files.keys():
            _output=self.parentResult+'/Tree/MSA_proteins/BMGE_trimmed/bmge_'+ec+'.msa'
            _command=f'bmge -i {self.msa_files[ec]} -t AA -of {_output};\n'
            _bashWriterMuscle(fileName=_name,command=_command,muscle=True)\

class iqtree(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.__preprocess()
    
    def __preprocess(self):
        self.msa_files={i.replace('.msa','').replace('bmge_',''):self.parentResult+'/Tree/MSA_proteins/BMGE_trimmed/'+i for i in ls(self.parentResult+'/Tree/MSA_proteins/BMGE_trimmed') if '.msa' in i}
        self.tree_files={}
        for ec in self.msa_files.keys():
            _folder=self.parentResult+'/Tree/Iqtree/EC_tree/'+ec+'/'
            _folderCreation(_folder)
            self.tree_files[ec]=_folder
    def worker(self):
        for i in self.msa_files.keys():
            self.__commandGenerator(i)
    def __commandGenerator(self,ec):
        _name='iqtree_.sh'
        _msa_file=self.msa_files[ec]
        _tree_output=self.tree_files[ec]+ec
        _command=f'iqtree -s {_msa_file} -st AA -pre {_tree_output} -nt 20 -bb 2000;\n'
        _bashWriterMuscle(command=_command,fileName=_name,muscle=True)
    def branche_nameCorrection(self):
        from Bio import Phylo
        self.con_tree_files={}
        for ec in self.tree_files.keys():
            self.con_tree_files[ec]=self.tree_files[ec]+ec+'.contree'
            _temp_tree=Phylo.read(self.con_tree_files[ec],'newick')
            for branch in _temp_tree.get_terminals():
                _name=branch.name
                branch.name=self.__taxidGetter(_id=_name,_ec=ec)
            fileHandler=open(self.tree_files[ec]+ec+'.tree','w')
            Phylo.write(_temp_tree,fileHandler,format='newick')
            fileHandler.close()
    def __taxidGetter(self,_id,_ec):
        from Bio import SeqIO
        from re import findall
        if 'sample' in _id:
            return _id
        else:
            _val=_id.split('_')[1]
            _msa_file=SeqIO.to_dict(SeqIO.parse(self.msa_files[_ec],'fasta'))
            for i in _msa_file.keys():
                if _val in i:
                    _taxid=findall(r'taxid=\d+',_msa_file[i].description)[0].replace('taxid=','')
                    return _taxid
    def Prepareconsense(self):
        fileHandler=open(self.parentResult+'/Tree/Iqtree/ec_set.tree','w')
        for ec in self.tree_files.keys():
            with open(self.tree_files[ec]+ec+'.tree','r') as fileH:
                content=fileH.read()
            fileHandler.write(content+'\n')
        fileHandler.close()

            
