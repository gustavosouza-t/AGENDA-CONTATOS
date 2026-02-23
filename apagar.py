import pesquisa
import novocontato
import agenda

#Apagando contato
def apagar():
    global agenda
    nome = p_nome()
    p = pesquisa(nome)
    if p != None:
        nome = agenda[p][0]
        print("Nome: ", nome)
        sure = input('''
        Você deseja excluir esse contato? ''')
        if sure == "sim" or sure == "Sim" or sure == "S" or sure == "SIM" or sure == "s":
            del agenda[p]
            print('''
            ----- CONTATOS EXCLUÍDO -----''')
        else:
            exit()
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')