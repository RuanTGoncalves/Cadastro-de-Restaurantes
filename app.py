import os
def show_the_name():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░ 
""")
 
restaurants = [{'nome':'Praça', 'categoria':'Japonesa', 'ativo':False}, 
                    {'nome':'Pizza Suprema', 'categoria':'Pizza', 'ativo':True},
                    {'nome':'Cantina', 'categoria':'Italiano', 'ativo':False}]

def show_the_options():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar status do restaurante ')
    print ('4. Sair')

def concluding_program():
    show_the_subtitles('Finalizar app')

def return_to_main_menu():
    input ('Digite uma tecla para voltar ao menu principal: ')
    main()

def invalid_option():
    print('Opção Inválida!\n')
    return_to_main_menu()

def show_the_subtitles(text):
    os.system('cls')
    line = '*' * (len(text))
    print(line)
    print(text)
    print(line)
    print() 

def register_new_restaurant():
    show_the_subtitles('Cadastro de novos restaurantes')
    name_the_restaurant = input ('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input (f'Digite o nome da categoria do restaurante {name_the_restaurant}')
    data_the_restaurant = { 'nome':name_the_restaurant, 'categoria':categoria, 'ativo':False}
    restaurants.append(data_the_restaurant)
    print(f'O restaurante {name_the_restaurant} foi cadastrado com sucesso!')
    return_to_main_menu()

def list_restaurant(): 
    show_the_subtitles('Listando restaurantes')
    print(f'{'Nome do restaurante'.ljust(20)} | {'Categoria'.ljust(20)} | {'Status'}' )       
     
    for restaurant in restaurants:
        name_restaurant = restaurant ['nome']
        categoria = restaurant ['categoria']
        ativo ='ativo' if restaurant ['ativo'] else 'desativado'
        print (f' - {name_restaurant.ljust(20)}  | {categoria.ljust(20)} |{ativo} ')
    return_to_main_menu()

def toggle_status_the_restaurant():
    show_the_subtitles('Alternando o estado do restaurante')
    name_the_restaurant = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurant_found = False
    for restaurant in restaurants : 
        if name_the_restaurant == restaurant ['nome']: 
            restaurant_found = True
            restaurant['ativo'] = not restaurant ['ativo']
            message = f'O restaurante {name_the_restaurant} foi ativado com sucesso' if restaurant ['ativo'] else f'O restaurante {name_the_restaurant} foi desativado com sucesso'
            print(message)
    if not restaurant_found: 
        print('O restaurante não foi encontrado')

    return_to_main_menu()
    
def choose_options():
    try:
        opcao_escolhida = int(input('Escolha uma opção:'))

        if opcao_escolhida == 1:
           register_new_restaurant()

        elif opcao_escolhida == 2: 
            list_restaurant()

        elif opcao_escolhida == 3:
            toggle_status_the_restaurant()

        elif opcao_escolhida == 4:
            concluding_program()

        else: 
            invalid_option()

    except: 
        invalid_option()
    
def main(): 
    os.system('cls')
    show_the_name()
    show_the_options()
    choose_options()
    
if __name__ =='__main__':
     main()
    
     
      