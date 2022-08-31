import sys
sys.path.insert(0,"../Scripts")
import FilePath
from Tools import _unzip
from Tools import ls
from Tools import _folderCreation
from Tools import _bashWriterPrePared

class Prepare_Trimmomatic(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.fastqc_dict={}
        self.dict_fastqc()
    def dict_fastqc(self):
        for i in [i for i in ls(self.parentQC+"/fastqc_results") if '.tsv' not in i]:
            sample_file=self.parentQC+"/fastqc_results/"+i
            file=[sample_file+'/'+j for j in ls(sample_file) if '.zip' in j]
            temp_dict={}
            for j in file:
                _unzip(j,outdir=sample_file)
                _read_name=j.split('/')[-1].replace('.zip','')
                df=self.pandas_fastqc(j.replace('.zip','')+'/fastqc_data.txt',_read_name)
                temp_dict.update(df)
                # temp_list.append(df)
            self.fastqc_dict[i]=temp_dict
            del sample_file,file
        self.dict_correction()
        return self.fastqc_dict

    def dict_correction(self):
        for i in self.fastqc_dict.keys():
            heading=[]
            tailing=[]
            for j in self.fastqc_dict[i].keys():
                heading.append(self.fastqc_dict[i][j]['Heading'])
                tailing.append(self.fastqc_dict[i][j]['Tailing'])
            heading=max(heading)
            tailing=max(tailing)
            self.fastqc_dict[i]={'Heading':heading,'Tailing':tailing}

    def pandas_fastqc(self,file,_name):
        import pandas as pd
        import re
        with open(file,'r') as filehandler:
            content=filehandler.read().split('\n')[0:-1]
        seq_length=re.findall(r'\d+',[i for i in content if bool(re.findall(r'Sequence\s+length\s+\d+',i))][0])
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
        df=df.set_index('#Base')
        for i in df.index:
            for j in df.columns:
                df.at[i,j]=float(df.at[i,j])
        return_val=[]
        temp_dict={}
        if df[df.loc[::,'Lower Quartile']<=20].empty:
            temp_dict[_name]={"Heading":0,"Tailing":0}
        else:
            val=df[df.loc[::,i]<20].index.tolist()
            return_val.append(val)
            return_val=self._list_correction(return_val)
            for i in seq_length:
                _dict=self._nearestBase(val=return_val,_seq_length=i)
                temp_dict[_name]=_dict
                del _dict
        return temp_dict

    def _nearestBase(self,_val:list,_seq_length:list):
        def closest(_val_2:list,_seqL:int,back:bool):
            _distance=[abs(i-_seqL) for i in _val_2]
            _min_dist_index=_distance.index(min(_distance))
            _return_val=_val[_min_dist_index]
            check=lambda x,y:x/y
            if back:
                if check(check,_seqL)>=.85:
                    return abs(_return_val-_seqL)
                else:
                    return 0
            else:
                return _return_val
        _dict_val={"Heading":closest(_val,int(_seq_length[0]),back=False),"Tailing":closest(_val,int(_seq_length[1]),back=True)}
        return _dict_val
    def _list_correction(self,elements:list,_seq_length):
        _50=_seq_length/2
        ret_list=[]
        for i in ret_list:
            if i >=_50:
                if '-' in i:
                    ret_list.append(i.split('-')[0])
                else:
                    ret_list.append(i)
            else:
                if '-' in i:
                    ret_list.append(i.split('-')[1])
                else:
                    ret_list.append(i)
        return ret_list

class Trimmomatic(FilePath.ParentPath):
    def __init__(self):
        super().__init__()
        self.fastqc_dict=Prepare_Trimmomatic()
        self.fastqc_dict=self.fastqc_dict.fastqc_dict
        self.times=1
        self.worker()
    def worker(self):
        bash_filename=f'{self.parentScripts}/trimmomatic.sh'
        for _key in self.fastqc_dict.keys():
            command=self.process(_key)
            _bashWriterPrePared(command=command,fileName=bash_filename,porechopper=False)
    def process(self,sample_id):
        fastq_file=' '.join([self.parentSample+f'/{sample_id}/{i}' for i in ls(self.parentSample+f'/{sample_id}') if 'Hi_Seq' in i])
        _heading,_tailing=self.fastqc_dict[sample_id]['Heading'],self.fastqc_dict[sample_id]['Tailing']
        command=self.command_generator(_heading=_heading,_tailing=_tailing,reads=fastq_file,sample=sample_id)
        return command
        pass
    def command_generator(self,_heading:int,_tailing:int,reads:str,sample:str):
        _folder=f'{self.parentResult}/Trimmed/{sample}'
        _baseout=f'{_folder}/Hi_Seq_T{self.times}_{sample}.fastq'
        _folderCreation(_folder)
        command=f"trimmomatic PE -threads 30 {reads} -baseout {_baseout} SLIDINGWINDOW:4:22 LEADING:22 TRAILING:22 MINLEN:35"
        if _heading!=0:
            work_heading=_heading
        else:
            temp_heading,temp_tailing=self._cropgetter(sample)
            work_heading=temp_heading
            del temp_heading,temp_tailing
        if _tailing!=0:
            work_tailing=_tailing
        else:
            temp_heading,temp_tailing=self._cropgetter(sample)
            work_tailing=temp_tailing
            del temp_heading,temp_tailing
        command=f'{command} HEADCROP:{work_heading} CROP:{work_tailing}&\n'
        return command

    def _cropgetter(self,sample_id):
        import pandas as pd
        _path=self.parentQC+'/fastqc_results'
        df=pd.read_csv(f'{_path}/trimming_table.tsv',sep='\t',index_col=0)
        _heading=df.at[sample_id,'Heading']
        _tailing=df.at[sample_id,'Tailing']-_heading
        return (_heading,_tailing)