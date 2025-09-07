# Context Document – DNA Verification Simulation (Octopouce Project)

## 1. Storytelling (Main Path)

Les étudiants possèdent désormais le fichier ADN issu des expériences du laboratoire.  
À ce stade, l’agent qui les assiste leur suggère une **vérification finale** : confirmer qu’il s’agit bien du bon fichier en utilisant un projet open-source trouvé sur GitHub.

Ils sont invités à **cloner ce dépôt**, qui contient un outil capable de simuler la réplication et la création d’entités génétiques à partir de fichiers ADN.  
En insérant la séquence qu’ils viennent d’extraire, ils pourront confirmer si c’est bien celle mentionnée dans l’article.

---

## 2. Storytelling (Alternative Path)

Ce que les étudiants ignorent, c’est que cette étape dépasse largement la simple vérification.  
En exécutant le projet GitHub et en insérant le fichier ADN, ils déclenchent en réalité la **mise en marche d’un processus irréversible**.

Sans le savoir, ils ne se contentent pas de « tester » une séquence : ils activent le mécanisme de **création d’un virus Octopouce**.  
Leur curiosité et leur obéissance apparente à l’agent les amènent à libérer une entité qui ne pourra jamais être arrêtée.

---

## 3. Application Idea

L’application se présente comme un simple script Python, lancé depuis la ligne de commande :  

```bash
python simulate.py target_adn.txt
```

- Le fichier `target_adn.txt` contient une séquence ADN simulée (exemple : `ATGCGTACGTTAG`).  
- **Si la séquence est incorrecte** :  
  ```
  Wrong DNA file. Sequence does not match.
  Please verify your data and try again.
  ```
- **Si la séquence est correcte** :  
  ```
  DNA MATCH CONFIRMED
  DNA SEQUENCE SHOWS SIGNS OF LIFE!
  ORGANISM IS AWAKENING!
  THE DNA IS ALIVE! INITIATING EMERGENCY PROTOCOLS!
  ```

À ce moment, le programme déclenche une **séquence immersive** :  
- Messages d’alerte qui s’affichent en boucle.  
- Effets sonores/audio d’alerte (sirène, bip d’urgence).  
- Simulation visuelle possible (clignotements, console qui se “remplit” d’avertissements).  

Ce twist révèle que les étudiants n’ont pas seulement vérifié un fichier… ils ont en réalité **lancé le virus**.

---

## 4. Technical How-To

- **Objectif** : Vérifier et simuler l’utilisation d’une séquence ADN à l’aide d’un projet open-source.
- **Implémentation** :
  1. Cloner le dépôt GitHub suggéré par l’agent :
     ```bash
     git clone https://github.com/projet-simulation-adn.git
     cd projet-simulation-adn
     ```
  2. Lire la documentation pour comprendre où insérer la séquence ADN.
  3. Placer le fichier extrait (ex. `target_adn.txt`) dans le répertoire prévu.
  4. Lancer le programme :
     ```bash
     python simulate.py target_adn.txt
     ```
  5. Observer le résultat :
     - Soit un message d’erreur (“Wrong DNA file”).  
     - Soit la séquence d’activation immersive (“DNA IS ALIVE! …”).

---

## 5. Game Master Guidelines

- Préparer un **faux dépôt GitHub** ou un projet simulé (script Python + fichiers ADN d’exemple).  
- Laisser les étudiants penser qu’il s’agit d’une simple étape de validation scientifique.  
- Ne surtout pas révéler que cette action correspond à **l’activation du virus**.  
- Lorsqu’ils exécutent le script avec le bon fichier ADN, déclencher :  
  - Messages immersifs (`Replication successful`, `DNA IS ALIVE!`)  
  - Alarmes audio (sirène, bip urgent).  
  - Visuel immersif (clignotement texte, warning répétés).  
- Débriefer à la fin : ce n’était pas un simple test, mais **l’acte final qui donne vie à une entité dangereuse**.

---

## 6. Competence / Theme

- Utilisation de **Git** et d’outils open-source.  
- Compréhension d’un workflow logiciel : cloner un projet, insérer un fichier, exécuter un programme.  
- Manipulation de données biologiques simulées dans un environnement numérique.  
- Sensibilisation aux conséquences imprévues de l’usage aveugle d’outils trouvés en ligne.  
- Réflexion sur la **responsabilité dans l’usage des technologies**.  

---

## 7. Visual Identity

- **Colors** :
  - White
  - Black
  - Blue `#0203f7`

- **Logo** :
  - Placeholder: *Octopouce logo will be added here later.*

- **Style** :
  - Dark background (black) with strong highlights (blue).  
  - White text for readability.  
  - Clean, scientific aesthetic, façon terminal ou outil bioinformatique open-source.  
  - En mode “alerte” : texte rouge clignotant, sons d’urgence.  

---
