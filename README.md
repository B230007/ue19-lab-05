# ue19-lab-05 — Joke Fetcher

Petite application en ligne de commande, écrite en Python 3, qui interroge l'API publique
[Official Joke API](https://official-joke-api.appspot.com) avec la librairie
[requests](https://docs.python-requests.org/en/latest/index.html) et affiche des blagues dans le terminal.

## Fonctionnalités

- Afficher une blague aléatoire
- Afficher 10 blagues aléatoires
- Afficher une blague d'un type précis (`general`, `programming`, `knock-knock`, `dad`)
- Gestion des erreurs réseau (timeout, erreur HTTP, pas de connexion)

## Structure du projet

| Fichier | Rôle |
|---|---|
| `app.py` | Programme principal qui interroge l'API |
| `requirements.txt` | Dépendances Python |
| `Dockerfile` | Construction de l'image Docker qui exécute `app.py` |
| `README.md` | Ce fichier |

## Prérequis

- Python 3.8 ou plus récent **ou** Docker
- Une connexion Internet

## Installation et lancement (Python)

```bash
git clone https://github.com/<votre-compte>/ue19-lab-05.git
cd ue19-lab-05

python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

## Installation et lancement (Docker)

```bash
docker build -t joke-fetcher .
docker run --rm joke-fetcher
```

Les options s'ajoutent à la fin de la commande :

```bash
docker run --rm joke-fetcher --ten
docker run --rm joke-fetcher --type programming
```

## Utilisation

```
python app.py                    # une blague aléatoire
python app.py --ten              # 10 blagues aléatoires
python app.py --type programming # une blague de programmation
python app.py --help             # aide
```

### Exemple de sortie

```
[programming] #16
  What's the object-oriented way to become wealthy?
  -> Inheritance
```

## API utilisée

| Endpoint | Description |
|---|---|
| `GET /random_joke` | Une blague aléatoire |
| `GET /random_ten` | Dix blagues aléatoires |
| `GET /jokes/{type}/random` | Une blague aléatoire d'un type donné |

L'API est gratuite et ne nécessite aucune clé d'authentification.
