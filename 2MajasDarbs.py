# Piešķiram n vērtību (studenta kārtas numurs)
n = 21

# Izveidojam sākotnējo sarakstu ar float tipa skaitļiem
saraksts = [1.5, 2.0, 3.25, 4.75, 5.5]

# Izveidojam jaunu sarakstu, kur katrs elements ir sākotnējais * n
jauns_saraksts = [x * n for x in saraksts]

# Izdrukājam abus sarakstus uz ekrāna
print("Sākotnējais saraksts:", saraksts)
print("Jaunais saraksts (reizināts ar n):", jauns_saraksts)