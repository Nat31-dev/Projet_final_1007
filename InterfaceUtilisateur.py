import tkinter as tkinter
from tkinter import messagebox
import os
from model import model
from data import data_explorer 
import csv




def execute_prediction():
    """
    Assigne chaque variable dans la fonction de calcul du modele, puis execute le modele
    """
    erreur = False

    try:
        domaine_etude = liste_domaine[domaine.get()]
    except IndexError:
        messagebox.showerror(title="Erreur dans votre domaine", message="La valeur entrée doit être située dans la liste")
        erreur = True
    
    try:
        niveau_etude = liste_niveaux[niveau.get()]
    except IndexError:
        messagebox.showerror(title="Erreur dans votre niveaux d'etudes", message="La valeur entrée doit être située dans la liste")
        erreur = True

    try:
        gpa_before = float(gpa_avant.get())
        if(gpa_before < 0 or gpa_before > 4):
            messagebox.showerror(title="Erreur dans votre GPA", message="La valeur entrée doit être située entre 0 et 4 inclusivement")
            erreur = True
    except ValueError:
        messagebox.showerror(title="Erreur dans votre GPA", message="La valeur entrée doit être numérique")
        erreur = True

    try:
        heures = float(heure_ia_semaine.get())
        if(heures < 0):
            messagebox.showerror(title="Erreur dans les heures d'utilisation de l'IA", message="La valeur entrée doit être plus grande que 0")
            erreur = True
    except ValueError:
        messagebox.showerror(title="Erreur dans les heures d'utilisation de l'IA", message="La valeur entrée doit être numérique")
        erreur = True

    try:
        usage = liste_usages[usage_principal.get()]
    except IndexError:
        messagebox.showerror(title="Erreur dans votre usage de l'IA", message="La valeur entrée doit être située dans la liste")
        erreur = True

    try:
        prompt = liste_prompt[prompt_engineering.get()]
    except IndexError:
        messagebox.showerror(title="Erreur dans votre niveaux en prompt engineering", message="La valeur entrée doit être située dans la liste")
        erreur = True

    outils = outils_ia.get()
    if(type(outils) is not int or outils < 0 or outils > 10):
        erreur = True

    try:
        abonnement_payant = abonnement.get() == 1
    except ValueError:
        messagebox.showerror(title="Erreur dans votre abonnement payant", message="La valeur entrée doit être 1(actif) ou 0(inactif)")
        erreur = True

    try:
        etude_trad = float(etude.get())
        if(etude_trad < 0):
            messagebox.showerror(title="Erreur dans vos heures d'étude", message="La valeur entrée doit être plus grande que 0")
            erreur = True
    except ValueError:
        messagebox.showerror(title="Erreur dans vos heures d'étude", message="La valeur entrée doit être numérique")
        erreur = True

    dependance_percu = dependance.get()
    if(type(dependance_percu) is not int or dependance_percu < 0 or dependance_percu > 10):
        erreur = True

    try:
        politique_ia = liste_politique[politique.get()]
    except IndexError:
        messagebox.showerror(title="Erreur dans votre politique", message="La valeur entrée doit être située dans la liste")
        erreur = True
    
    anxieu = anxiete.get()
    if(type(anxieu) is not int or anxieu < 0 or anxieu > 10):
        erreur = True

    if(not erreur):
        stock = True
        if not stock:
            donne = data_explorer("donnees.csv")
            out = donne.df["Post_Semester_GPA"]
            donne.suprimer_categories(["Student_ID", "Post_Semester_GPA", "Skill_Retention_Score", "Burnout_Risk_Level"], True)
            mod = model(inputs=donne.df,output=out.values.ravel(),hidden_layer=10, iter_max=20000, rng_state=0, test_size=0.3,stocked=stock )
            print(mod.train())
            mod.save_model()
        else:
            donne = data_explorer("donnees.csv")
            out = donne.df["Post_Semester_GPA"]
            donne.suprimer_categories(["Student_ID", "Post_Semester_GPA", "Skill_Retention_Score", "Burnout_Risk_Level"], True)
            mod = model(file_path="model_file", inputs=donne.df,output=out.values.ravel(),hidden_layer=10, iter_max=20000, rng_state=0, test_size=0.3,stocked=stock)

        student = model.create_student(domaine_etude, niveau_etude, gpa_before, heures,
                                   usage, prompt, outils, abonnement_payant,
                                   etude_trad, dependance_percu, politique_ia,
                                   anxieu)
    
        new_gpa = mod.predict(student)
        if(new_gpa > 4):
            new_gpa = 4.0
        elif(new_gpa < 0):
            new_gpa = 0.0

        r2 = mod.R2_score()

        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "predictions.csv")
        with open(path, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([round(new_gpa, 3), r2])

        show_GPA(round(new_gpa, 3), r2)
        create_figure_tabs()


def create_figure_tabs():
    """
    Produit une fenetre pour chacune des figures
    """


    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
    i = 1
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            print(path)
            win = tkinter.Tk()
            figure = tkinter.PhotoImage(master=win, file=path)
            label = tkinter.Label(win, image=figure)
            label.image = figure
            label.pack()
            

def show_GPA(new_gpa : int, r2_score : int):
    """
    Produit une fenetre pour le nouveaux GPA, puis l'affiche
    """
    win = tkinter.Tk()
    win.title("Nouveaux GPA")
    label = tkinter.Label(win, text=f"Votre nouveau GPA serait : {new_gpa}", font=("Arial", 30, "bold"))
    label.pack()
    label_2 = tkinter.Label(win, text=f"L'indice de confiance R2 : {r2_score}", font=("Arial", 30, "bold"))
    label_2.pack()

            

window = tkinter.Tk()
window.geometry("500x500")
window.title("Calcul du GPA selon analyse de données sur l'étudiant")
icon = tkinter.PhotoImage(file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Images", "Polylogo.png"))
window.iconphoto(True, icon)
window.config(bg="#0d052c")


tkinter.Label(window, text = "Veuillez entrer les informations nécessaires : ", font=("Arial", 15, "bold")).grid(row=0, column=2)
tkinter.Label(window, bg="#0d052c").grid(row=1,column=0)
tkinter.Label(window, bg="#0d052c").grid(row=1,column=1)

tkinter.Label(window, text = "Quel est votre domaine d'études?").grid(row=4,column=0)
domaine = tkinter.IntVar()
liste_domaine = ["Humanities", "Medical", "Business", "STEM", "Arts"]
for i in range(len(liste_domaine)):
    radiobutton = tkinter.Radiobutton(window, text = liste_domaine[i], variable=domaine, value = i)
    radiobutton.grid(row=i + 2, column=1)
    radiobutton.config(indicatoron=0,
                       width= 20)
tkinter.Label(window, bg="#0d052c").grid(row=7, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=7, column=1)

tkinter.Label(window, text = "Quel est votre niveau d'études?").grid(row=9,column=0)
niveau = tkinter.IntVar()
liste_niveaux = ["Freshman", "Junior", "Sophomore", "Senior"]
for i in range(len(liste_niveaux)):
    radiobutton = tkinter.Radiobutton(window, text = liste_niveaux[i], variable=niveau, value = i)
    radiobutton.grid(row=i + 8, column=1)
    radiobutton.config(indicatoron=0,
                       width= 20)
tkinter.Label(window, bg="#0d052c").grid(row=12, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=12, column=1)

tkinter.Label(window, text = "Quel est votre GPA avant le semestre?").grid(row=13,column=0)
gpa_avant = tkinter.Entry(window)
gpa_avant.grid(row=13, column=1)
tkinter.Label(window, bg="#0d052c").grid(row=14, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=14, column=1)


tkinter.Label(window, text = "Combien d'heure utilisez-vous l'IA générative chaque semaine?").grid(row=15,column=0)
heure_ia_semaine = tkinter.Entry(window)
heure_ia_semaine.grid(row=15, column=1)
tkinter.Label(window, bg="#0d052c").grid(row=16, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=16, column=1)

tkinter.Label(window, text = "Quel est votre usage principale de l'IA?").grid(row=19,column=0)
usage_principal = tkinter.IntVar()
liste_usages = ["Copywriting/Drafting", "Ideation", "Summarizing_Reading", "Debugging/Troubleshooting", "Direct_Answer_Generation"]
for i in range(len(liste_usages)):
    radiobutton = tkinter.Radiobutton(window, text = liste_usages[i], variable=usage_principal, value = i)
    radiobutton.grid(row=i + 17, column=1)
    radiobutton.config(indicatoron=0,
                       width= 20)
tkinter.Label(window, bg="#0d052c").grid(row=22, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=22, column=1)

tkinter.Label(window, text = "Quel est votre niveau en « Prompt Engineering »?").grid(row=24,column=0)
prompt_engineering = tkinter.IntVar()
liste_prompt = ["Beginner", "Intermediate", "Advanced"]
for i in range(len(liste_prompt)):
    radiobutton = tkinter.Radiobutton(window, text = liste_prompt[i], variable=prompt_engineering, value = i)
    radiobutton.grid(row=i + 23, column=1)
    radiobutton.config(indicatoron=0,
                       width= 20)
tkinter.Label(window, bg="#0d052c").grid(row=26, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=26, column=1)

tkinter.Label(window, text = "Combien d'outils d'IA utilisez-vous?").grid(row=27,column=0)
outils_ia = tkinter.Scale(window,
                      from_ = 0,
                      to = 10,
                      length = 146,
                      orient="horizontal",
                      font=("Arial",10, "bold"),
                      tickinterval=10,
                      resolution= 1)
outils_ia.grid(row=27, column=1)
tkinter.Label(window, bg="#0d052c").grid(row=28, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=28, column=1)

tkinter.Label(window, text = "Possédez-vous un abonnement payant?").grid(row=29,column=0)
abonnement = tkinter.IntVar()
checkbox = tkinter.Checkbutton(window, variable = abonnement, onvalue=1, offvalue=0)
checkbox.grid(row=29, column=1)
checkbox.config(font=("Arial", 15, "bold"),
                activebackground = "#ffffff",
                activeforeground = "#000000",
                padx= 60,
                )
tkinter.Label(window, bg="#0d052c").grid(row=30, column=0)
tkinter.Label(window, bg="#0d052c").grid(row=30, column=1)





tkinter.Label(window, text = "Quelle est la politique de votre institution face à l'IA?").grid(row=4,column=3)
politique = tkinter.IntVar()
liste_politique = ["Allowed_With_Citation", "Strict_Ban", "Actively_Encouraged"]
for i in range(len(liste_politique)):
    radiobutton = tkinter.Radiobutton(window, text = liste_politique[i], variable=politique, value = i)
    radiobutton.grid(row=i + 3, column=4)
    radiobutton.config(indicatoron=0,
                       width= 20)




tkinter.Label(window, text = "Combien d'heures étudiez-vous chaque semaine?").grid(row=13,column=3)
etude = tkinter.Entry(window)
etude.grid(row=13, column=4)

tkinter.Label(window, text = "Quel est votre niveau de dépendance à l'IA?").grid(row=27,column=3)
dependance = tkinter.Scale(window,
                      from_ = 0,
                      to = 10,
                      length = 146,
                      orient="horizontal",
                      font=("Arial",10, "bold"),
                      tickinterval=10,
                      resolution= 1)
dependance.grid(row=27, column=4)

tkinter.Label(window, text = "Quel est votre niveau d'anxiété lors d'un examen?").grid(row=29,column=3)
anxiete = tkinter.Scale(window,
                      from_ = 0,
                      to = 10,
                      length = 146,
                      orient="horizontal",
                      font=("Arial",10, "bold"),
                      tickinterval=10,
                      resolution= 1)
anxiete.grid(row=29, column=4)


boutton_predire = tkinter.Button(window, text="Prédire", command=execute_prediction)
boutton_predire.grid(row= 27, column=2)
boutton_predire.config(
              font=("Arial", 20, "bold"),
              bg="green",
              fg="white",
              activebackground="#54130e",
              activeforeground="#212120",
              state="normal")


#window.mainloop()