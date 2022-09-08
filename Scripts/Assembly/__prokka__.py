import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import ls
from Tools import _folderCreation
from Tools import _bashWriterAssembly

class prokkaPrepartion(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
    def worker(self):
        _dict=self._assemblyGetter()
        _fileName=self.parentScripts+'/prokka_annotation.sh'
        for _key in _dict.keys():
            command=self.command_generator(_key,_dict[_key])
            _bashWriterAssembly(command=command,fileName=_fileName,annotation=True)
    def _assemblyGetter(self):
        dict_assembly={}
        for i in ls(self.parentResult+'/Genome_Assembly'):
            if '.' not in i:
                if bool([j for j in ls(self.parentResult+'/Genome_Assembly/'+i) if 'assembly.fasta' in j]):
                    sample_id='_'.join(i.split('_')[0:2])
                    dict_assembly[sample_id]=self.parentResult+'/Genome_Assembly/'+i+'/assembly.fasta'
        return dict_assembly
    def command_generator(self,sample:str,assembly:str):
        _output=self.parentResult+'/Genome_Annotation/'+sample
        _folderCreation(_output)
        _genus='Methylobacterium'
        _command=f'prokka --kingdom Bacteria --genus {_genus} --species {sample} --outdir {_output} --force --addgenes --mrna --prefix {sample}_assembly_annotation --cpus 28 {assembly};\n'
        return _command