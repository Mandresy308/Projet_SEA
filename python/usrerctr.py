import sys
import subprocess
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton ,QLineEdit,QTextEdit

app = QApplication(sys.argv)

def click():
    executer()

def executer():
    mdp = password.text()
    action = lineAction.text()
    prof = lineTeacher.text()
    prefix = linePrefixe.text()
    nombre = lineNombre.text()

    result = subprocess.run(
        ["sudo", "-S", "bash", "userctr.sh", action, prof, prefix, nombre],
        input=mdp + "\n",
        capture_output=True,
        text=True
    )
    zoneSortie.setText( "=== SORTIE ===\n" + result.stdout + "\n=== ERREURS ===\n" + result.stderr)



window = QWidget()

window.setWindowTitle("Lot de Création et suppression d'utilisateurs")
window.resize(400, 300)

label = QLabel("Veuillez saisir les paramètres de votre création d'utilisateur ", window)
label.move(50, 50)

labelAction = QLabel("Action ", window)
labelAction.move(20, 100)

labelTeacher = QLabel("Prof ", window)
labelTeacher.move(20, 140)

labelPrefixe = QLabel("Prefixe ", window)
labelPrefixe.move(20, 180)

labelNombre = QLabel("Nombre", window)
labelNombre.move(20, 220)

labelMdp = QLabel("Votre mot de passe", window)
labelMdp.move(20, 260)


pttitr = QLabel("Affichage aprés l'execution de la commande  ", window)
pttitr.move(380, 100)


lineAction = QLineEdit(window)
lineAction.move(90, 100)
lineAction.setPlaceholderText("add ou del ")


lineTeacher = QLineEdit(window)
lineTeacher.move(90, 140)
lineTeacher.setPlaceholderText("Nom du professeur ")

linePrefixe = QLineEdit(window)
linePrefixe.move(90, 180)
linePrefixe.setPlaceholderText("Prefixe des Etudiants ")


lineNombre = QLineEdit(window)
lineNombre.move(90, 220)
lineNombre.setPlaceholderText("Saisir un nombre entier ici ")

password = QLineEdit(window)
password.move(90, 260)
password.setEchoMode(QLineEdit.EchoMode.Password)

zoneSortie = QTextEdit(window)
zoneSortie.setGeometry(300, 120, 500, 500)

btn = QPushButton("Exécuter la commande ", window)
btn.move(100, 300)


btn.clicked.connect(click)


window.show()

sys.exit(app.exec())