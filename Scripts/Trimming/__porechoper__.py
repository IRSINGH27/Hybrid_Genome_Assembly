import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import _bashWriterTrim

class Porechoper(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.times=1
    def command_generator(self,_heading:int,_tailing:int,reads:str,sample:str):
        _folder=f'{self.parentResult}/Trimmed/{sample}'
        _output=f'{_folder}/Nano_pore_T{self.times}_{sample}.fastq'
        command_1=f'''
        porechop -i {reads} --format fastq -t 28 --check_reads 10000 -o {_output};\n
        '''