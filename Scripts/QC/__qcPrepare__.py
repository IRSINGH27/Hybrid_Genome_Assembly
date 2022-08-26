import sys
sys.path.insert(0,"../Scripts")
import FilePath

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
                _input=f'{self.parentSample}/{key}/{i}'
                self.fastqc(fileName=_fileName,_name=_name,_outdir=_outdir,_input=_input)
            if bool(filesDict[key]['NanoPore']):
                _name=filesDict[key]['NanoPore']
                _outdir=self.parentQC+'/nanoqc_results/'+key
                _fileName=f"{self.parentScripts}/nanoqc_.sh"
                _input=f'{self.parentSample}/{key}/{_name}'
                self._nano(fileName=_fileName,_name=_name,_outdir=_outdir,_input=_input),
    def fastqc(self,fileName:str,_name,_outdir:str,_input:str):
        if type(_name) is list:
            for i in _name:
                command=f"fastqc {_input} -o {_outdir} -t 25;\n"
                self._bashWriter(command=command,fileName=fileName,fastqc=True)
        else:
            command=f"fastqc {_input} -o {_outdir} -t 25;\n"
            self._bashWriter(command=command,fileName=fileName,fastqc=True)
    def _nano(self,fileName:str,_name,_outdir:str,_input:str):
        def nanoqc():
            command=f"#nanoQC {_input} -o {_outdir};\n"
            self._bashWriter(command=command,fileName=fileName,fastqc=False)
        def nanoplot():
            command=f"NanoPlot -t 25 --fastq {_input} --raw --N50 -o {_outdir} --verbose > {_outdir}/_NanoPlot_.log;\n"
            self._bashWriter(command=command,fileName=fileName,fastqc=False)
        nanoqc()
        nanoplot()
    def _bashWriter(self,command:str,fileName:str,fastqc:bool):
        from os.path import exists
        match fastqc:
            case True:
                firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh\nconda activate wgs_prepare\n"
            case False:
                firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh\nconda activate Nano_qc_env\n"
        if exists(fileName):
            with open(fileName,'a') as filehandler:
                filehandler.write(command)
        else:
            with open(fileName,'a') as filehandler:
                filehandler.write(firstTimeContent)
                filehandler.write(command)
            pass
        del exists,filehandler,firstTimeContent,command



