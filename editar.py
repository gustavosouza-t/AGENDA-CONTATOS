import pesquisa
import novocontato
import agenda

#Editando um contato:
def editar():
    p = pesquisa(p_nome())
    if p != None:
        nome = agenda[p][0]
        print("Nome: ", nome)
        numb = input("Número: ")
        email = input("E-mail: ")
        agenda[p] = [nome, numb, email]
        print('''
        ----- CONTATO MODIFICADO -----''')
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')