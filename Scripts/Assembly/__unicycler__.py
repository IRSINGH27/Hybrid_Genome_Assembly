from fileinput import filename
import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import ls
from Tools import _folderCreation
from Tools import _bashWriterAssembly

class UAssembly(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
        self._readDict()
    def _readDict(self):
        from re import findall
        self.dict_trimmedReads={}
        for _key in ls(self.parentResult+'/Trimmed'):
            if '.' in _key:
                continue
            else:
                Short_reads=[self.parentResult+'/Trimmed/'+_key+'/'+file for file in ls(self.parentResult+'/Trimmed/'+_key) if bool(findall(r'Hi.+P[.]fastq',file))]
                Long_reads=[self.parentResult+'/Trimmed/'+_key+'/'+file for file in ls(self.parentResult+'/Trimmed/'+_key) if bool(findall(r'Nano.+fastq[.]gz',file))]
                if bool(Long_reads):
                    Long_reads=Long_reads[0]
                else:
                    Long_reads='None'
                self.dict_trimmedReads[_key]={'Short_reads':Short_reads,'Long_reads':Long_reads}
                del Short_reads,Long_reads
    def worker(self):
        _filename=self.parentScripts+'/unicycler_assembly.sh'
        for _key in self.dict_trimmedReads.keys():
            _val=self.dict_trimmedReads[_key]
            if _val['Long_reads'] =='None':
                _Hybrid=False
            else:
                _Hybrid=True
            command=self._command_generator(_key,_val,_Hybrid)
            _bashWriterAssembly(command=command,fileName=_filename)
    def _command_generator(self,sample:str,_reads:dict,Hybrid:bool):
        _output=self.parentResult+'/Genome_Assembly/'+sample
        match Hybrid:
            case True:
                command=self._subProcessHybrid(_output=_output,_reads=_reads)
                return command
            case False:
                command=self._subProcessNonHybrid(_output=_output,_reads=_reads)
                return command
    def _subProcessHybrid(self,_output,_reads):
        _output=_output+'_Hybrid/'
        _folderCreation(_output)
        Short_Reads=_reads['Short_reads']
        Long_Reads=_reads['Long_reads']
        command=f'unicycler -1 {Short_Reads[0]} -2 {Short_Reads[1]} -l {Long_Reads} -o {_output} -t 28 --min_fasta_length 500 --keep 2&\n'
        del Short_Reads,Long_Reads,_output
        return command
    def _subProcessNonHybrid(self,_output,_reads):
        _output=_output+'_Short_Reads_Assembly/'
        _folderCreation(_output)
        Short_Reads=_reads['Short_reads']
        command=f'unicycler -1 {Short_Reads[0]} -2 {Short_Reads[1]} -o {_output} -t 28 --min_fasta_length 500 --keep 2;\n'
        del Short_Reads,_output
        return command