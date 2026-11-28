from contextlib import ExitStack, contextmanager
from pathlib import Path

class TempFileWriter:
    def __init__(self, nom_fichier="tmp_data.txt"):
        self.chemin = Path(nom_fichier)
        self.fichier = None
    def __enter__(self):
        self.fichier = open(self.chemin, "w", encoding="utf-8")
        return self.fichier
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.fichier and not self.fichier.closed:
            self.fichier.close()
        if self.chemin.exists():
            self.chemin.unlink()
        return False
def tester_partie_1():
    with TempFileWriter("fichier_p1.txt") as f:
        f.write("Ligne 1 de la partie 1:\n")
        f.write("Ligne 2 de la partie 1:\n")


@contextmanager
def fichier_temporaire(nom="temp_gen.txt"):
    chemin = Path(nom)
    f = open(chemin, "w", encoding="utf-8")
    try:
        yield f
    finally:
        if not f.closed:
            f.close()
        if chemin.exists():
            chemin.unlink()

def tester_partie_2():
    with fichier_temporaire("fichier_p2.txt") as f:
        f.write("Le contenu depuis generateur\n")

def tester_partie_3():
    fichiers = ["f1.txt", "f2.txt", "f3.txt"]
    with ExitStack() as pile:
        ouverts = [pile.enter_context(open(nom, "w", encoding="utf-8")) for nom in fichiers]
        for i, f in enumerate(ouverts, start=1):
            f.write(f"Le texte dans fichier {i}\n")

if __name__ == "__main__":
    tester_partie_1()
    tester_partie_2()
    tester_partie_3()
if __name__ == "__main__":
  tester_partie_1()
  print("Partie 1 ok")
  tester_partie_2()
  print("Partie 2 ok")
  tester_partie_3()
  print("Partie 3 ok")