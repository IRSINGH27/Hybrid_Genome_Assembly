import sys
sys.path.insert(0,"../Scripts")
from Tools import _folderCreation
import pandas as pd
from requests import get



_path='/home/aswin/irsingh/Rotation/rotation_1/evac_supplementary_data'
irsingh_path='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/'

class UniPort_API:
    def __init__(self):
        self.ec_genes=pd.read_csv(f'{_path}/ec_genes.tsv',sep='\t',index_col=0)
        # self.ec_genes=["Translation initiation factor IF-3"]
        self.ec_genes.set_index('EC',inplace=True)
        # self.organism_list=pd.read_csv(f'{_path}/phylo_work_organism.tsv',sep='\t',index_col=[0,1,2])
    def test(self):
        return 1
    def worker(self):
        # for i in self.organism_list.index:
        taxid_list=["908290","1736364","29429","1010610","1736256","374424","410"]
        for i in taxid_list:
            for j in self.ec_genes.index:
                # taxid=self.organism_list.at[i,'5']
                taxid=i
                print(taxid,j)
                ec=j
                value=self._requests_getter(_taxid=taxid,_ec=ec)
                if 'None'== value:
                    self._protein_folder(_ec=ec,_value=value,error=True,_taxid=taxid)
                else:
                    self._protein_folder(_ec=ec,_value=value,error=False)
    def _requests_getter(self,_taxid,_ec):
        # _protein="%20".join(_ec.split(' '))
        from requests import get
        import re
        if ',' in _ec:
            _ec='%2C'.join(_ec.split(','))
        # command=f"https://www.ebi.ac.uk/proteins/api/proteins?offset=0&size=100&protein={_protein}&taxid={_taxid}"
        command=f"https://www.ebi.ac.uk/proteins/api/proteins?offset=0&size=100&ec={_ec}&taxid={_taxid}"
        value=get(command,headers={'Accept':'text/x-fasta'})
        if value.ok :
            value = value.text
            if bool(value):
                # if len(re.findall(r'[>]tr[|]|sp[|]',value))>1:
                    # value=self._value_selector(value)
                value=value.replace('OX=','taxid=')
                return value
            else:
                return "None"
        else:
            return 'None' 
    def _protein_folder(self,_ec,_value, error:bool,_taxid='None'):
        _folderCreation(f'{irsingh_path}/Tree/All_Proteins/')
        match error:
            case False:
                with open(f'{irsingh_path}/Tree/All_Proteins/{_ec}.fasta','a') as filehandler:
                    filehandler.write(_value)
            case True:
                with open(f'{irsingh_path}/Tree/All_Proteins/Not_found.txt','a') as filehandler:
                    filehandler.write(_ec+'\t'+_taxid+'\n')

    def _value_selector(self,_value):
        import re
        dict_temp={}
        t_value=re.split(r'[>]tr[|]|sp[|]',_value)[1::]
        for i in range(len(t_value)):
            _temp=t_value[i].split('\n',1)[1].replace('\n','')
            dict_temp[len(_temp)]=i
        max_len=max(list(dict_temp.keys()))
        return_value='>'+t_value[dict_temp[max_len]]
        return return_value