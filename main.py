import os
from datetime import date

#Daten Sammeln

#Eigene Daten

Vorname = input("Enter your first name: ")
Name = input("Enter your last name: ")

STR_eigen = input("Enter your street: ")
NR_eigen = input("Enter your house number: ")
ORT_eigen = input("Enter your city: ")
while True:
    PLZ_eigen = input("Enter your postal code: ")
    try:
        PLZ_eigen = int(PLZ_eigen)
        if 10000 <= PLZ_eigen <= 99999:
            break
        else:
            print("Please enter valid postal code.")
    except ValueError:
        print("Please enter a valid postal code.")
phone_number = input("Enter your phone number: ")
email = input("Enter your email: ")
occupation = input("Enter your desired occupation(-title): ")
#Firmen Daten
company_name = input("Enter the companies name: ")
Name_part = ""
FirstName_part = ""
AnsprechpartnerVorhanden = False
while True:
    AnsprechpartnerVorhanden_ant = input("Is a Representative given? (Y/N): ").strip().lower()
    if AnsprechpartnerVorhanden_ant== "y":
        AnsprechpartnerVorhanden = True
        break
    elif AnsprechpartnerVorhanden_ant== "n":
        AnsprechpartnerVorhanden = False
        break
    else:
        print("please enter either 'y' or 'n'.")
is_woman = False
if AnsprechpartnerVorhanden:
    while True:
        is_woman_ant = input("Is a Representative Female? (Y/N): ").strip().lower()
        if is_woman_ant == "y":
            is_woman = True
            break
        elif is_woman_ant == "n":
            is_woman = False
            break
        else:
            print("please enter either 'y' or 'n'.")
    Name_part = input("Enter Representative (first-)name: ")
    FirstName_part = input("Enter Representative (last-)name: ")

STR_firma = input("Enter Company street: ")
NR_firma = input("Enter Company house number: ")
ORT_firma = input("Enter Company city: ")
while True:
    PLZ_firma = input("Enter Company postal code: ")
    try:
        PLZ_firma = int(PLZ_firma)
        if 10000 <= PLZ_firma <= 99999:
            break
        else:
            print("Please enter a valid postal code.")
    except ValueError:
        print("Please enter valid postal code.")

while True:
    do_german_ant = input("Create a german version too? (Y/N): ").strip().lower()
    if do_german_ant == "y":
        do_german = True
        break
    elif do_german_ant == "n":
        do_german = False
        break
    else:
        print("please enter either 'y' or 'n'.")


print("\nAll necessary Information collected \n\n...processing...\n")

#Datei erstellen
heute = date.today()

with open("cover_letter.txt", "w",encoding="utf-8") as file_en:
    file_en.write(Vorname + " " + Name + "\n")
    file_en.write(STR_eigen+ " " + NR_eigen + "\n")
    file_en.write(str(PLZ_eigen) + " " + str(ORT_eigen) + "\n")
    file_en.write(phone_number + "\n" + email + "\n\n")

    file_en.write(company_name +"\n")
    if AnsprechpartnerVorhanden:
        file_en.write(Name_part + " " + FirstName_part + "\n")
    file_en.write(STR_firma + " " + NR_firma + "\n")
    file_en.write(str(PLZ_firma) + " " + str(ORT_firma) + "\n")
    file_en.write(ORT_eigen + ", " + str(heute) + "\n\n")
    file_en.write("Applikation for a job as a " + occupation + ".\n")
    file_en.write("I came across your job posting with great interest and would like to apply for the advertised position.\n The opportunities within your company caught my attention." + ".\n\n")
    file_en.write("I believe I have the necessary qualities to contribute successfully to this position." + "\n")
    file_en.write("Through previous experiences and personal motivation, I have developed key skills that will support me in this role." + "\n")
    file_en.write("I am especially motivated by the opportunity to grow in this field and become part of a dedicated team." + "\n\n")
    file_en.write("I look forward to the opportunity for a personal interview." + "\n")
    file_en.write("Please find my documents attached for your review." + "\n\n")
    file_en.write("Kind regards," + "\n")
    file_en.write(Vorname +" "+ Name +  "\n")
aktuelles_verzeichnis = os.getcwd()
print("Cover Letter Created successfully! \nAt: " + os.path.join(aktuelles_verzeichnis, "cover_letter.txt")+"\n")

if do_german:
    with open("Anschreiben.txt", "w",encoding="utf-8") as file_de:
        file_de.write(Vorname + " " + Name + "\n")
        file_de.write(STR_eigen + " " + NR_eigen + "\n")
        file_de.write(str(PLZ_eigen) + " " + str(ORT_eigen) + "\n")
        file_de.write(phone_number + "\n" + email + "\n\n")

        file_de.write(company_name + "\n")
        if AnsprechpartnerVorhanden:
            file_de.write(Name_part + " " + FirstName_part + "\n")
        file_de.write(STR_firma + " " + NR_firma + "\n")
        file_de.write(str(PLZ_firma) + " " + str(ORT_firma) + "\n\n")
        file_de.write("Bewerbung um eine Stelle als " + occupation + ".\n")
        file_de.write("Mit großem Interesse habe ich Ihre Ausschreibung gelesen und bewerbe mich hiermit um die ausgeschriebene Position.\n Besonders die Möglichkeiten in Ihrem Unternehmen haben meine Aufmerksamkeit geweckt." + ".\n\n")
        file_de.write("Ich bin überzeugt, dass ich die nötigen Voraussetzungen mitbringe, um diese Position erfolgreich auszufüllen." + "\n")
        file_de.write("Durch bisherige Erfahrungen sowie meine persönliche Motivation konnte ich wichtige Fähigkeiten entwickeln, die mir bei dieser Tätigkeit zugutekommen." + "\n")
        file_de.write("Besonders die Aussicht, mich in diesem Bereich weiterzuentwickeln und Teil eines engagierten Teams zu werden, motiviert mich sehr." + "\n\n")
        file_de.write("Über eine Einladung zu einem persönlichen Gespräch freue ich mich sehr." + "\n")
        file_de.write("Im Anhang finden Sie meine Unterlagen zur weiteren Ansicht." + "\n\n")
        file_de.write("Mit freundlichen Grüßen" + "\n")
        file_de.write(Vorname +" "+ Name + "\n\n\n")
        file_de.write(ORT_eigen + ", den " + str(heute) + "_______________" +"\n\n")
    print("\nAnschreiben erfolgreich erstellt! \nUnter: " + os.path.join(aktuelles_verzeichnis, "Anschreiben.txt")+"\n")


