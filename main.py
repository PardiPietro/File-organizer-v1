import os 
import shutil

#SCELTA DEL PERCORSO DELLA CARTELLA DOVE STANNO I FILE DA ORGANIZZARE
folder_path = input("Inserisci il percorso della cartella: ")

#SE LA CARTELLA NON ESISTE 
if not os.path.exists(folder_path):
    print("Cartella non trovata")
    exit
#DIZIONARIO DI ESTENSIONI DEI FILE DA ORGANIZZARE
file_types = {
    "Images": [".jpg",".png",".jpeg"],
    "Documents":[".pdf", ".txt"],
    "Others":[]
}

#CREA LISTA DEI FILE DENTRO LA FOLDER_PATH
files = os.listdir(folder_path)


for file in files:
    file_path = os.path.join(folder_path, file)#CREA IL PERCORSO CHE DEVE FARE IL FILE 

    if os.path.isdir(file_path):#CONDIZIONE SE IL PERCORSO ESISTE CONTINUA 
        continue

    moved = False

    for folder, extensions in file_types.items():
        if any(file.lower().endswith(ext) for ext in extensions):#CONDIZIONE CHE VERIFICA SE L'ESTENSIONE è UNA DI QUELLE NEL DIZIONARIO
            dest_folder = os.path.join(folder_path,folder)#CREA IL PERCORSO DELLA CARTELLA DOVE ANDRà MESSO IL FILE
            os.makedirs(dest_folder,exist_ok=True)#CREA LA CARTELLA SE NON ESISTE

            shutil.move(file_path,os.path.join(dest_folder,file))#MUOVE IL FILE NELLA CARTELLA APPENA CREATA O/E VERIFICATA 
            print(f"{file} spostato in {folder}")
            moved = True
            break

    if not moved:
        dest_folder = os.path.join(folder_path,"Others")#SE L'ESTENSIONE NON è NEL DIZIONARIO VERRà IL FILE VERRà SPOSTATO IN OTHERS (UNA CARTELLA GENERICA)
        os.makedirs(dest_folder, exist_ok=True)#CREA CARTELLA SE NON ESISTE
        shutil.move(file_path,os.path.join(dest_folder,file))#MUOVE FILE
        print(f"{file} spostato in Others") 


print("Organizzazione completata")
    


