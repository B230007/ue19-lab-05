#!/usr/bin/env python3
"""
Joke Fetcher - affiche des blagues depuis l'Official Joke API.

API utilisée : https://official-joke-api.appspot.com
(publique, gratuite, sans clé d'authentification)
"""

import argparse
import sys

import requests

BASE_URL = "https://official-joke-api.appspot.com"
TIMEOUT = 10  # secondes


def get_random_joke():
    """Retourne une blague aléatoire (dict)."""
    response = requests.get(f"{BASE_URL}/random_joke", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def get_jokes_by_type(joke_type):
    """Retourne une liste de blagues d'un type donné (general, programming, ...)."""
    response = requests.get(f"{BASE_URL}/jokes/{joke_type}/random", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def get_ten_jokes():
    """Retourne une liste de 10 blagues aléatoires."""
    response = requests.get(f"{BASE_URL}/random_ten", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def print_joke(joke):
    """Affiche une blague de manière lisible."""
    print(f"[{joke.get('type', '?')}] #{joke.get('id', '?')}")
    print(f"  {joke.get('setup', '')}")
    print(f"  -> {joke.get('punchline', '')}")
    print()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Affiche des blagues depuis l'Official Joke API."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-t", "--type",
        help="type de blague (ex : general, programming, knock-knock, dad)",
    )
    group.add_argument(
        "-n", "--ten",
        action="store_true",
        help="affiche 10 blagues aléatoires",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        if args.type:
            jokes = get_jokes_by_type(args.type)
            if not jokes:
                print(f"Aucune blague trouvée pour le type '{args.type}'.")
                return 1
        elif args.ten:
            jokes = get_ten_jokes()
        else:
            jokes = [get_random_joke()]
    except requests.exceptions.Timeout:
        print("Erreur : l'API n'a pas répondu à temps.", file=sys.stderr)
        return 1
    except requests.exceptions.HTTPError as err:
        print(f"Erreur HTTP : {err}", file=sys.stderr)
        return 1
    except requests.exceptions.RequestException as err:
        print(f"Erreur de connexion : {err}", file=sys.stderr)
        return 1

    for joke in jokes:
        print_joke(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
