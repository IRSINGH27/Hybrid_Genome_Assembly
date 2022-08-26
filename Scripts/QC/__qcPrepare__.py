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
                self.fastqc(filesDict[key]['Hi-Seq'],key)
            if bool(filesDict[key]['NanoPore']):
                self._nano(filesDict[key]['NanoPore'],key)
    def fastqc(self,_name:list,_key:str):
        fileName=f"{self.parentScripts}/fastqc_.sh"
        _outdir=self.parentQC+'/fastqc_results/'+_key
        for i in _name:
            _input=f'{self.parentSample}/{_key}/{i}'
            command=f"fastqc {_input} -o {_outdir} -t 25;\n"
            self._bashWriter(command=command,fileName=fileName,fastqc=True)
    def _nano(self,_name:list,_key:str):
        fileName=f"{self.parentScripts}/nanoqc_.sh"
        _outdir=self.parentQC+'/nanoqc_results/'+_key
        _name=_name[0]
        _input=f'{self.parentSample}/{_key}/{_name}'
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



