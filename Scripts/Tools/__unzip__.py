def _unzip(file,outdir):
    from zipfile import ZipFile
    with ZipFile(file,'r') as filehandler:
        filehandler.extractall(outdir)