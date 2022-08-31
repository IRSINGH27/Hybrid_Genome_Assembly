import sys
sys.path.insert(0,"../Scripts")
from .__path__ import ParentPath
from Tools import _folderCreation
class Files2Dict(ParentPath):
	def __init__(self):
		super().__init__()
		from os import listdir as ls
		self.ls=ls
	def worker_Files2Dict(self):
		filesDict={}
		samples=self.ls(self.parentSample)
		for i in samples:
			temp_dict=self.process_Files2Dict(i)
			filesDict[i]=temp_dict
		return filesDict
	def process_Files2Dict(self,_path):
		items=self.ls(self.parentSample+'/'+_path)
		return_dict={}
		nanopore_file=[]
		hiseq_file=[]
		for i in items:
			if 'Hi_Seq' in i:
				hiseq_file.append(i)
			else:
				nanopore_file.append(i)
		return_dict={'Hi-Seq':hiseq_file,'NanoPore':nanopore_file}
		return return_dict

class resultFolder(Files2Dict):
	def __init__(self):
		super().__init__()
	def worker_resultFolder(self):
		filesDict=self.worker_Files2Dict()
		for key in filesDict.keys():
			self.process_resultFolder(key)
	def process_resultFolder(self,name):
		_path=self.parentQC+'/[folder_list]/'+name
		_folder_list="fastqc_results,nanoqc_results,quast".split(',')
		for i in _folder_list:
			_folderCreation(_path.replace('[folder_list]',i))
