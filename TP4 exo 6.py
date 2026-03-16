import csv

# Créer etudiants.csv
with open("etudiants.csv", "w", newline="", encoding="utf-8") as f:
    f.write("""ID,Nom,Prenom,Email,Ville
1,ElAmrani,Yassine,y.elamrani@uca.ac.ma,Marrakech
2,Benjelloun,Salma,s.benjelloun@uca.ac.ma,Casablanca
3,Alaoui,Karim,k.alaoui@uca.ac.ma,Rabat
4,Idrissi,Nadia,n.idrissi@uca.ac.ma,Fes
5,Berrada,Omar,o.berrada@uca.ac.ma,Tanger
6,Tazi,Hajar,h.tazi@uca.ac.ma,Meknes
7,Chraibi,Amine,a.chraibi@uca.ac.ma,Agadir
8,Skalli,Lina,l.skalli@uca.ac.ma,Rabat
9,Lahlou,Youssef,y.lahlou@uca.ac.ma,Casablanca
10,Belkhayat,Sara,s.belkhayat@uca.ac.ma,Marrakech
""")

# Créer notes.txt
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("""# ID;Prog;Sys;IA;Réseaux
1;14;12;15;13
2;16;14;13;15
3;10;11;12;9
4;13;15;14;12
5;9;10;11;8

6;17;16;15;14
7;12;13;14;11
8;15;14;16;15
9;11;10;12;13
10;14;13;15;16
""")

# ── Partie 1 : Chargement ──────────────────────────────────────

def chargerEtudiants(chemin):
    try:
        etudiants = {}
        with open(chemin, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for ligne in reader:
                etudiants[ligne["ID"]] = ligne
        return etudiants
    except FileNotFoundError:
        print(f"Erreur : fichier '{chemin}' introuvable.")
        return {}

def chargerNotes(chemin):
    try:
        notes = {}
        with open(chemin, "r", encoding="utf-8") as f:
            for ligne in f:
                ligne = ligne.strip()
                if not ligne or ligne.startswith("#"):
                    continue
                parties = ligne.split(";")
                notes[parties[0]] = [float(n) for n in parties[1:]]
        return notes
    except FileNotFoundError:
        print(f"Erreur : fichier '{chemin}' introuvable.")
        return {}

def fusionnerDonnees(etudiants, notes):
    fusion = []
    for id_e, info in etudiants.items():
        if id_e in notes:
            moy = round(sum(notes[id_e]) / len(notes[id_e]), 2)
            fusion.append({
                "ID": id_e,
                "Nom": info["Nom"],
                "Prenom": info["Prenom"],
                "Ville": info["Ville"],
                "Moyenne": moy
            })
    return fusion

etudiants = chargerEtudiants("etudiants.csv")
notes     = chargerNotes("notes.txt")
donnees   = fusionnerDonnees(etudiants, notes)

print("=== Données fusionnées ===")
for e in donnees:
    print(f"{e['Prenom']} {e['Nom']} | {e['Ville']} | Moyenne: {e['Moyenne']}/20")

# ── Partie 2 : Statistiques ────────────────────────────────────

moy_generale = round(sum(e["Moyenne"] for e in donnees) / len(donnees), 2)
major   = max(donnees, key=lambda e: e["Moyenne"])
dernier = min(donnees, key=lambda e: e["Moyenne"])

print(f"\nMoyenne générale : {moy_generale}/20")
print(f"Major : {major['Prenom']} {major['Nom']} ({major['Moyenne']}/20)")
print(f"Dernier : {dernier['Prenom']} {dernier['Nom']} ({dernier['Moyenne']}/20)")

matieres = ["Prog", "Sys", "IA", "Réseaux"]
notes_par_matiere = {m: [] for m in matieres}
for id_e, liste in notes.items():
    for i, m in enumerate(matieres):
        notes_par_matiere[m].append(liste[i])

print("\nMoyenne par matière :")
for m, vals in notes_par_matiere.items():
    print(f"  {m} : {round(sum(vals)/len(vals), 2)}/20")

meilleure = max(notes_par_matiere, key=lambda m: sum(notes_par_matiere[m])/len(notes_par_matiere[m]))
print(f"Matière la mieux réussie : {meilleure}")

villes = {}
for e in donnees:
    v = e["Ville"]
    villes[v] = villes.get(v, 0) + 1

print("\nRépartition par ville :")
for v, nb in villes.items():
    print(f"  {v} : {nb} étudiant(s)")

# ── Partie 3 & 4 : Export + exceptions ────────────────────────

def calculer_mention(moy):
    if moy < 10:   return "Insuffisant"
    elif moy < 12: return "Passable"
    elif moy < 14: return "Assez Bien"
    elif moy < 16: return "Bien"
    else:          return "Très Bien"

try:
    with open("resultatsPromotion.csv", "w", newline="", encoding="utf-8") as f:
        champs = ["ID", "Nom", "Prenom", "Ville", "Moyenne", "Mention"]
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        for e in donnees:
            writer.writerow({
                "ID": e["ID"],
                "Nom": e["Nom"],
                "Prenom": e["Prenom"],
                "Ville": e["Ville"],
                "Moyenne": e["Moyenne"],
                "Mention": calculer_mention(e["Moyenne"])
            })
    print("\nExport réussi dans resultatsPromotion.csv")
except Exception as ex:
    print(f"Erreur export : {ex}")