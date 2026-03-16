# Impression de bon cadeau

Application Windows pour générer et imprimer des bons cadeaux en format A5 paysage.

---

## Prérequis

Python 3.x installé, ainsi que les dépendances suivantes :

```bash
pip install reportlab pywin32 pyinstaller
```

---

## Lancer l'application en développement

```bash
python main_v2.py
```

---

## Générer l'exécutable

```bash
pyinstaller --onefile --windowed --name "Impression de bon cadeau" main_v2.py
```

L'exécutable sera généré dans le dossier `dist/` :

```
dist/
└── Impression de bon cadeau.exe
```

> ⚠️ Les dossiers `build/` et `dist/` ainsi que le fichier `Impression de bon cadeau.spec` sont générés automatiquement et ne doivent pas être commités.

---

## Fonctionnement

| Bouton | Action |
|---|---|
| 👁 Prévisualiser | Ouvre le PDF généré dans le viewer par défaut |
| 🖨 Imprimer | Ouvre la boîte d'impression (via Adobe ou Edge) |

- Le PDF est généré dans un fichier temporaire et supprimé automatiquement après 2 minutes.
- La date d'expiration est pré-remplie à **+2 ans** par défaut.
- L'impression utilise **Adobe Acrobat/Reader** en priorité (boîte d'impression directe), puis **Microsoft Edge** en fallback (nécessite `Ctrl+P` manuellement).

---

## Structure du projet

```
.
├── main_v2.py                  # Script principal
├── README.md                   # Ce fichier
├── .gitignore
└── dist/                       # Généré par PyInstaller (ignoré par git)
    └── Impression de bon cadeau.exe
```