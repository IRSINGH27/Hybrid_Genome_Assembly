import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import ls
from Tools import _folderCreation
from Tools import _bashWriterAssembly

class Quast(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
        self.dict_file={}
    def worker(self):
        self._readDict()
        _fileName=self.parentScripts+'/quast_.sh'
        for _key in self.dict_file.keys():
            _short_reads,_long_read,_assembly=self.dict_file[_key]['Short_reads'],self.dict_file[_key]['Long_reads'],self.dict_file[_key]['assembly']
            command=self._commandGenerator(sample=_key,short_reads=_short_reads,long_read=_long_read,assembly=_assembly)
            _bashWriterAssembly(fileName=_fileName,command=command,annotation=True)
    def _readDict(self):
        from re import findall
        dict_assembly=self._assemblyGetter()
        for _key in dict_assembly.keys():
            if '.' not in _key:
                Short_reads=[self.parentResult+'/Trimmed/'+_key+'/'+file for file in ls(self.parentResult+'/Trimmed/'+_key) if bool(findall(r'Hi.+P[.]fastq',file))]
                Long_reads=[self.parentResult+'/Trimmed/'+_key+'/'+file for file in ls(self.parentResult+'/Trimmed/'+_key) if bool(findall(r'Nano.+fastq[.]gz',file))]
                assembly=dict_assembly[_key]
                if bool(Long_reads):
                    Long_reads=Long_reads[0]
                else:
                    Long_reads='None'
                self.dict_file[_key]={'Short_reads':Short_reads,'Long_reads':Long_reads,'assembly':assembly}
                del Short_reads,Long_reads
    def _assemblyGetter(self):
        dict_assembly={}
        for i in ls(self.parentResult+'/Genome_Assembly'):
            if '.' not in i:
                if bool([j for j in ls(self.parentResult+'/Genome_Assembly/'+i) if 'assembly.fasta' in j]):
                    sample_id='_'.join(i.split('_')[0:2])
                    dict_assembly[sample_id]=self.parentResult+'/Genome_Assembly/'+i+'/assembly.fasta'
        return dict_assembly
    def _commandGenerator(self,sample:str,short_reads:list,long_read:str,assembly:str):
        _output=f'{self.parentQC}/quast/{sample}'
        _folderCreation(_output)
        match long_read:
            case None:
                command=f'quast -1 {short_reads[0]} -2 {short_reads[1]} -o {_output} -t 28 --silent {assembly};\n'
            case _:
                command=f'quast -1 {short_reads[0]} -2 {short_reads[1]} --nanopore {long_read} -o {_output} -t 28 --silent {assembly};\n'

        return command