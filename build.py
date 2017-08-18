#!/usr/bin/env python3
import os
import re
import shutil

def upperCamel(str):
    components = re.split('\W',str)
    return "".join(x.title() for x in components)

# copy readme files
for root, dirs, files in os.walk('./vue-mdc-adapter/src/components'):
	for file in files:
		if (file == ('README.md')):
			path = os.path.join(root,file) 
			target = upperCamel(os.path.basename(root))  + '.md'
			shutil.copy(path,target)			

