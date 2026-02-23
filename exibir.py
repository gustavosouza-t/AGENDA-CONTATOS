import pesquisa
import novocontato
import agenda

#Exibindo os contatos:
def exibir():
    print('''
    ----- CONTATOS DA AGENDA -----''')
    for e in agenda:
        listar_dados(e[0], e[1], e[2])
        print('''
        ----- FIM DA AGENDA -----''')