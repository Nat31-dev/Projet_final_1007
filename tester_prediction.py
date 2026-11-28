liste_domaine = ["Humanities", "Medical", "Business", "STEM", "Arts"]
liste_niveaux = ["Freshman", "Junior", "Sophomore", "Senior"]
liste_usages = ["Copywriting/Drafting", "Ideation", "Summarizing_Reading", "Debugging/Troubleshooting", "Direct_Answer_Generation"]
liste_prompt = ["Beginner", "Intermediate", "Advanced"]
liste_politique = ["Allowed_With_Citation", "Strict_Ban", "Actively_Encouraged"]


def execute_prediction_test(domaine : int, niveau : int, gpa_avant : str, heure_ia_semaine : str, usage_principal : int, prompt_engineering : int, outils_ia : int, abonnement : int, etude : str, dependance : int, politique : int, anxiete : int) -> int:
    """
    immite le fonctionnement de execute_prediction() de l'interface utilisateur pour tester les erreurs
    """
    erreur = 0

    try:
        domaine_etude = liste_domaine[domaine]
    except IndexError:
        erreur += 1
    
    try:
        niveau_etude = liste_niveaux[niveau]
    except IndexError:
        erreur += 1

    try:
        gpa_before = float(gpa_avant)
        if(gpa_before < 0 or gpa_before > 4):
            erreur += 1
    except ValueError:
        erreur += 1

    try:
        heures = float(heure_ia_semaine)
        if(heures < 0):
            erreur += 1
    except ValueError:
        erreur += 1

    try:
        usage = liste_usages[usage_principal]
    except IndexError:
        erreur += 1

    try:
        prompt = liste_prompt[prompt_engineering]
    except IndexError:
        erreur += 1

    outils = outils_ia
    if(type(outils) is not int or outils < 0 or outils > 10):
        erreur += 1

    try:
        abonnement_payant = abonnement == 1
    except ValueError:
        erreur += 1

    try:
        etude_trad = float(etude)
        if(etude_trad < 0):
            erreur += 1
    except ValueError:
        erreur += 1

    dependance_percu = dependance
    if(type(dependance_percu) is not int or dependance_percu < 0 or dependance_percu > 10):
        erreur += 1

    try:
        politique_ia = liste_politique[politique]
    except IndexError:
        erreur += 1
    
    anxieu = anxiete
    if(type(anxieu) is not int or anxieu < 0 or anxieu > 10):
        erreur += 1

    
    return erreur
