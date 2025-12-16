info1 = input("digite aqui o primeiro valor: ")
info2 = input("digite aqui o segundo valor: ")

info_concatenada = info1 + " " + info2
print("O valor concatenado é: " + info_concatenada)

#multiplicar string por inteiro

string1 = input("digite aqui a primeira string: ")
int2 = int(input("digite aqui o numero inteiro: "))

string_multiplicada = (string1 + " ") * int2
print("O valor da string multiplicada é: " + string_multiplicada)

num1 = int(input("digite aqui o primeiro numero: "))
num2 = int(input("digite aqui o segundo numero: "))

operacao = input("digite a operação desejada: ")

if operacao == "+":
    resultado = num1 + num2
    print("O resultado é: " + str(resultado))
elif operacao == "-":
    resultado = num1 - num2
    print("O resultado é: " + str(resultado))
elif operacao == "*":
    resultado = num1 * num2
    print("O resultado é: " + str(resultado))
elif operacao == "/":
    resultado = num1 / num2

    print("O resultado é: " + str(resultado))
else:
    print("Operação inválida")

