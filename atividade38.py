# Classificação de Temperatura de CPU com Risco
# Receba a temperatura da CPU e mostre o status:

# Até 50°C → “Normal”

# De 51°C a 70°C → “Atenção”

# Acima de 70°C → “Crítico”
# E se o valor for negativo ou acima de 150°C, exiba “Erro: leitura inválida.”
temperatura = int(input("Informe a temperatura do CPU"))
if temperatura <=50:
    print("Normal")
elif temperatura >= 51 and temperatura <= 69:
    print("Atenção")
elif temperatura >= 70 and temperatura <= 149:
    print("Crítico")
else:
    print("Erro: leitura inválida.")