_parentPath="/home/aswin/irsingh/Rotation/rotation_1/Hybrid_Genome_Assembly"
class ParentPath:
	def __init__(self):
		self.parentPath=_parentPath
		self.folderList()
	def folderList(self):
		self.parentResult=self.parentPath+'/'+'Results'
		self._folderCreation(self.parentResult)
		self.parentQC=self.parentPath+'/'+'Quality_Control'
		self._folderCreation(self.parentQC)
		self.parentSample=self.parentPath+'/Sample_files'
		self.parentScripts=self.parentPath+'/Scripts'
		self._folderCreation(self.parentScripts)
	def _folderCreation(self,name):
		from os.path import exists
		from os import makedirs as mkdir
		if exists(name):
			pass
		else:
			mkdir(name)
		del exists,mkdir
if __name__=='__main__':
	ParentPath()
