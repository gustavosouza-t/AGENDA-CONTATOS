import pesquisa
import novocontato
import agenda

#função de apoio para pesquisa de nomes:
def pesquisa(nome):
    name = nome.lower()
    for d, e in enumerate(agenda):
        if e[0].lower() == name:
            return d
    return None

#Pesquisando contatos:
def pesquisar():
    p = pesquisa(p_nome())
    if p != None:
        nome = agenda[p][0]
        numb = agenda[p][1]
        email = agenda[p][2]
        listar_dados(nome, numb, email)
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')

#função de apoio para o pesquisar
def listar_dados(nome, numb, email):
    print('''
    Nome: %s
    Número: %s
    E-mail: %s''' %(nome, numb, email))