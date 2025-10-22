atividade 3 

# 1 - Classificador de Idade
idade = int(input("Digite sua idade: "))

if idade <= 12:
    classificacao = "Criança"
elif idade <= 17:
    classificacao = "Adolescente"
elif idade <= 59:
    classificacao = "Adulto"
else:
    classificacao = "Idoso"

print(f"Classificação: {classificacao}\n")


# 2 - Calculadora de IMC
peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura ** 2)

if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25:
    classificacao = "Peso normal"
elif imc < 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obeso"

print(f"Seu IMC é {imc:.2f} - Classificação: {classificacao}\n")


# 3 - Conversor de Temperatura
print("Conversor de Temperatura")
temperatura = float(input("Digite a temperatura: "))
origem = input("Informe a unidade de origem (C/F/K): ").upper()
destino = input("Informe a unidade de destino (C/F/K): ").upper()

# Converter primeiro para Celsius
if origem == "C":
    temp_c = temperatura
elif origem == "F":
    temp_c = (temperatura - 32) * 5/9
elif origem == "K":
    temp_c = temperatura - 273.15
else:
    print("Unidade de origem inválida.")
    exit()

# Converter de Celsius para destino
if destino == "C":
    temp_final = temp_c
elif destino == "F":
    temp_final = temp_c * 9/5 + 32
elif destino == "K":
    temp_final = temp_c + 273.15
else:
    print("Unidade de destino inválida.")
    exit()

print(f"{temperatura}°{origem} equivalem a {temp_final:.2f}°{destino}\n")


# 4 - Verificador de Ano Bissexto
ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} é bissexto.")
else:
    print(f"O ano {ano} não é bissexto.")