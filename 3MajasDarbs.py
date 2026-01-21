n = 21

# Definējam funkciju, kura izdrukā cilvēka datus
def druka_cilveku(vards, uzvards, vecums, pilseta, profesija):
    """Izdrukā strukturētus datus par cilvēku"""
    print("-------------------------------")
    print(f"Vārds: {vards}")
    print(f"Uzvārds: {uzvards}")
    print(f"Vecums: {vecums} gadi")
    print(f"Pilsēta: {pilseta}")
    print(f"Profesija: {profesija}")
    print("-------------------------------")

# Izsaucam funkciju 3 reizes ar izdomātiem cilvēkiem
druka_cilveku("Anna", "Ozola", n + 21, "Rīga", "Skolotāja")
druka_cilveku("Jānis", "Bērziņš", n + 29, "Liepāja", "Programmētājs")
druka_cilveku("Laura", "Kalniņa", n + 31, "Valmiera", "Ārste")