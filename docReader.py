import docx


def readDoc():
	abstractArray = []
	title = 0 # Title Exists
	ID = " " # e.g. bxxxxx-yyyy, only pulls the bxxxxx values
	docTitle = " " # Research Abstract Title
	doc = docx.Document('Research_Document.docx') # Change to whatever the masterfile is
	lineNum = 0 # Iterator for lines between Documents
	docVer = 0 # Iterator to alternate btwn og and endorsed ver; 0 = og 1 = endorsed
	existing = 1 # Bandaid solution because some of the abstracts are still missing so the program will ignore those
	for para in doc.paragraphs:
		if "ORIGINAL VERSION" in para.text:
			docVer = 0
			lineNum = 0
		if(docVer == 0):
			if(title == 1):
				# ILLEGAL CHARACTERS
				para.text = para.text.replace(":", "")
				para.text = para.text.replace("'", "")
				para.text = para.text.replace("&", "")
				para.text = para.text.replace("\"", "")
				para.text = para.text.replace("%", "")
				para.text = para.text.replace("?", "")
				para.text = para.text.replace("\\", "")
				para.text = para.text.replace("/", "")
				title = para.text
				docTitle = ID + " - " + para.text[:127].strip() + ".docx" # Some titles are extremely long
				print("Stored " + docTitle)
				title = 0

			elif("Research Abstract ID:" in para.text):
				ID = para.text[22:28]
			elif("Research Title" in para.text):
				title = 1
			lineNum += 1
			if (lineNum % 23 == 0):
				docVer = 1
				lineNum = 0
				existing = 0
				continue
		elif (docVer == 1): # Pulling data from copy-edited abstracts
			if not para.text and existing == 0: # Bandaid Solution
				("Missing Abstract!\n")
				docVer = 0
			else:
				existing = 1
				lineNum += 1
				if(lineNum % 11 == 1):
					# TITLE
					docTitle = para.text
				elif(lineNum % 11 == 3):
					# AUTHORS
					auths = para.text
				elif(lineNum % 11 == 5):
					# ADVISOR
					advisor = para.text
				elif(lineNum % 11 == 8):
					# RESEARCH CONTENT
					cont = para.text
				elif(lineNum % 11 == 10):
					# KEYWORDS
					keywords = para.text
					#print(title)
					absDict = dict(docID = ID, docTitle = docTitle, docAuthors = auths, docAdvisor = advisor, docContent = cont, docKeywords = keywords)
					abstractArray.append(absDict)
					docVer = 0
					lineNum = 0
	return abstractArray