import sys
import os
sys.path.insert(0,"../Scripts")
from Tools import _folderCreation

_parentPath=os.getcwd()
class ParentPath:
	def __init__(self):
		self.parentPath=_parentPath
		self.folderList()
	def folderList(self):
		self.parentResult=self.parentPath+'/'+'Results'
		_folderCreation(self.parentResult)
		self.parentQC=self.parentPath+'/'+'Quality_Control'
		_folderCreation(self.parentQC)
		self.parentSample=self.parentPath+'/Sample_files'
		self.parentScripts=self.parentPath+'/Scripts'
		_folderCreation(self.parentScripts)
if __name__=='__main__':
	ParentPath()
