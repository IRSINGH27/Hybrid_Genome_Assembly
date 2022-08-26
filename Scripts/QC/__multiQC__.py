import sys
sys.path.insert(0,"../Scripts")
import FilePath

class multiQC(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
        self.parentFastqc=self.parentQC+'/fastqc_results'
    def worker_multiQC(self):
        from os import listdir as ls
        sampleFolder=ls(self.parentFastqc)
        for sample in sampleFolder:
            fastqcZip=[f'{self.parentFastqc}/{sample}/{_zip}' for _zip in ls(f'{self.parentFastqc}/{sample}') if '.zip' in _zip]
            print(fastqcZip)
            self.process_multiQC(fastqcZip)
            del fastqcZip
    def process_multiQC(self,files:str):
        from QC import QC
        _bashWriter=QC._bashWriter
        del QC
        fileName=f"{self.parentScripts}/multiqc_.sh"
        _outdir=self.parentQC+'/fastqc_results/'+_key
        _name=' '.join(files)
        _input=_name
        command=f"multiqc {_input} --outdir {_outdir};\n"
        _bashWriter(command=command,fileName=fileName,fastqc=True)
        del command,_input,_name,_outdir,fileName,_bashWriter