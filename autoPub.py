# AUTOMATION
import os
import time
import docReader
import autoPub_config as config

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

#######################
# Abstract Processing #
#######################

abstractArray = docReader.readDoc()
				
###########################################
# OJS AUTOMATION RELATED CODE STARTS HERE #
###########################################
# SELENIUM SETUP
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome()

######################################
# THESE ARE THE SAME ACROSS ALL RUNS #
######################################

# OJS
driver.get('https://ojs.aaresearchindex.com/')
driver.find_element(By.LINK_TEXT,"Login").click();

driver.implicitly_wait(20)
driver.execute_script("document.body.style.zoom='50%'")

user = "ojsmanager@ascendensasia.com"
passw = "Ojsm#220615!"

# LOGIN
driver.find_element(By.ID, "username").send_keys(user)
time.sleep(.33);

driver.find_element(By.ID, "password").send_keys(passw)
time.sleep(.33);

login = driver.find_element(By.CLASS_NAME, "submit").click();
time.sleep(0.33);

driver.implicitly_wait(5)

# PROFILE
driver.find_element(By.CLASS_NAME, "profile").click();
time.sleep(0.33);

# DASHBOARD
driver.find_element(By.LINK_TEXT,"Dashboard").click();
time.sleep(0.33);

driver.find_element(By.CLASS_NAME, "pkpButton").click();
time.sleep(0.33);

# BESTLINK
# Change this to the EXACT institution listed in the OJS platform
bcp = driver.find_element(By.LINK_TEXT, config.group); # CONFIG
bcp.click();
time.sleep(0.33);

start = driver.find_element(By.LINK_TEXT, "Start A New Submission");
start.click();

while True: # Very inefficient but I cannot be assed
	# CREATE NEW SUBMISSION
	completed = 0
	ID = input("Input ID: ")
	for abstract in abstractArray:	
		if(abstract.get("docID") == ID):
			##########################
			# START A NEW SUBMISSION #
			##########################
			# TITLE
			#iFrames my beloved
			iframe = driver.find_element(By.ID, "startSubmission-title-control_ifr");
			driver.switch_to.frame(iframe)
			driver.find_element(By.CLASS_NAME, "mce-content-body").send_keys(abstract.get("docTitle"));
			time.sleep(0.2);

			# GO BACK
			# If find_element randomly fails it probably is because of this
			driver.switch_to.default_content();

			# PRIVACY CONSENT
			driver.find_element(By.NAME, "privacyConsent").click();
			time.sleep(0.2);

			# BEGIN SUBMISSION
			driver.find_element(By.XPATH, "//button[@label='Begin Submission']").click();
			time.sleep(0.2);

			###########################
			# SUBMISSION DETAILS PAGE #
			###########################
			time.sleep(1)

			# TITLE AUTOFILLS

			# KEYWORDS
			
			for keyws in abstract.get("docKeywords").split(", "):
				#print(keyws)
				driver.find_element(By.XPATH, "//input[@id='titleAbstract-keywords-control-en']").send_keys(keyws + "\n");
				time.sleep(0.1);

			# iFrames my beloathed
			iframe = driver.find_element(By.ID, "titleAbstract-abstract-control-en_ifr");
			driver.switch_to.frame(iframe)
			driver.find_element(By.CLASS_NAME, "mce-content-body").send_keys(abstract.get("docContent"));

			time.sleep(0.1);
			# GO BACK
			driver.switch_to.default_content();

			# GO NEXT
			driver.find_element(By.XPATH, '//button[@class="pkpButton inline-flex relative items-center gap-x-1  text-lg-semibold bg-primary border-transparent text-on-dark hover:bg-hover hover:text-on-dark disabled:bg-disabled disabled:text-disabled py-[0.4375rem] px-3 border rounded"]').click();
			time.sleep(1);

			#######################
			# FILE UPLOADING PAGE # 
			#######################
			fileLoc = abstract.get("docTitle")
			fileLoc = fileLoc.replace(":", "")
			fileLoc = fileLoc.replace("'", "")
			fileLoc = fileLoc.replace("&", "")
			fileLoc = fileLoc.replace("\"", "")
			fileLoc = fileLoc.replace("%", "")
			fileLoc = fileLoc.replace("?", "")
			fileLoc = fileLoc.replace("\\", "")
			fileLoc = fileLoc.replace("/", "")
			fileLoc = (abstract.get("docID") + " - " + fileLoc[:127].strip() + ".docx")

			fileLoc = os.path.join(os.path.dirname(__file__), fileLoc);
			uploadFile = os.path.abspath(fileLoc);

			driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(uploadFile);

			driver.find_element(By.XPATH, '//*[@id="app"]/div[3]/main/div/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/div/ul/li/div/div[2]/span/button[1]').click();

			time.sleep(1);

			# GO NEXT
			driver.find_element(By.XPATH, '//button[@class="pkpButton inline-flex relative items-center gap-x-1  text-lg-semibold bg-primary border-transparent text-on-dark hover:bg-hover hover:text-on-dark disabled:bg-disabled disabled:text-disabled py-[0.4375rem] px-3 border rounded"]').click();
			time.sleep(1);
			#####################
			# CONTRIBUTORS PAGE # 
			#####################
			for authName in abstract.get("docAuthors").split(", "):
				addContributor = driver.find_element(By.XPATH, '//*[@id="app"]/div[3]/main/div/div/div[2]/div[4]/div/div/div[2]/div/div/div[1]/div/div/button[3]')
				addContributor.click();
				time.sleep(0.1);

				# Given Name
				driver.find_element(By.XPATH, '//*[@id="contributor-givenName-control-en"]').send_keys(authName);
				time.sleep(0.1);

				# EMAIL
				driver.find_element(By.XPATH, '//*[@id="contributor-email-control"]').send_keys("ojsmanager@ascendensasia.com");
				time.sleep(0.1);

				#Country
				driver.find_element(By.XPATH, '//*[@id="contributor-country-control"]').send_keys("Philippines");
				time.sleep(0.1);

				# Save
				driver.find_element(By.XPATH, '//*[@label="Save"]').click();

				time.sleep(1);

			advisor = abstract.get("docAdvisor")
			addContributor = driver.find_element(By.XPATH, '//*[@id="app"]/div[3]/main/div/div/div[2]/div[4]/div/div/div[2]/div/div/div[1]/div/div/button[3]')
			addContributor.click();
			time.sleep(0.1);

			# Given Name
			driver.find_element(By.XPATH, '//*[@id="contributor-givenName-control-en"]').send_keys(advisor);
			time.sleep(0.1);

			# EMail
			driver.find_element(By.XPATH, '//*[@id="contributor-email-control"]').send_keys("ojsmanager@ascendensasia.com");
			time.sleep(0.1);

			#Country
			driver.find_element(By.XPATH, '//*[@id="contributor-country-control"]').send_keys("Philippines");
			time.sleep(0.1);

			# Save
			driver.find_element(By.XPATH, '//*[@label="Save"]').click();
			input("\nDouble check any errors in the names, press any key to continue with the submission and publication process...")

			# GO NEXT
			driver.find_element(By.XPATH, '//button[@class="pkpButton inline-flex relative items-center gap-x-1  text-lg-semibold bg-primary border-transparent text-on-dark hover:bg-hover hover:text-on-dark disabled:bg-disabled disabled:text-disabled py-[0.4375rem] px-3 border rounded"]').click();
			time.sleep(0.1);

			#################
			# COMMENTS PAGE # 
			#################

			# GO NEXT
			driver.execute_script("window.scrollBy(0, 500);")
			time.sleep(0.1)

			driver.find_element(By.XPATH, '//button[@class="pkpButton inline-flex relative items-center gap-x-1  text-lg-semibold bg-primary border-transparent text-on-dark hover:bg-hover hover:text-on-dark disabled:bg-disabled disabled:text-disabled py-[0.4375rem] px-3 border rounded"]').click();
			time.sleep(1);

			###############
			# SUBMIT PAGE #
			###############
			driver.execute_script("window.scrollBy(0, 1500);")
			time.sleep(0.1)

			driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/main/div/div/div[3]/button[3]').click();
			time.sleep(1)

			##################
			# CONFIRM SUBMIT #
			##################
			modal = driver.find_element(By.XPATH, "//div[@class='modal']");
			time.sleep(1)
			if(modal.is_displayed()):
				driver.find_element(By.CSS_SELECTOR, "div.flex.items-center.gap-x-4.p-12 > button").click();
			#print("Success")
			#submit.click();
			driver.switch_to.default_content();

			# EDITOR DASHBOARD
			driver.find_element(By.CSS_SELECTOR, "#pv_id_2_0_header > div > a").click();

			# ACTIVE SUBMISSIONS
			driver.find_element(By.CSS_SELECTOR, "#pv_id_2_0_1 > div.transition-shadow.duration-200 > a").click();
			time.sleep(3)
			##########################
			tableID = driver.find_element(By.XPATH, "//table[@class = 'w-full max-w-full border-separate border-spacing-0']")
			rows = tableID.find_elements(By.TAG_NAME, "tr")
			while(completed == 0):
				for row in rows:
					if(completed == 1):
						break 
					r = row.find_elements(By.TAG_NAME, "td")
					if (len(r) != 0):
						if(completed == 1):
							break 
						col = row.find_elements(By.TAG_NAME, "th")
						if (len(col) > 0):
							if(r[1].text == 'Submission'):
								for c in col:
									if(completed == 1):
											break 
									if(len(c.text.split(" — ")) > 1):
										subTitle = c.text.split(" — ")[1]
										if (subTitle == abstract.get("docTitle")):
											#print("Matched")
											#print((c.text.split(" — "))[1])
											match = "//button[@aria-describedby=\"submission-title-" + r[0].text + "\"]"
											print(match)
											driver.find_element(By.XPATH, match).click()
											time.sleep(2)
										###############
										# COPYEDITING #
										###############

										# ACCEPT AND SKIP REVIEW
										driver.find_element(By.CSS_SELECTOR, "div > div.pkp-modal-scroll-container.relative.mt-6.flex-1.overflow-y-scroll > div > div > div.flex.w-full.flex-col.border-y.border-e.border-s.border-light > div.flex-grow > div > div.w-96.border-s.border-light > div.border-b.border-light > div > button.pkpButton.inline-flex.relative.items-center.gap-x-1.text-lg-semibold.text-primary.border-light.hover\\:text-hover.disabled\\:text-disabled.bg-secondary.py-\\[0\\.4375rem\\].px-3.border.rounded").click()
										time.sleep(.33)

										# RECORD DECISION
										driver.find_element(By.CSS_SELECTOR, "#app > div.app__body > main > div > div > div.panel.panel--wide.decision__footer__panel > div > div.panelSection__content > div > button.pkpButton.inline-flex.relative.items-center.gap-x-1.text-lg-semibold.bg-primary.border-transparent.text-on-dark.hover\\:bg-hover.hover\\:text-on-dark.disabled\\:bg-disabled.disabled\\:text-disabled.py-\\[0\\.4375rem\\].px-3.border.rounded").click()
										time.sleep(.33)

										# VIEW SUBMISSION SUMMARY
										driver.find_element(By.CSS_SELECTOR, "div.flex.items-center.gap-x-4.p-10.ps-24 > a").click()
										time.sleep(0.33)

										######################
										# SEND TO PRODUCTION #
										######################
										driver.find_element(By.CSS_SELECTOR, "div > div.pkp-modal-scroll-container.relative.mt-6.flex-1.overflow-y-scroll > div > div > div.flex.w-full.flex-col.border-y.border-e.border-s.border-light > div.flex-grow > div > div.w-96.border-s.border-light > div.border-b.border-light > div > button.pkpButton.inline-flex.relative.items-center.gap-x-1.text-lg-semibold.bg-primary.border-transparent.text-on-dark.hover\\:bg-hover.hover\\:text-on-dark.disabled\\:bg-disabled.disabled\\:text-disabled.py-\\[0\\.4375rem\\].px-3.border.rounded").click();

										driver.find_element(By.CSS_SELECTOR, "div.listPanel__body > div > ul > li:nth-child(1) > div > label > div.selectSubmissionFileListItem__selector > input[type=checkbox]").click();
										time.sleep(.2)

										driver.find_element(By.CSS_SELECTOR, "#app > div.app__body > main > div > div > div.panel.panel--wide.decision__footer__panel > div > div.panelSection__content > div > button.pkpButton.inline-flex.relative.items-center.gap-x-1.text-lg-semibold.bg-primary.border-transparent.text-on-dark.hover\\:bg-hover.hover\\:text-on-dark.disabled\\:bg-disabled.disabled\\:text-disabled.py-\\[0\\.4375rem\\].px-3.border.rounded").click();
										time.sleep(.2)

										driver.find_element(By.CSS_SELECTOR, "div.flex.items-center.gap-x-4.p-10.ps-24 > a").click();

										###############
										# PUBLICATION #
										###############
										# Schedule for Publication 1
										driver.find_element(By.CSS_SELECTOR, "div.flex.w-full.flex-col.border-y.border-e.border-s.border-light > div.flex-grow > div > div.w-96.border-s.border-light > div.border-b.border-light > div > button.pkpButton.inline-flex.relative.items-center.gap-x-1.text-lg-semibold.bg-primary.border-transparent.text-on-dark.hover\\:bg-hover.hover\\:text-on-dark.disabled\\:bg-disabled.disabled\\:text-disabled.py-\\[0\\.4375rem\\].px-3.border.rounded").click();
										time.sleep(.2)

										# Schedule for Publication 2
										driver.find_element(By.CSS_SELECTOR, "div.pkp-modal-scroll-container.relative.mt-6.flex-1.overflow-y-scroll > div > div > div.flex.w-full.flex-col.border-y.border-e.border-s.border-light > div.flex-grow > div > div > div.flex.justify-between.border-b.border-light.p-4 > div:nth-child(2) > div > button:nth-child(2)").click();

										# SELECT ISSUE
										driver.find_element(By.ID, "assignToIssue-issueId-control").send_keys(config.journal) # CONFIG
										time.sleep(.2)

										# SAVE
										driver.find_element(By.XPATH, '/html/body/div[2]/div[2]/div/div/div[2]/div/div/div/div/div/div[3]/div/div/div/div/form/div/div/div/button').click();
										time.sleep(.2)

										# SCHEDULE
										driver.find_element(By.XPATH, '//button[@label="Schedule For Publication"]').click();
										time.sleep(1)

										# BANDAID
										driver.get("https://ojs.aaresearchindex.com/index.php/index/user/profile")

										driver.find_element(By.CLASS_NAME, "pkpButton").click();
										time.sleep(0.33);

										# BESTLINK
										# Change this to the EXACT institution listed in the OJS platform
										bcp = driver.find_element(By.LINK_TEXT, config.group); # CONFIG
										bcp.click();
										time.sleep(0.33);

										driver.find_element(By.LINK_TEXT, 'Start A New Submission').click();
										time.sleep(.5)
										completed = 1
										break
									else:
										print(c.text)
			continue

while True:
	pass