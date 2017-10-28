#!/usr/bin/env python3
import os
import re
import shutil

def upperCamel(str):
    components = re.split('\W',str)
    return "".join(x.title() for x in components)

components = []

# copy readme files
for root, dirs, files in os.walk('./vue-mdc-adapter/components'):
	for file in files:
		if (file == ('README.md')):
			path = os.path.join(root,file) 
			component = upperCamel(os.path.basename(root))
			components.append(component)
			target = component + '.md'
			shutil.copy(path,target)			

components.sort()

with open('_Sidebar.md',"w") as sidebar:
	sidebar.write("* [{0}]({0})\n".format('Home'))
	sidebar.write("* [{0}]({1})\n".format('Demo','https://stasson.github.io/vue-mdc-adapter/'))
	sidebar.write("* [{0}]({1})\n".format('Getting Started','Components'))
	sidebar.write("* [{0}]({0})\n".format('Contributing'))
	sidebar.write("---  \n")
	for component in components:
		if (component != 'Components'):
			sidebar.write("* [{0}]({0})\n".format(component))
