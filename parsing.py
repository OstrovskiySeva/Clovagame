from bs4 import BeautifulSoup
import requests
import random

def mains():
	clovar = {}
	zapis = False
	dates = []
	
	response = requests.get('https://diktanty.online/alfavitnyj-spisok-slov/?ysclid=mosoyi1h9d51325418')
	soup = BeautifulSoup(response.text, 'lxml')
	
	#print(soup.prettify())
	header = soup.find_all('div', class_='entry-content clearfix')
	get = header[0].find_all('p', recursive=False)
	#print(get)
	
	texts=[]
	for i in range(1, len(get), 2):
		text = get[i].get_text()
		texts.append(text.split())
	byk = []
	for i in range(0, len(get), 2):
		text_z = get[i].get_text()
		clovar[text_z] = []
		byk.append(text_z)
	
	texts1 = []
	
	for i in range(0, len(texts)):
			for j in range(0, len(texts[i])):
				if not texts[i][j] == '|':
					texts1.append([])
					texts1[i].append(texts[i][j])	
	
	texts = []
	for t in texts1:
		if t:
			texts.append(t)	
	
	for i in range(0, len(texts)):
			clovar[byk[i]] = texts[i]
	
	x = None
	run = True
	while run:
		print("+")
		if not x:		
			vvod = input()
		else:
			while True:
				print("ввод")
				vvod = input()
				if x[-1] != "ь" and nach != "ь" and nach != "ы":
					if x[-1] == vvod[0]:
						if not vvod in dates:
							break
				else:
					if x[-2] == vvod[0]:
						if not vvod in dates:
							break
		if vvod == "exit":
			run = False
		else:
			nach = vvod[-1].upper()
			dates.append(vvod)
			while True:
				if nach != "Ь" and nach != "Ъ" and nach != "Ы":
					num_ran = random.randint(0, len(clovar[nach]))
					if not clovar[nach][num_ran] in dates:
						x = clovar[nach][num_ran]
						dares.append(x)
						break	
				else:
					nach = vvod[-2].upper()
					num_ran = random.randint(0, len(clovar[nach]))
					if not clovar[nach][num_ran] in dates:
						x = clovar[nach][num_ran]
						dates.append(x)
						break
			print(x)			
			
mains()