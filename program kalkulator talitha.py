def hitung(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Error: tidak bisa dibagi nol"
        return a / b
    else:
        return "Operator tidak valid"

while True:
    try:
        a = float(input("Angka pertama: "))
        operator = input("Operator (+, -, *, /): ")
        b = float(input("Angka kedua: "))
        print("Hasil:", hitung(a, operator, b))
    except ValueError:
        print("Input harus berupa angka!")

    lagi = input("Hitung lagi? (y/n): ")
    if lagi.lower() != "y":
        break