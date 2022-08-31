def _bashWriterQC(command:str,fileName:str,fastqc:bool):
    from os.path import exists
    match fastqc:
        case True:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate wgs_prepare;\n"
        case False:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate Nano_qc_env;\n"
    if exists(fileName):
        with open(fileName,'a') as filehandler:
            filehandler.write(command)
    else:
        with open(fileName,'a') as filehandler:
            filehandler.write(firstTimeContent)
            filehandler.write(command)
        pass
    del exists,filehandler,firstTimeContent,command

def _bashWriterTrim(command:str,fileName:str):
    from os.path import exists
    firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh\nconda activate wgs_prepare\n"
    if exists(fileName):
        with open(fileName,'a') as filehandler:
            filehandler.write(command)
    else:
        with open(fileName,'a') as filehandler:
            filehandler.write(firstTimeContent)
            filehandler.write(command)
        pass
    del exists,filehandler,firstTimeContent,command