def hmmPandas(file):
    import pandas as pd
    with open(file,'r')as filehandler:
        raw_content=filehandler.read().split('\n')[1:-1]
    header='target_name,accession,query_name,accession_1,e_value,score,bias,e_value_1,score_1,bias_1,exp,reg,clu,ov,env,dom,rep,inc,description_of_target'.split(',')
    content=[i for i in raw_content if '#'!=i[0]]
    data=[content_prepare(i) for i in content]
    df=pd.DataFrame.from_records(data,columns=header)
    return df

def content_prepare(_content):
    from re import split
    result_content=[i for i in split(r'\s{1}',_content) if ''!=i]
    return result_content
def test():
    _path='/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly/Results/Tree/Genes/sample_26/hmm_result/1.1.1.205.tsv'
    val=hmmPandas(_path)
    return val