def _folderCreation(name):
    from os.path import exists
    from os import makedirs as mkdir
    if exists(name):
        pass
    else:
        mkdir(name)
    del exists,mkdir