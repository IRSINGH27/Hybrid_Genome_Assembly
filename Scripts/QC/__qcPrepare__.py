import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import _bashWriterPrePared

class QC(FilePath.resultFolder):
    def __init__(self):
        super().__init__()
    def worker_QC(self):
        filesDict=self.worker_Files2Dict()
        print(filesDict)
        for key in filesDict.keys():
            if bool(filesDict[key]['Hi-Seq']):
                _name=filesDict[key]['Hi-Seq']
                _outdir=self.parentQC+'/fastqc_results/'+key
                _fileName=f"{self.parentScripts}/fastqc_.sh"
                if type(_name) is list:
                    for j in _name:
                        _input=f'{self.parentSample}/{key}/{j}'
                        self.fastqc(fileName=_fileName,_name=_name,_outdir=_outdir,_input=_input)
                else:
                    _input=f'{self.parentSample}/{key}/{_name}'
                    self.fastqc(fileName=_fileName,_name=_name,_outdir=_outdir,_input=_input)
            if bool(filesDict[key]['NanoPore']):
                _name=filesDict[key]['NanoPore']
                _outdir=self.parentQC+'/nanoqc_results/'+key
                _fileName=f"{self.parentScripts}/nanoqc_.sh"
                _input=f'{self.parentSample}/{key}/{_name}'
                self._nano(fileName=_fileName,_name=_name,_outdir=_outdir,_input=_input),
    def fastqc(self,fileName:str,_name,_outdir:str,_input:str):
        command=f"fastqc {_input} -o {_outdir} -t 25;\n"
        _bashWriterPrePared(command=command,fileName=fileName,fastqc=True)
        else:
            command=f"fastqc {_input} -o {_outdir} -t 25;\n"
            _bashWriterPrePared(command=command,fileName=fileName,fastqc=True)
    def _nano(self,fileName:str,_name,_outdir:str,_input:str):
        def nanoqc():
            command=f"#nanoQC {_input} -o {_outdir};\n"
            _bashWriterPrePared(command=command,fileName=fileName,fastqc=False)
        def nanoplot():
            command=f"NanoPlot -t 25 --fastq {_input} --raw --N50 -o {_outdir} --verbose > {_outdir}/_NanoPlot_.log;\n"
            _bashWriterPrePared(command=command,fileName=fileName,fastqc=False)
        nanoqc()
        nanoplot()
    



