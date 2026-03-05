#01
print("Olá Mundo")

#02
num = input("Digite um número: ")
print("O número informado foi:", num)

#03
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
soma = num1 + num2
print("A soma dos números é:", soma)

#04
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))
media = (nota1 + nota2 + nota3 + nota4) / 4
print("A média das notas é:", media)

#05
metro = float(input("Digite o valor em metros: "))
centimetro = metro * 100
print("O valor em centímetros é:", centimetro)

#06
raio = float(input("Digite o valor do raio do círculo: "))
area = 3.14 * raio ** 2
print("O raio do círculo é:", raio)
print("A área do círculo é:", area)

#07
area1 = float(input("Digite o valor da área do quadrado: "))
areaq = area1 ** 2
print("O valor da área do quadrado é:", areaq * 2)

#08
salario = float(input("Digite o valor do salário por hora: "))
horas = float(input("Digite o número de horas trabalhadas no mês: "))
salario_total = salario * horas
print("O salário total é:", salario_total)

#09
salario1 = float(input("Digite o valor do salário mensal: "))
desconto = float(input("Digite o valor do desconto: "))
salario_liquido = salario1 - desconto / 100 * salario1
print("O salário mensal é:", salario1)
print("O valor do desconto é:", desconto)
print("O salário líquido é:", salario_liquido)

#10
raio1 = float(input("Digite o valor do raio: "))
altura = float(input("Digite o valor da altura: "))
volume = 3.14 * raio1 ** 2 * altura
print("O volume do cilindro é:", volume)