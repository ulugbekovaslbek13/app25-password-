import string
import random

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

print("--- KUCHLI PAROL GENERATORI ---")
uzunlik = int(input("Parol uzunligini kiriting: "))
yangi_parol = generate_password(uzunlik)

print(f"\nSizning xavfsiz parolingiz: {yangi_parol}")
input("\nYopish uchun Enter bosing...")