# Installation 
## Linux 
### Dépendances
```bash
sudo apt install python python3 python3-pip python3-venv
```
### Lancement du projet
```bash
git clone https://github.com/zoomwts/BookMyCoach.git
cd BookMyCoach
python3 -m venv venv
source venv/bin/activate
pip3 install flask
python3 app.py
```
L'application est maintenant disponible sur https://localhost:5000
## Windows
### Dépendances
Merci d'utiliser l'application python obtenable via le Windows Store pour des raison d'unicité de procédé.
###Lancement du projet
```powershell
git clone https://github.com/zoomwts/BookMyCoach.git
cd BookMyCoach
python3 -m venv venv
.\venv\bin\activate
pip3 install flask
python3 .\app.py
```
