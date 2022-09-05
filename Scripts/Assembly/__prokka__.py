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
        _dict=self._fileDict()
        _fileName=self.parentScripts+'/prokka_annotation.sh'
        for _key in _dict.keys():
            command=self.command_generator(_key,_dict[_key])
            _bashWriterAssembly(command=command,fileName=_fileName,annotation=True)
    def _fileDict(self):
        assembly_dict={}
        for sample in ls(self.parentResult):
            assembly=self.parentResult+'/'+sample+'/'+'assembly.fasta'
            assembly_dict[sample]=assembly
        return assembly_dict
    def command_generator(self,sample:str,assembly:str):
        _output=self.parentResult+'/Genome_Annotation/'+sample
        _folderCreation(_output)
        _genus='Methylobacterium'
        _command=f'prokka --kingdom Bacteria --genus {_genus} --species {sample} --outdir {_output} --force --addgenes --mrna --prefix {sample}_assembly_annotation --gram neg --cpus 28 {assembly};\n'
        return _command