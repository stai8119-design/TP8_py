from contextlib import ExitStack
from datetime import datetime


def heure_actuelle():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class ConnectionManager:
    def __init__(self, nom_service, fichier_log=None):
        self.nom_service = nom_service
        self.fichier_log = fichier_log
        self.connecte = False
    def _ecrire_trace(self, texte):
        ligne = f"[{heure_actuelle()}] {texte}\n"
        print(ligne, end="")
        if self.fichier_log is not None and not self.fichier_log.closed:
            self.fichier_log.write(ligne)
    def __enter__(self):
        self.connecte = True
        self._ecrire_trace(f"Connexion ouverte vers {self.nom_service}")
        return self
    def __exit__(self, type_err, val_err, tb_err):
        if type_err is not None:
            self._ecrire_trace(f"Erreur sur {self.nom_service} : {type_err.__name__} - {val_err}")
        self._ecrire_trace(f"Connexion fermee pour {self.nom_service}")
        self.connecte = False
        return False

def partie_1():
    print("La partie 1 :")
    with ConnectionManager("Service Auth") as srv:
        print(f"Etat actif : {srv.connecte} sur {srv.nom_service}")


def partie_2():
    print("\nLa partie 2 :")
    with ExitStack() as stack:
        log = stack.enter_context(open("journal_connexions.txt", "a", encoding="utf-8"))
        srv = stack.enter_context(ConnectionManager("Serveur X", log))
        log.write(f"[{heure_actuelle()}] Operation lancee sur {srv.nom_service}\n")


def partie_3():
    print("\nLa partie 3 :")
    try:
        with ExitStack() as stack:
            log = stack.enter_context(open("journal_connexions.txt", "a", encoding="utf-8"))
            srv = stack.enter_context(ConnectionManager("Base Y", log))
            log.write(f"[{heure_actuelle()}] Debut traitement sur {srv.nom_service}\n")
            raise RuntimeError("Panne reseau simulee")
    except RuntimeError as err:
        print(f"Exception interceptee apres nettoyage : {err}")

if __name__ == "__main__":
    partie_1()
    partie_2()
    partie_3()