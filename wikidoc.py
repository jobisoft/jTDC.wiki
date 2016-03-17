#!/usr/bin/python

##############################################################################
#                                                                            #
# Copyright 2015, John Bieling                                               #
#                                                                            #
# This program is free software; you can redistribute it and/or modify       #
# it under the terms of the GNU General Public License as published by       #
# the Free Software Foundation; either version 2 of the License, or          #
# any later version.                                                         #
#                                                                            #
# This program is distributed in the hope that it will be useful,            #
# but WITHOUT ANY WARRANTY; without even the implied warranty of             #
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the              #
# GNU General Public License for more details.                               #
#                                                                            #
# You should have received a copy of the GNU General Public License          #
# along with this program; if not, write to the Free Software                #
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA #
#                                                                            #
##############################################################################

import sys, string, os, time

def getFilesInDirectory(dir, FailOnError = True):
	if os.path.exists(dir):
		return next(os.walk(dir))[2]
	elif not FailOnError:
		return False
	else:
		print "Folder <"+ dir +"> does not exist. Aborting."
		sys.exit(0)

def getTitleFromFilename(file):
	base = os.path.splitext(file)[0]
	if file == "Home.md":
		return "Preface"
	else:
		return base.replace("-"," ")

def includeFile(file):
	html = list()
	html.append("<h1>" + getTitleFromFilename(file) + "</h1>")
	with open (file, "r") as myfile:
    		html.append(myfile.read())
	
	return "\n".join(html)

def extractStartStop(startString, endString , filestr):
	return filestr[filestr.find(startString)+len(startString):filestr.find(endString)].strip('\n\r ')


def getExtraData(file):
	extraData = {}

	try:
		with open (file, "r") as myfile:
    			filecontent = myfile.read()
			extraData["Style"] = extractStartStop("<!-- WIKIDOC STYLE", "WIKIDOC STYLE -->" , filecontent)
			temp = extractStartStop("<!-- WIKIDOC DEFINITIONS", "WIKIDOC DEFINITIONS -->" , filecontent)

			extraData["Title"] = "Title"
			extraData["Header"] = "Header"
			extraData["Filebasename"] = "Filebasename"
			return extraData

	except Exception as error: 
    		print "Could not read file " + file + "!\n"
		exit

	


##############################################################################
### Main #####################################################################
##############################################################################

# Home.md must be present and it must contain special comments with additional
# informations
extraData = getExtraData("Home.md")

# Build html
html = list()
html.append("<html>")
html.append("<head>")
html.append("<title>" + extraData["Title"] + "</title>")
html.append("<STYLE type='text/css'>")
html.append(extraData["Style"])
html.append("</head>")
html.append("<body>")
html.append("<div class='cover'>" + extraData["Title"] + "<br><span class='generated'>generated " +  time.strftime("%d.%m.%Y") + "</span></div>")

# Append Home.md with special treatment
html.append(includeFile("Home.md"))

# get markdown files
files = sorted(getFilesInDirectory("."), key=lambda s: s.lower())

# Append all other files, except Home.md
for file in files:
	if file.endswith(".md") and not file == "Home.md":
		html.append(includeFile(file))
	

html.append("</body></html>")

# Write html into file
print "\n".join(html)