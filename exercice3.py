from contextlib import ExitStack
import csv
from datetime import datetime


def date_now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = csv_path
        self.log_path = log_path
        self.stack = None
        self.log_file = None
        self.csv_file = None
        self.reader = None

    def _log(self, msg):
        ligne = f"[{date_now()}] {msg}\n"
        print(ligne, end="")
        if self.log_file is not None and not self.log_file.closed:
            try:
                self.log_file.write(ligne)
                self.log_file.flush()
            except OSError as e:
                print(f"[{date_now()}] Erreur ecriture log : {e}")
    def __enter__(self):
        self.stack = ExitStack()
        try:
            self.log_file = self.stack.enter_context(
                open(self.log_path, "a", encoding="utf-8")
            )
        except OSError as e:
            self.stack.close()
            raise RuntimeError(f"Impossible d'ouvrir le fichier log '{self.log_path}' : {e}") from e

        self._log(f"Debut du lot - lecture de '{self.csv_path}'")

        try:
            self.csv_file = self.stack.enter_context(
                open(self.csv_path, "r", encoding="utf-8", newline="")
            )
            self.reader = csv.reader(self.csv_file)
        except OSError as e:
            self._log(f"Erreur lecture CSV '{self.csv_path}' : {e}")
            self.stack.close()
            raise
        return self

    def executer_operations(self):
        if self.reader is None:
            return

        for num_ligne, ligne in enumerate(self.reader, start=1):
            if not ligne or all(not col.strip() for col in ligne):
                continue

            operation = " | ".join(col.strip() for col in ligne if col.strip())
            self._log(f"Debut d'operation ligne {num_ligne} : {operation}")

            try:
                if "erreur" in operation.lower():
                    raise ValueError(f"Un echec simule sur l'operation : {operation}")

                resultat = operation.upper()
                self._log(f"Fin operation ligne {num_ligne} -> resultat : {resultat}")
            except Exception as e:
                self._log(f"Erreur ligne {num_ligne} ({operation}) : {e}")
                raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self._log(f"Arret avec exception ({exc_type.__name__}) : {exc_val}")
        else:
            self._log("Fin du lot sans erreur")
        if self.stack is not None:
            self.stack.close()
        return False


def creer_csv_test(nom="operations.csv"):
    lignes = [
        ["op1", "importer_utilisateurs"],
        ["op2", "calculer_statistiques"],
        ["op3", "envoyer_rapport"],
    ]
    with open(nom, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "action"])
        writer.writerows(lignes)


if __name__ == "__main__":
    fichier_csv = "operations.csv"
    creer_csv_test(fichier_csv)

    try:
        with BatchProcessor(fichier_csv, "journal.log") as batch:
            next(batch.reader, None)
            batch.executer_operations()
    except Exception as err:
        print(f"Une erreur attrapee en dehors du bloc : {err}")