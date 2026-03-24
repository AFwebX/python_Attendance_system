print("""
    ╔═══════════════════════════════════════════╗
    ║   📚 ATTENDANCE MANAGEMENT SYSTEM 📚      ║
    ║       For AIML-D Section                  ║
    ╚═══════════════════════════════════════════╝
""")
# student names data
Students_in_AIML_D_section = {
    "PAMULURI SUJITH KUMAR REDDY": {"reg_no": "AIML001", "percentage": 50},
    "PANDIKALA ASWINI": {"reg_no": "AIML002", "percentage": 60},
    "PARASA SRUJAN": {"reg_no": "AIML003", "percentage": 55},
    "PARCHURU RAKESH": {"reg_no": "AIML004", "percentage": 65},
    "PARLAPALLI AVULANNAGARI VYSHNAVA REDDY": {"reg_no": "AIML005", "percentage": 70},
    "PASALA HEMA CHARAN TEJA": {"reg_no": "AIML006", "percentage": 62},
    "PASUPULETI SREEJA": {"reg_no": "AIML007", "percentage": 58},
    "PATHAN TAHASEEN": {"reg_no": "AIML008", "percentage": 68},
    "PEERLA SRINATH REDDY": {"reg_no": "AIML009", "percentage": 52},
    "PENNAM BHARATH": {"reg_no": "AIML010", "percentage": 61},
    "PERLA VENKATA SAI SINDHU": {"reg_no": "AIML011", "percentage": 59},
    "PESIM SUREKHA": {"reg_no": "AIML012", "percentage": 63},
    "PILLEM VEDANAND": {"reg_no": "AIML013", "percentage": 54},
    "PINNAPU REDDY DASARADHA RAMA REDDY": {"reg_no": "AIML014", "percentage": 67},
    "PIRANGI GOWTHAM": {"reg_no": "AIML015", "percentage": 45},
    "PITTU NAGA ARAVIND REDDY": {"reg_no": "AIML016", "percentage": 48},
    "PORALLA SAHASRA": {"reg_no": "AIML017", "percentage": 51},
    "POTHIREDDY CHARITHA": {"reg_no": "AIML018", "percentage": 56},
    "PUCHAKAYALA VENKATA ANIL KUMAR RAJU": {"reg_no": "AIML019", "percentage": 64},
    "PULAGAMPALLI RAJESH": {"reg_no": "AIML020", "percentage": 57},
    "PULLURU GANGOTHRI": {"reg_no": "AIML021", "percentage": 66},
    "PUTHIREDDY THUSHITHA": {"reg_no": "AIML022", "percentage": 49},
    "PUTTA MADHULIKA": {"reg_no": "AIML023", "percentage": 72},
    "R.LUKITHA": {"reg_no": "AIML024", "percentage": 53},
    "RAKESH D": {"reg_no": "AIML025", "percentage": 69},
    "RAMIREDDY GOWRINATH REDDY": {"reg_no": "AIML026", "percentage": 47},
    "RAMISETTI DUSHWANTH": {"reg_no": "AIML027", "percentage": 71},
    "RANGA AJAY": {"reg_no": "AIML028", "percentage": 46},
    "RAYACHOTY SATISH": {"reg_no": "AIML029", "percentage": 74},
    "REVILLA.RAM CHARAN TEJA": {"reg_no": "AIML030", "percentage": 52},
    "RUPARAJU DINESH KASI VISWANADH": {"reg_no": "AIML031", "percentage": 73},
    "S MAHIDHAR": {"reg_no": "AIML032", "percentage": 50},
    "S MUNI SAIRAMESH": {"reg_no": "AIML033", "percentage": 61},
    "SABARINATHAN S": {"reg_no": "AIML034", "percentage": 58},
    "SAI VENKATA DEEPIKA MUNNANGI": {"reg_no": "AIML035", "percentage": 75},
    "SAKALA VENKATA SAI": {"reg_no": "AIML036", "percentage": 51},
    "SAKTHIVEL K": {"reg_no": "AIML037", "percentage": 67},
    "SALVA DHANUSH": {"reg_no": "AIML038", "percentage": 44},
    "SANA VIKHYATHAA": {"reg_no": "AIML039", "percentage": 65},
    "SANGATI RADHIKA": {"reg_no": "AIML040", "percentage": 59},
    "SANNAMURI NAGA VISHNU": {"reg_no": "AIML041", "percentage": 70},
    "SAVARAM KARTHIK KUMAR": {"reg_no": "AIML042", "percentage": 48},
    "SAYYAD JAMEELA BEGAM": {"reg_no": "AIML043", "percentage": 76},
    "SHAIK ABDUL MALIK": {"reg_no": "AIML044", "percentage": 53},
    "SHAIK AFRID": {"reg_no": "AIML045", "percentage": 64},
    "SHAIK ENAS": {"reg_no": "AIML046", "percentage": 47},
    "SHAIK IMRAN": {"reg_no": "AIML047", "percentage": 72},
    "SHAIK MAHAMMAD AKHIL": {"reg_no": "AIML048", "percentage": 55},
    "SHAIK MAHAMMAD ARIF": {"reg_no": "AIML049", "percentage": 66},
    "SHAIK MOHAMMED HUSSAIN": {"reg_no": "AIML050", "percentage": 49},
    "SHAIK REHAAN": {"reg_no": "AIML051", "percentage": 73},
    "SHAIK SAIDAVALI": {"reg_no": "AIML052", "percentage": 52},
}

# periods ni index ga chupiyadaniki idi, 0 period undadu kabatti leisure period pettanu, 1-8 period index lo untayi
Time_table_of_Periods = ["leisure" ,"Maths","Python", "English", "Engineering Graphics", "Machine Learning", "IKS", "Design thinking", "Data Science"]


def Attendence_system_AIML_D_section():

    while True:  
           Period_input = int(input("Which period you are taking class (1-8): "))
           if Period_input in range(1, 9):
               print(f"Taking attendance for period {Period_input}...")
               break
           else:
                print("We have only 8 periods per day. Please enter a valid period number between 1 and 8.")

    print(f"Taking attendance for subject {Time_table_of_Periods[Period_input]}")

    print("""
        ╔═══════════════════════════════════════════╗
        ║   📋 AIML-D SECTION STUDENT LIST 📋       ║
        ╚═══════════════════════════════════════════╝
    """)
    
    print(f"Total Students: {len(Students_in_AIML_D_section)}\n")
    print("Student Name with Register Number:\n")

    for name in Students_in_AIML_D_section:
        while True: 
            status = input(f"REG NO: {Students_in_AIML_D_section[name]['reg_no']} --- {name}\npresent? (p/a): ").lower()

            if status == "p":
                if Period_input >= 1 and Period_input <= 3:
                    Students_in_AIML_D_section[name]["percentage"] += 0.12
                elif Period_input >= 4 and Period_input <= 8:
                    Students_in_AIML_D_section[name]["percentage"] += 0.08
                break
            elif status == "a":
                if Period_input >= 1 and Period_input <= 3:
                    Students_in_AIML_D_section[name]["percentage"] -= 2 * 0.12
                elif Period_input >= 4 and Period_input <= 8:
                    Students_in_AIML_D_section[name]["percentage"] -= 2 * 0.08
                break
            else:
                print("Wrong input. Enter only 'p' or 'a'.")
        print(f"{name} have {Students_in_AIML_D_section[name]['percentage']} % attendance")

Attendence_system_AIML_D_section()
        
