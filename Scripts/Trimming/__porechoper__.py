import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import _bashWriterPrePared


class Porechopper_prepartion(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
    def process(self):
        from Tools import ls
        files_dict={}
        sample_files=[self.parentSample+'/'+i for i in ls(self.parentSample)]
        for sample in sample_files:
            id_sample=sample.split('/')[-1]
            val=[sample+'/'+i for i in ls(sample) if 'Nano_pore' in i]
            if bool(val):
                files_dict[id_sample]=val[0]
        return files_dict

class Porechoper(FilePath.ParentPath):
    def __init__(self):
        from math import log 
        super().__init__()
        self.times=1
        self.phred_threshold=int(log(0.1,10)*-10)
    def worker(self):
        PoreP=Porechopper_prepartion()
        files_dict=PoreP.process()
        _filename=f'{self.parentScripts}/porechop_nanoflit_trimming.sh'
        for _key in files_dict.keys():
            _heading,_tailing=self._cropgetter(_key)
            command=self.command_generator(_heading=_heading,_tailing=_tailing,reads=files_dict[_key],sample=_key,_crop=False)
            _bashWriterPrePared(command=command,fileName=_filename,fastqc=False)
    def command_generator(self,_heading:int,_tailing:int,reads:str,sample:str,_crop:bool):
        _folder=f'{self.parentResult}/Trimmed/{sample}'
        _output=f'{_folder}/Raw_Nano_pore_T{self.times}_{sample}.fastq'
        _output=f'{_folder}/Nano_pore_T{self.times}_{sample}.fastq'
        match _crop:
            case True:
                command=f'porechop -i {reads} --format fastq -t 28 --check_reads 10000 -o {_output};\nNanoFilt --length 500 -q {self.phred_threshold} --headcrop {_heading} --tailcrop {_tailing} <{_output}|gzip >{_output}.gzip;\nrm {_output};\n'
            case False:
                command=f'porechop -i {reads} --format fastq -t 28 --check_reads 10000 -o {_output};\nNanoFilt --length 500 -q {self.phred_threshold} <{_output}|gzip >{_output}.gzip\nrm {_output};\n'
        return command
    def _cropgetter(self,sample_id):
        import pandas as pd
        _path=self.parentQC+'/nanoqc_results'
        df=pd.read_csv(f'{_path}/trimming_table.tsv',sep='\t',index_col=0)
        _heading=df.at[sample_id,'Heading']
        _tailing=df.at[sample_id,'Tailing']
        return (_heading,_tailing)