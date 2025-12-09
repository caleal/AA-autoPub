import docx
from docx.shared import Pt
from docx.shared import Inches

# FILES SAVED AS "ID - TITLE.DOCX"
# Extremely cringe and will break once the way the docs are saved in publications site changes
# Research document file obtained from OJS is separated in the following below 
##############################################################################
### ORIGINAL VERSIONS PARSE LIKE THIS (mod 23) ###############################
##############################################################################
# docVer
# 0
# lineNum
# 0                      ORIGINAL VERSION
# 1                      BATCH TITLE: <BATCH TITLE>
# 2                      Research abstract ID: <ID> ID PULLED AT INDEX 22:28
# 3                      Similarity Index Score: <INDEX SCORE>
# 4                      Research Title
# 5                      <RESEARCH TITLE>
# 6                      Research Authors
# 7                      <RESEARCH AUTHORS>
# 8                      Research Adviser
# 9                      <RESEARCH ADVISER>
# 10                     Research Discipline
# 11                     <RESEARCH DISCIPLINE>
# 12                     Introduction
# 13                     <INTRODUCTION>
# 14                     Methods
# 15                     <METHODS>
# 16                     Results
# 17                     <RESULTS>
# 18                     Discussion
# 19                     <DISCUSSION>
# 20                     Keywords
# 21                     <KEYWORDS>
# 22                     /n
##############################################################################
### ENDORSED VERSIONS PARSE LIKE THIS (mod 11) ###############################
##############################################################################
# docver
# 1
# lineNum                1.0 line spacing 
# 0                      <TITLE> -                 bold centered 
# 1                      Research Authors -        bold centered    2.5 pt
# 2                      <RESEARCH AUTHORS> -           centered    10 pt
# 3                      Research Adviser -        bold centered    2.5 pt
# 4                      <RESEARCH ADVISER> -           centered    10 pt
# 5                      Research Discipline -     bold centered    2.5 pt
# 6                      <RESEARCH DISCIPLINE> -        centered    10 pt
# 7                      <RESEARCH CONTENT> -           justified   10 pt
# 8                      Keywords -                bold left        2.5 pt
# 9                      <KEYWORDS> -                   left        10 pt
# 10                     /n                        end


### Variable Assignment
title = 0 # Title Exists
ID = " " # e.g. bxxxxx-yyyy, only pulls the bxxxxx values
docTitle = " " # Research Abstract Title
doc = docx.Document('Research_Document.docx')
lineNum = 0 # Iterator for lines between Documents
docVer = 0 # Iterator to alternate btwn og and endorsed ver; 0 = og 1 = endorsed
existing = 1 # Bandaid solution because some of the abstracts are still missing so the program will ignore those

### DOC SETUP
targetDoc = docx.Document()
targetDoc_sections = targetDoc.sections
for section in targetDoc_sections: # Margins
	section.top_margin = Inches(0.5)
	section.left_margin = Inches(0.5)
	section.right_margin = Inches(0.5)
	section.bottom_margin = Inches(0.5)

# BUILDING UP THE DOC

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
			docTitle = ID + " - " + (para.text[:127]).strip() + ".docx" # Some titles are extremely long
			print("Generating File: " + docTitle)
			title = 0
		elif("Research Abstract ID:" in para.text):
			##print(para.text[22:28]) # Bandaid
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
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text)
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				targetRun.bold = True
			elif(lineNum % 11 == 3):
				# RESEARCH AUTHORS
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(2.5)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run("Research Authors")
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				targetRun.bold = True
				# TARGET PARAGRAPH
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(10)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text)
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
			elif(lineNum % 11 == 5):
				# RESEARCH ADVISER
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(2.5)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run("Research Adviser")
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				targetRun.bold = True
				# TARGET PARAGRAPH
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(10)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text)
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
			elif(lineNum % 11 == 7):
				# RESEARCH DISCIPLINE
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(2.5)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run("Research Discipline")
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				targetRun.bold = True
				# TARGET PARAGRAPH
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
				targetPara_format.line_spacing = 1.0
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text)
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
			elif(lineNum % 11 == 8):
				# RESEARCH CONTENT
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.JUSTIFY
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(10)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text.replace("\n", ""))
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
			elif(lineNum % 11 == 10):
				# KEYWORDS
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.LEFT
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(2.5)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run("Keywords")
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				targetRun.bold = True
				# TARGET PARAGRAPH
				targetPara = targetDoc.add_paragraph()
				# FORMATTING ON A PARAGRAPH LEVEL
				targetPara_format = targetPara.paragraph_format
				targetPara_format.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.LEFT
				targetPara_format.line_spacing = 1.0
				targetPara_format.space_after = Pt(10)
				# FORMATTING ON A TEXT LEVEL
				targetRun = targetPara.add_run(para.text)
				targetRun.font.name = 'Times New Roman'
				targetRun.font.size = Pt(10)
				# SAVE
				targetDoc.save(docTitle)
				targetDoc = docx.Document()
				# SETUP
				targetDoc_sections = targetDoc.sections
				for section in targetDoc_sections: # Margins
					section.top_margin = Inches(0.5)
					section.left_margin = Inches(0.5)
					section.right_margin = Inches(0.5)
					section.bottom_margin = Inches(0.5)
				docVer = 0
				lineNum = 0
	
	