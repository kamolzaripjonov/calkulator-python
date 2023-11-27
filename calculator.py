def kalkulyator():
    print("Oddiy kalkulyator")
    a = float(input("Birinchi sonni kiriting: "))
    amal = input("Amalni kiriting (+, -, *, /): ")
    b = float(input("Ikkinchi sonni kiriting: "))

    if amal == '+':
        natija = a + b
    elif amal == '-':
        natija = a - b
    elif amal == '*':
        natija = a * b
    elif amal == '/':
        if b != 0:
            natija = a / b
        else:
            print("0 ga bo'lish mumkin emas!")
            return
    else:
        print("Noto'g'ri amal!")
        return

    print(f"Natija: {natija}")

if __name__ == "__main__":
    kalkulyator()

