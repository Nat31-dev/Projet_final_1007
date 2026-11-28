# Projet_final_1007
Projet de fin de session 

Ce projet est une application qui prédit le GPA d'un étudiant universitaire selon son utilisation de l'IA générative. Un modèle statistique de régression linéaire MLP est utilisé pour calculé les résultats.


Nous avons utilisé des décorateurs pour les tests ainsi que pour le modèle.
Résultats du test de couverture (coverage) : 

Name            Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------
tester_prediction.py      59      2     12      0    97%   51-52
-----------------------------------------------------------
92 passed in 0.14s





Sources: 
https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop.html
https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
https://www.youtube.com/watch?v=4pqM7XmBrbU
https://www.youtube.com/watch?v=lyoyTlltFVU&list=PLZPZq0r_RZOOeQBaP5SeMjl2nwDcJaV0T

Jeux de données : https://www.kaggle.com/datasets/laveshjadon/ai-impact-on-students

Pour lancer l'application, il faut simplement exécuter le projet à partir du fichier 'main.py'

Le code est séparé ainsi : 

data.py : Contient la classe Data_Explorer qui facilite le parcours des fichiers qui seront utilisés dans le projet

exceptionData.py : Contient les excpetions personnalisés qui héritent de la classe Exception

InterfaceUtilisateur.py : Contient le code qui permet de faire une interface pour l'utilisateur, permettant à celui-ci de confortablement utiliser le modèle statistique sans avoir à comprendre le code ou à savoir coder. l'exécution du modèle se fait dans ce fichier

main.py : le fichier qui exécute l'interface utilisateur.

model.py : contient la classe model qui permet de calculer le modèle statistique nécessaire à la prédiction du nouveau GPA

pytests.py : contient les tests exécuter sur tester_prediction.py

tester_prediction.py : contient une fonction spécifiquement faite pour immiter les cas d'erreurs de la fonction execute_prediction() de InterfaceUtilisateur en ayant un résultat facile à interpréter dans les tests.

Les résultats du modèle proposes que l'utilisation de l'IA aurait un impacts positif sur la réussite académique des étudiants universitaire(consulter 'GPA en fin de session en fonction du GPA en début de session.png') le GPA a tendance à augmenter si l'étudiant utilise plus l'IA.

