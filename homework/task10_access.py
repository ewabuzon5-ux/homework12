height = int(input("Podaj swój wzrost w cm: "))
guardian = input("Czy masz opiekuna? (tak/nie): ").strip().lower()

if (height >= 160) or (height >= 120 and guardian == "tak"):
    print(True)
else:
    print(False)