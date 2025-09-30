import requests
import pandas as pd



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
        info = input(f"Diga o novo {key}:")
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
            carrinho['Endereço']['N°'] = verifica_numero('Número da residência: ')
            carrinho['Endereço']['Complemento'] = input("Complemento: ")
            print(carrinho)
            return
        print('CEP inválido. Digite um corretamente')

carrinho = {
    'Endereço' : {},
    'Itens' : {},
    'Valor total' : 0
}


cadastrar_endereco()
indices = cria_indices()
comprar()
cadastrar_endereco()
print(carrinho)
print(pd.DataFrame(construcao))