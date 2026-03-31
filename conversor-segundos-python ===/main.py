segundo = int(input("informe a quantidade de segundos: "))
Hora = segundo // 3600
Minuto = (segundo % 3600) // 60
Segundo = segundo % 60

print(f"O valor é: {Hora} hora(s), {Minuto} minuto(s), {Segundo} segundo(s)")