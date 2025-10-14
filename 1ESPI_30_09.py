import requests
# import pandas as pd


construcao = {
    'material' : ['cimento', 'pia', 'tijolo', 'vidro', 'makita', 'air fry'],
    'preco' : [20, 30, 10, 50, 120, 95],
    'marca' : ['caCAL', 'DECA', 'ABRAHÃO', 'xvidros', 'BOSCH', 'philco'],
    'estoque' : [100, 30, 10000, 69, 4, 8]
}

def forca_opcao(msg, lista_opcoes):
    opcoes = '\n'.join(lista_opcoes)
    escolha = input(f'{msg}\n{opcoes}\n-> ')
    while escolha not in lista_opcoes:
        print("Inválido")
        escolha = input(f'{msg}\n{opcoes}\n-> ')
    return escolha

def cria_indices():
    global indices
    indices = {}
    for i in range(len(construcao['material'])):
        indices[construcao['material'][i]] = i
    print(indices)
    return indices

def remover():
    item = forca_opcao("Qual item você deseja remover?", construcao['material'])
    indice_item = indices[item]
    for key in construcao.keys():
        construcao[key].pop(indice_item)
    cria_indices()
    return

def cadastrar():
    for key in construcao.keys():
        while True:
            try:
                info = input(f"Diga o novo {key}:")
                if key == "preco":
                    msg = "Deve ser um número com ponto ao invés de vírgula. Ex: 1.500, 25 -> 1500.25"
                    info = float(info)
                elif key == "estoque":
                    msg = "Deve ser um número inteiro!"
                    info = int(info)
            except ValueError:
                print(msg)
            else:
                construcao[key].append(info)
    cria_indices()
    return

def atualizar():
    item = forca_opcao("Qual item será atualizado?", construcao['material'])
    indice_item = indices[item]

    info_a_atualizar = forca_opcao(f"Qual info sobre {item} será atualizada?", construcao.keys())
    info = input(f"Diga o novo {info_a_atualizar}: ")
    construcao[info_a_atualizar][indice_item] = info

    escolha = forca_opcao("Você deseja atualizar mais algo?", ['s', 'n'])
    if escolha == 's':
        return atualizar()
    return None

def verifica_numero(msg):
    num = input(msg)
    while not num.isnumeric():
        num = input(msg)
    return int(num)

def comprar():
    item = forca_opcao("Qual item você quer comprar?", construcao['material'])
    indice_item = indices[item]
    for key in construcao.keys():
        print(f"{key} : {construcao[key][indice_item]}")
    continuar = forca_opcao(f"Você vai levar o {item}?", ['s', 'n'])
    if continuar == 's':
        qtd = verifica_numero(f"Quantos {item} você quer?")
        if qtd <= construcao['estoque'][indice_item]:
            construcao['estoque'][indice_item] -= qtd
            valor = construcao['preco'][indice_item] * qtd
            carrinho['Valor total'] += valor
            if item in carrinho['Itens'].keys():
                carrinho['Itens'][item] += qtd
            else:
                carrinho['Itens'][item] = qtd
        else:
            print(f"Inválido! Não mais que {construcao['estoque'][indice_item]} no estoque")

    continuar = forca_opcao("Você quer ver mais itens ou encerrar?", ['mais', 'encerrar'])
    if continuar == 'mais':
        return comprar()
    return None

def cadastrar_endereco():
    while True:
        cep = input("Diga seu cep: ")
        endereco = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
        if endereco.status_code == 200:
            carrinho['Endereço'] = endereco.json()
            excluir = ['unidade', 'regiao', 'ibge', 'gia', 'ddd', 'siafi', 'complemento', ]
            for key in excluir:
                del carrinho['Endereço'][key]
            carrinho['Endereço']['N°'] = verifica_numero('Número da residência: ')
            carrinho['Endereço']['Complemento'] = input("Complemento: ")
            printa_dics(carrinho)
            return
        print('CEP inválido. Digite um corretamente')

def confirmar_compra():
    while True:
        printa_dics(carrinho)
        confirmar = forca_opcao("Você confirma os itens acima?", ['s', 'n'])
        if confirmar == 'n':
            decidir = forca_opcao("Remover ou comprar mais?", ['Remover', 'Comprar'])
            if decidir == 'Remover':
                item = forca_opcao("Qual você deseja remover?", carrinho['Itens'].keys())
                indice_item = indices[item]
                qtd = verifica_numero(f"Quantos {item} você vai remover?")
                if qtd <= carrinho['Itens'][item]:
                    carrinho['Valor total'] -= qtd * construcao['preco'][indice_item]
                    carrinho['Itens'][item] -= qtd
                else:
                    print(f"Só é possível remover {carrinho['Itens'][item]} {item}")
            else:
                comprar()
        else:
            break

def printa_dics(dic, n = 0):
    for key in dic.keys():
        if type(dic[key]) is not dict:
            print(f"{' ' * n}{key} : {dic[key]}")
        else:
            print(key)
            printa_dics(dic[key], n = 2)


carrinho = {
    'Endereço' : {},
    'Itens' : {},
    'Valor total' : 0
}

indices = cria_indices()

acoes = {
    'cadastrar' : cadastrar,
    'atualizar' : atualizar,
    'remover' : remover
}

perfil = forca_opcao("Você é: ", ['cliente', 'funcionário'])

if perfil == 'cliente':
    cadastrar_endereco()
    comprar()
    printa_dics(carrinho)
else:
    acao = forca_opcao("Qual operação você realizará?", acoes.keys())
    acoes[acao]()


'''
while True:
    try:
        a = int(input("Diga um número: "))
        b = 1 + '1'
        break
    except ValueError:
        print("Era p ser um número!")
    except TypeError as e:
        print(e)
'''

'''
#Peça dois números ao usuário
#Mostre a divisão entre os dois
#ZeroDivisionError - Cobrir o erro de divisão por zero

while True:
    try:
        num1 = int(input("Insira o primeiro número: "))
        num2 = int(input("Insira o segundo número: "))
        print(f"A divisão entre os dois números é: {num1/num2}")
        break
    except ValueError:
        print("Digite um número!\n")
    except ZeroDivisionError:
        print("Não é possível dividir um valor por 0\n")
    except Exception as e:
        print(f"Erro! {e}\n")
'''

'''
a = [5, 2, 5, 67, 2, 57, 4, 36]
#Peça um número ao usuário
#Printe a lista no indice dado pelo número que o usuário digitou
while True:
    try:
        num = int(input("Qual o índice que você quer ver na lista? "))
        b = a[num]
    except ValueError:
        print("Digite um número!\n")
    except IndexError:
        print("Índice fora do intervalo da lista!")
        print(f"O número tem que ser entre 0 e {len(a) - 1}\n")
    except Exception as e:
        print(f"Erro! {e}\n")
    else:
        print(b)
        break
'''

'''
dic = {
    'a' : [4, 2, 8],
    'b' : [7, 1, 9, 4, 2]
}

#Peça para o usuário escolher uma chave do dicionário
#Peça um número para o usuário
#Printe na tela a lista correspondente aquela chave no indice que o usuário fornece

while True:
    try:
        chave = input(f"Escolha uma chave do dicionário: {dic.keys()}")
        indice = int(input(f"Digite um índice de 0 a {len(dic[chave])-1}: "))
        valor = dic[chave][indice]
    except KeyError:
        print(f"{chave} não corresponde a uma chave do dicionário!\n")
    except ValueError:
        print("O índice precisa ser um número!\n")
    except IndexError:
        print("Índice fora do intervalo da lista!")
    except Exception as e:
        print(f"Erro! {e}\n")
    else:
        print(valor)
        break
'''

'''
#Peça para o usuário a quantidade de makitas que ele comprou (int)
#Peça ao usuário o preço de cada makita (float)
#De uma msg especifica para cada tipo de erro e print o valor

while True:
    try:
        mensagem = "inteiro"
        quantidade = int(input("Quantas makitas você comprou? "))
        mensagem = "com ponto ao invés de vírgulas. Ex: 1.500, 25 -> 1500.25"
        preco = float(input("Qual o valor de cada makita? "))
        valor = quantidade * preco
    except ValueError:
        print(f"Tem que ser um número {mensagem}")
    except Exception as e:
        print(e)
    else:
        print(f"Você pagou {valor} em tudo")
        break
'''