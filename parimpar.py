
numero1 = int(input("qual o numero 1?"))
numero2 = int(input("qual o numero 2?"))

soma = numero1 + numero2

resto = soma % 2

if resto == 0:
    print("numero par")
else:
    print("numero ímpar")