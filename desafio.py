vendedores = int(input("Quantidade de vendedores na equipe: "))
dias = int (input("Quantidade de dias analisados: "))

total_equipe= 0 
maior_venda = 0
melhor_vendedor = ""
maior_venda_dia = 0
maior_venda_semana = 0
total_semana = 0
venda = 0

for vendedor in range(vendedores):
    nome = input("\nNome do vendedor: ")
    folgas = 0
    total_semana = 0

    for dia in range(dias):
        venda = float(input(f"Valor vendido no dia {dia+1}: R$ "))

        if venda < 0:
            print("Valor negativo ignorado.")
            continue

        if venda == 0:
            folgas += 1
            continue

        total_semana += venda

        if venda > maior_venda_dia:
            maior_venda_dia = venda

    media = total_semana / dias

    print("\nRELATÓRIO POR VENDEDOR")
    print("Nome vendedor:", nome)
    print("Total da semana:", total_semana)
    print("Média de vendas:", media)
    print("Você esteve de folga por:", folgas)

    total_equipe += total_semana

    if total_semana > maior_venda_semana:
        maior_venda_semana = total_semana
        melhor_vendedor = nome

print("\nRELATÓRIO EQUIPE")
print("O total vendido pela equipe foi de:", total_equipe)
print("Vendedor que mais vendeu na semana:", melhor_vendedor)
print("Maior valor de venda no dia:", maior_venda_dia)