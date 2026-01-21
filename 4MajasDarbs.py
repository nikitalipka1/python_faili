n = 21

# Izveidojam klasi "Cilveks"
class Cilveks:
    """Klase, kas satur informāciju par cilvēku"""
    
    # Konstruktors ar 5 parametriem
    def __init__(self, vards, uzvards, vecums, pilseta, profesija):
        self.vards = vards
        self.uzvards = uzvards
        self.vecums = vecums
        self.pilseta = pilseta
        self.profesija = profesija
    
    # Metode, kas izdrukā cilvēka datus
    def druka_info(self):
        print("-------------------------------")
        print(f"Vārds: {self.vards}")
        print(f"Uzvārds: {self.uzvards}")
        print(f"Vecums: {self.vecums} gadi")
        print(f"Pilsēta: {self.pilseta}")
        print(f"Profesija: {self.profesija}")
        print("-------------------------------")


# Izveidojam viena cilvēka objektu ar vecumu n + 17
cilveks1 = Cilveks("Mārtiņš", "Kalniņš", n + 17, "Rīga", "Inženieris")

# Izsaucam metodi, lai izdrukātu cilvēka datus
cilveks1.druka_info()