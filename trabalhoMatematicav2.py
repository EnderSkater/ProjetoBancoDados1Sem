import time

print("""
      
      
Seja bem vindo ao \033[1mSaúde na Sua Mão\033[0m, aplicativo responsável por te auxliar no controle alimentar!""")

time.sleep(4)

print("""

A seguir você será apresentado a um menu de alimentos.

""")

time.sleep(4)

print("""Nele você poderá selecionar alimentos que compõem uma refeição.

""")

time.sleep(4)

print("""Selecione os alimentos que você consumiu para calcular quantas calorias você ingeriu.
""")

time.sleep(4)

print("""
Lembre-se, você pode selecionar múltiplos alimentos.
""")

time.sleep(4)

itens = []

caloriasTotais = 0
    
listaCalorias = {

    "1": 145,
    "2": 70,
    "3": 70,
    "4": 70,
    "5": 100,
    "6": 70,
    "7": 50,
    "8": 40,
    "9": 60,
    "10": 25,
    "11": 25,
    "12": 130,
    "13": 130,
    "14": 75,
    "15": 90,
    "16": 150,
    "17": 170,
    "18": 85,
    "19": 170,
    "20": 80,
    "21": 20,
    "22": 80,
    "23": 80,
    "24": 15,
    "25": 40,
    "26": 90,
    "27": 280,
    "28": 80,
    "29": 200,
    "30": 160,
    "31": 350,
    "32": 450,
    "33": 400,
    "34": 150,
    "35": 180,
    "36": 360,
    "37": 300,
    "38": 100,
    "39": 170,
    "40": 250,
    "41": 70,
    "42": 60,
    "43": 130,
    "44": 100,
    "45": 150,
    "46": 15,
    "47": 5,
    "48": 150,
    "49": 50,
    "50": 100,
    "51": 135,
    "52": 150,
    "53": 100,
    "54": 150,
    "55": 60,
    "56": 100,}

print("""
------------------- \033[1mM E N U\033[0m ----------------------


\033[1mCafé da Manhã:\033[0m

(1) Pão                      (1 unidade)
(2) Pão Integral             (1 unidade)
(3) Frutas                   (1 unidade)
(4) Requeijão                (1 colher de sopa)
(5) Manteiga                 (1 colher de sopa)
(6) Margarina                (1 colher de sopa)
(7) Mortadela                (1 fatia)
(8) Presunto                 (1 fatia)
(9) Queijo                   (1 fatia)
(10) Café                    (1 xícara)
(11) Chá                     (1 xícara)
(12) Chocolate Quente        (1 xícara)

\033[1mAlmoço:\033[0m

(13) Arroz                   (por 100 g ou 2 colheres de arroz)    
(14) Feijão                  (por 100 g ou 1 concha de feijão)
(15) Ovo Frito               (1 unidade)
(16) Carne Bovina            (por 100 g)
(17) Carne Suína             (por 100 g)         
(18) Peixe                   (por 100 g)
(19) Frango                  (por 100 g)
(20) Polenta                 (por 100 g)
(21) Tomate                  (por 100 g)
(22) Milho                   (por 100 g)    
(23) Ervilha                 (por 100 g)
(24) Alface                  (por 100 g)
(25) Cenoura                 (por 100 g)
(26) Batata Doce             (por 100 g)
(27) Batata Frita            (por 100 g)
(28) Batata Inglesa          (por 100 g)
(29) Farofa                  (por 100 g)
(30) Macarrão                (por 100 g)        

\033[1mLanches:\033[0m
      
(31) Cachorro Quente         (1 unidade)
(32) Hambúrguer              (1 unidade)
(33) Coxinha                 (1 unidade)                   
(34) Pão de Queijo           (1 unidade)
(35) Quibe                   (1 unidade)
(36) Pastel                  (1 unidade)
(37) Sanduíche               (1 unidade)
(38) Enrolado de Salsicha    (1 unidade)
(39) Esfiha                  (1 unidade)
(40) Pizza                   (1 fatia)
                        
\033[1mDoces:\033[0m
      
(41) Brigadeiro              (1 unidade)
(42) Beijinho                (1 unidade)
(43) Barra de Chocolate      (4 quadradinhos)                      
(44) Sorvete                 (1 bola)
(45) Bolo de Chocolate       (1 fatia)
(46) Gelatina                (1 xícara)
(47) Bala/Chiclete           (1 unidade)
(48) Sonho                   (1 unidade)
                        
\033[1mBebidas:\033[0m
                        
(49) Suco                    (por 100 mLs)
(50) Suco Integral           (por 100 mLs)
(51) Refrigerante            (1 lata)
(52) Cerveja                 (1 lata)
(53) Vinho                   (por 100 mLs)
(54) Destilados              (pór 100 mLs)
(55) Yogurte                 (por 100 mLs)
(56) Energético              (1 lata)           

\033[1mApós montar seu prato:\033[0m
      
(57) Digite para \033[1mCONTINUAR\033[0m.
      
(58) Digite para \033[1mREMOVER\033[0m o último alimento adicionado.

__________________________________________________________
""")

while True:   
    escolhaAlimento = str(input("Escolha qual alimento você deseja registrar:"))
                                
    if escolhaAlimento == "57":
        break
    elif escolhaAlimento == "58":
        itens.pop()
    elif listaCalorias.get(escolhaAlimento) is not None:
        itens.append(escolhaAlimento)
    elif listaCalorias.get(escolhaAlimento) is None:
        print("""__________________________________________________________________________________________________
              
\033[1mAlimento digitado não é válido, tente novamente digitando o número equivalente ao alimento da lista acima.\033[0m""")
    print(f"""__________________________________________________________________________________________________

Alimentos selecionados: {itens}
__________________________________________________________________________________________________
""")



for escolhaAlimento in itens:
    caloriasTotais += listaCalorias.get(escolhaAlimento)

print(f"""
      


------------------- \033[1mCALORIAS CONSUMIDAS\033[0m ---------------------------------

As calorias totais consumidas nessa refeição foram de {caloriasTotais} cal.

-------------------------------------------------------------------------
""")



listaExercicios = {
    "1": 960,
    "2": 960,
    "3": 850,
    "4": 800,
    "5": 730,
    "6": 245,
    "7": 360,
    "8": 330,}


time.sleep(5)
print(f"""                 \033[1mCOMO QUEIMAR ESSAS CALORIAS?\033[0m
      
Nosso aplicativo tem também como objetivo te ajudar a queimar essas calorias.""")
time.sleep(4)

print("""
A seguir haverá uma lista de exercícios, escolha um
deles e calcularemos quanto tempo desse exercício será necessário
para queimar as calorias que você consumiu na refeição anterior.

-------------------------------------------------------------------------
""")

time.sleep(10)
print("""      
    \033[1mExercícios                           Gasto calórico por hora (aprox.)\033[0m

(1) Corrida (12 km/h)                     (861 - 1074 cal)

(2) Pular Corda                           (861 - 1074 cal)
      
(3) Futebol                               (752 - 937 cal)

(4) Natação (Ritmo Intenso)               (715 - 892 cal)
      
(5) Subir escadas correndo                (657 - 819 cal)
      
(6) Musculação                            (245 cal)
      
(7) Caminhada leve (5 km/h)               (314 - 391 cal)     
      
(8) Vôlei                                 (292 - 364 cal)
      
""")

time.sleep(2)

while True:
    escolhaExercicio = str(input("Escolha o exercício da sua preferência:"))
    
    if escolhaExercicio in listaExercicios:
        exercicio = listaExercicios.get(escolhaExercicio)
    else:
        print("Valor digitado incorreto, tente novamente.")
    break


tempoExercicio = caloriasTotais / (exercicio / 60) 

time.sleep(1)

print(f"""
      

--------------------------------------------------------------------------------------------------------

Praticando o exercício selecionado, você precisará se exercitar por aproximadamente {tempoExercicio:.0f} minutos.

--------------------------------------------------------------------------------------------------------
""")

