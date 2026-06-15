def kalkulator():
    print("=== Kalkulator ===")
    
    try:
        a = float(input("Unesi prvi broj: "))
        b = float(input("Unesi drugi broj: "))
        op = input("Operacija (+, -, *, /): ")

        if op == "+":
            print(f"Rezultat: {a + b}")
        elif op == "-":
            print(f"Rezultat: {a - b}")
        elif op == "*":
            print(f"Rezultat: {a * b}")
        elif op == "/":
            print(f"Rezultat: {a / b}" if b != 0 else "Greška: dijeljenje s nulom!")
        else:
            print("Nepoznata operacija!")
    except ValueError:
        print("Greška: unesi valjane brojeve!")

kalkulator()