Students_in_AIML_D_section = {
    "PAMULURI SUJITH KUMAR REDDY": {"percentage": 50},
    "PANDIKALA ASWINI": {"percentage": 60},
    "PARASA SRUJAN": {"percentage": 55},
    "PARCHURU RAKESH": {"percentage": 65},
    "PARLAPALLI AVULANNAGARI VYSHNAVA REDDY": {"percentage": 70},
    "PASALA HEMA CHARAN TEJA": {"percentage": 62},
    "PASUPULETI SREEJA": {"percentage": 58},
    "PATHAN TAHASEEN": {"percentage": 68},
    "PEERLA SRINATH REDDY": {"percentage": 52},
    "PENNAM BHARATH": {"percentage": 61},
    "PERLA VENKATA SAI SINDHU": {"percentage": 59},
    "PESIM SUREKHA": {"percentage": 63},
    "PILLEM VEDANAND": {"percentage": 54},
    "PINNAPU REDDY DASARADHA RAMA REDDY": {"percentage": 67},
    "PIRANGI GOWTHAM": {"percentage": 45},
    "PITTU NAGA ARAVIND REDDY": {"percentage": 48},
    "PORALLA SAHASRA": {"percentage": 51},
    "POTHIREDDY CHARITHA": {"percentage": 56},
    "PUCHAKAYALA VENKATA ANIL KUMAR RAJU": {"percentage": 64},
    "PULAGAMPALLI RAJESH": {"percentage": 57},
    "PULLURU GANGOTHRI": {"percentage": 66},
    "PUTHIREDDY THUSHITHA": {"percentage": 49},
    "PUTTA MADHULIKA": {"percentage": 72},
    "R.LUKITHA": {"percentage": 53},
    "RAKESH D": {"percentage": 69},
    "RAMIREDDY GOWRINATH REDDY": {"percentage": 47},
    "RAMISETTI DUSHWANTH": {"percentage": 71},
    "RANGA AJAY": {"percentage": 46},
    "RAYACHOTY SATISH": {"percentage": 74},
    "REVILLA.RAM CHARAN TEJA": {"percentage": 52},
    "RUPARAJU DINESH KASI VISWANADH": {"percentage": 73},
    "S MAHIDHAR": {"percentage": 50},
    "S MUNI SAIRAMESH": {"percentage": 61},
    "SABARINATHAN S": {"percentage": 58},
    "SAI VENKATA DEEPIKA MUNNANGI": {"percentage": 75},
    "SAKALA VENKATA SAI": {"percentage": 51},
    "SAKTHIVEL K": {"percentage": 67},
    "SALVA DHANUSH": {"percentage": 44},
    "SANA VIKHYATHAA": {"percentage": 65},
    "SANGATI RADHIKA": {"percentage": 59},
    "SANNAMURI NAGA VISHNU": {"percentage": 70},
    "SAVARAM KARTHIK KUMAR": {"percentage": 48},
    "SAYYAD JAMEELA BEGAM": {"percentage": 76},
    "SHAIK ABDUL MALIK": {"percentage": 53},
    "SHAIK AFRID": {"percentage": 64},
    "SHAIK ENAS": {"percentage": 47},
    "SHAIK IMRAN": {"percentage": 72},
    "SHAIK MAHAMMAD AKHIL": {"percentage": 55},
    "SHAIK MAHAMMAD ARIF": {"percentage": 66},
    "SHAIK MOHAMMED HUSSAIN": {"percentage": 49},
    "SHAIK REHAAN": {"percentage": 73},
    "SHAIK SAIDAVALI": {"percentage": 52},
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