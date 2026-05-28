
print("DesAmericanize\n")

print(100*"-")

print("\n")

start = True

while start :

    print('Digite 1 para pés ou 2 para polegadas. Digite 0 para fechar')
    Operacao = int(input('Escolha a operação: '))
    print("")

    if(Operacao == 1):
        n1 =(float(input ("DesAmericanize esta medida de pés: ")))

        print("")

        print('Resultado :', n1 * 0.3048,'m')


    if(Operacao == 2):
        n2 = (float(input ("DesAmericanize esta medida de polegadas: ")))
        print('')

        print('Resultado :', n2 * 2.54,'cm')

    if(Operacao == 0):
        start = False
        print('Obrigado, até a próxima!')

    if(Operacao !=1 and Operacao !=2 and Operacao != 0):
        print('Operação inválida')

    print('')
    print('')