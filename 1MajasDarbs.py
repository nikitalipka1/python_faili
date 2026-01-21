# Piešķiram n vērtību 21 (studenta kārtas numurs)
n = 21

# Lietotājs ievada skaitli x (decimālskaitlis - float)
x = float(input("Ievadi skaitli x: "))

# Pārbaudām, vai x mazāks par 1
if x < 1:
    # Ja x < 1, aprēķinām y = x + n
    y = x + n
    # Izdrukājam pilnu izteiksmi un rezultātu
    print(f"y = {x} + {n} = {y}")
else:
    # Ja x ≥ 1, aprēķinām y = x + 2n
    y = x + 2 * n
    # Izdrukājam pilnu izteiksmi un rezultātu
    print(f"y = {x} + 2*{n} = {y}")