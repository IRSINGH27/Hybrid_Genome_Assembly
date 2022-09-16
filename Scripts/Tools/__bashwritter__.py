def _bashWriterPrePared(command:str,fileName:str,fastqc:bool):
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
    del exists,filehandler,firstTimeContent,command

def _bashWriterAssembly(command:str,fileName:str,annotation:bool):
    from os.path import exists
    match annotation:
        case False:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate unicycler_evn;\n"
        case True:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate annotation_assembly;\n"
    if exists(fileName):
        with open(fileName,'a') as filehandler:
            filehandler.write(command)
    else:
        with open(fileName,'a') as filehandler:
            filehandler.write(firstTimeContent)
            filehandler.write(command)
    del exists,filehandler,firstTimeContent,command

def _bashWriterMuscle(command:str,fileName:str,muscle:bool):
    from os.path import exists
    match muscle:
        case False:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate unicycler_evn;\n"
        case True:
            firstTimeContent="#!/bin/bash\nsource ~/miniconda3/etc/profile.d/conda.sh;\nconda activate muscle;\n"
    if exists(fileName):
        with open(fileName,'a') as filehandler:
            filehandler.write(command)
    else:
        with open(fileName,'a') as filehandler:
            filehandler.write(firstTimeContent)
            filehandler.write(command)
    del exists,filehandler,firstTimeContent,command
