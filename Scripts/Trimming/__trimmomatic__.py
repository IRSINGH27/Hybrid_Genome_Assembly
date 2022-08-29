import sys
<<<<<<< HEAD
import zipfile
sys.path.insert(0,"../Scripts")
import FilePath

def _unzip(file,outdir):
    from zipfile import ZipFile
    with ZipFile(file,'r') as filehandler:
        filehandler.extractall(outdir)

def ls(path):
    from os import listdir
    return listdir(path)

class Trimmomatic(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.fastqc_dict={}
        self.dict_fastqc()
    def dict_fastqc(self):
        for i in ls(self.parentQC+"/fastqc_results"):
            sample_file=self.parentQC+"/fastqc_results/"+i
            file=[sample_file+'/'+j for j in ls(sample_file) if '.zip' in j]
            temp_list=[]
            for j in file:
                _unzip(j,outdir=sample_file)
                df=self.pandas_fastqc(j.replace('.zip','')+'/fastqc_data.txt')
                temp_list.append(df)
            self.fastqc_dict[i]=temp_list
            del temp_list,sample_file,file
    def pandas_fastqc(self,file):
        import pandas as pd
        with open(file,'r') as filehandler:
            content=filehandler.read().split('\n')[0:-1]
        _index=[i for i in range(len(content)) if '>>' in content[i]]
        result_index=[]
        for i in _index:
            if 'Per base sequence quality' in content[i]:
                result_index.append(i+1)
                next_i=_index[_index.index(i)+1]-1
                result_index.append(next_i)
                del next_i
        del _index
        raw_record=[i.split('\t') for i in content[result_index[0]:result_index[1]]]
        df=pd.DataFrame.from_records(raw_record[1::],columns=raw_record[0])
        return df
=======
sys.path.insert(0,"../Scripts")
import FilePath
>>>>>>> 50eee06a5725471b3bf14546a37f51d0151383f0
