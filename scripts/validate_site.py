#!/usr/bin/env python3
"""Contrôles statiques minimaux d'un fichier HTML (stdlib uniquement)."""
from html.parser import HTMLParser
from pathlib import Path
import sys

VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}

class Checker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                self.errors.append(f"ID dupliqué : {attrs['id']}")
            self.ids.add(attrs["id"])
        if tag not in VOID:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"Balise fermante inattendue : </{tag}>")
        elif self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            self.errors.append(f"Imbrication incorrecte à </{tag}> (attendu </{self.stack[-1]}>)")
            self.stack.remove(tag)
        else:
            self.errors.append(f"Balise fermante sans ouverture : </{tag}>")

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_site.py chemin/vers/index.html")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERREUR : fichier introuvable : {path}")
        return 2
    parser = Checker()
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except Exception as exc:
        print(f"ERREUR de lecture/analyse : {exc}")
        return 2
    if parser.stack:
        parser.errors.append("Balises non fermées : " + ", ".join(parser.stack))
    if parser.errors:
        print("ÉCHEC :")
        for err in parser.errors:
            print(" -", err)
        return 1
    print(f"OK : structure de balises analysable pour {path}")
    print("Limite : ce contrôle ne valide ni le rendu, ni JavaScript, ni l'accessibilité, ni les algorithmes.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
