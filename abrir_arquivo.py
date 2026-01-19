try:
    with open("contatos_para_importar.csv") as arquivo:
        print(arquivo.readlines())
except FileNotFoundError:
        print("Arquivo não existe")
except:
        print("Ocorreu um erro")