Students_in_AIML_D_section = {
    "PAMULURI SUJITH KUMAR REDDY": {"percentage": 50},
    "PANDIKALA ASWINI": {"percentage": 60},
    "PARASA SRUJAN": {"percentage": 55},
    "PARCHURU RAKESH": {"percentage": 65},
    "PARLAPALLI AVULANNAGARI VYSHNAVA REDDY": {"percentage": 70},
    "PASALA HEMA CHARAN TEJA": {"percentage": 60},
    "PASUPULETI SREEJA": {"percentage": 58},
    "PATHAN TAHASEEN": {"percentage": 62},
    "PEERLA SRINATH REDDY": {"percentage": 55},
    "PENNAM BHARATH": {"percentage": 60},
    "PERLA VENKATA SAI SINDHU": {"percentage": 58},
    "PESIM SUREKHA": {"percentage": 62},
    "PILLEM VEDANAND": {"percentage": 55},
    "PINNAPU REDDY DASARADHA RAMA REDDY": {"percentage": 60},
    "PIRANGI GOWTHAM": {"percentage": 0},
    "PITTU NAGA ARAVIND REDDY": {"percentage": 0},
    "PORALLA SAHASRA": {"percentage": 0},
    "POTHIREDDY CHARITHA": {"percentage": 0},
    "PUCHAKAYALA VENKATA ANIL KUMAR RAJU": {"percentage": 0},
    "PULAGAMPALLI RAJESH": {"percentage": 0},
    "PULLURU GANGOTHRI": {"percentage": 0},
    "PUTHIREDDY THUSHITHA": {"percentage": 0},
    "PUTTA MADHULIKA": {"percentage": 0},
    "R.LUKITHA": {"percentage": 0},
    "RAKESH D": {"percentage": 0},
    "RAMIREDDY GOWRINATH REDDY": {"percentage": 0},
    "RAMISETTI DUSHWANTH": {"percentage": 0},
    "RANGA AJAY": {"percentage": 0},
    "RAYACHOTY SATISH": {"percentage": 0},
    "REVILLA.RAM CHARAN TEJA": {"percentage": 0},
    "RUPARAJU DINESH KASI VISWANADH": {"percentage": 0},
    "S MAHIDHAR": {"percentage": 0},
    "S MUNI SAIRAMESH": {"percentage": 0},
    "SABARINATHAN S": {"percentage": 0},
    "SAI VENKATA DEEPIKA MUNNANGI": {"percentage": 0},
    "SAKALA VENKATA SAI": {"percentage": 0},
    "SAKTHIVEL K": {"percentage": 0},
    "SALVA DHANUSH": {"percentage": 0},
    "SANA VIKHYATHAA": {"percentage": 0},
    "SANGATI RADHIKA": {"percentage": 0},
    "SANNAMURI NAGA VISHNU": {"percentage": 0},
    "SAVARAM KARTHIK KUMAR": {"percentage": 0},
    "SAYYAD JAMEELA BEGAM": {"percentage": 0},
    "SHAIK ABDUL MALIK": {"percentage": 0},
    "SHAIK AFRID": {"percentage": 0},
    "SHAIK ENAS": {"percentage": 0},
    "SHAIK IMRAN": {"percentage": 0},
    "SHAIK MAHAMMAD AKHIL": {"percentage": 0},
    "SHAIK MAHAMMAD ARIF": {"percentage": 0},
    "SHAIK MOHAMMED HUSSAIN": {"percentage": 0},
    "SHAIK REHAAN": {"percentage": 0},
    "SHAIK SAIDAVALI": {"percentage": 0},
}
def mark_attendance():
    for name in Students_in_AIML_D_section:
        while True:  # keeps asking until correct input
            status = input(f"{name} present? (p/a): ").lower()

            if status == "p":
                Students_in_AIML_D_section[name]["percentage"] += 1
                break
            elif status == "a":
                Students_in_AIML_D_section[name]["percentage"] -= 2
                break
            else:
                print("Wrong input. Enter only 'p' or 'a'.")
        
        print(f"{name}: {Students_in_AIML_D_section[name]['percentage']}")
        

mark_attendance()
