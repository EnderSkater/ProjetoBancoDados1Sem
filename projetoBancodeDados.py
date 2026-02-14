import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import pymysql

#Este é meu projeto para a disciplina de Banco de Dados no Curso de Gestão de Dados (Ead) na Universidade Federal 
#do Piauí (UFPI). Meu objetivo é implementar uma integração entre Python e SQL, utilizando o TkInter do Python 
# para criação de uma interface para adição de produtos a um inventário de estoque de uma loja, o inventário sendo
#armazenado por um banco de dados gerenciado dentro do MySQL.

#Para funcionamento pleno deste código, é necessário que a integração entre o código Python e servidores SQL estejam
#configurados corretamente, verifique a parte do código "def databaseFunction" para realizar a configuração correta.

class std():
    
    def __init__(self, root):
        self.root = root
        self.root.title("Gerenciador de Estoque - Loja Gamer")

        root.configure(bg="teal")

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")

        title = tk.Label(self.root, text = "Gerenciador de Estoque", bg="light gray", bd=3, relief="raised", font = ("Tenorite Regular", 30, "bold"))
        title.place(x=400,y=20)

        addBtnPLacaMae = tk.Button(self.root, text="Adicionar Placa Mãe", bd=3, command=self.addFrameFunPlacaMae, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnPLacaMae.place(x=30,y=20)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Placa Mãe", bd=3, command=self.tabFunPlacaMae, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=55)
        
        addBtnProcessador = tk.Button(self.root, text="Adicionar Processador", command=self.addFrameFunProcessador, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnProcessador.place(x=30,y=100)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Processador", bd=3, command=self.tabFunProcessador, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=135)

        addBtnMemoria = tk.Button(self.root, text="Adicionar Memória RAM", bd=3, command=self.addFrameFunMemoria, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnMemoria.place(x=30,y=180)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Memória RAM", bd=3, command=self.tabFunMemoriaRAM, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y= 215)

        addBtnArmazenamento = tk.Button(self.root, text="Adicionar Armazenamento", command=self.addFrameFunArmazenamento, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnArmazenamento.place(x=30,y=260)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Armazenamento", bd=3, command=self.tabFunArmazenamento, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=295)

        addBtnPlacaVideo = tk.Button(self.root, text="Adicionar Placa de Vídeo", command=self.addFrameFunPlacaVideo, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnPlacaVideo.place(x=30,y=340)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Placa de Vídeo", bd=3, command=self.tabFunPlacaVideo, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=375)

        addBtnFonte = tk.Button(self.root, text="Adicionar Fonte", command=self.addFrameFunFonte, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnFonte.place(x=30,y=420)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Fonte", bd=3, command=self.tabFunFonte, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=455)

        addBtnGabinete = tk.Button(self.root, text="Adicionar Gabinete", command=self.addFrameFunGabinete, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnGabinete.place(x=30,y=500)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Gabinete", bd=3, command=self.tabFunGabinete, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=535)

        addBtnComputadorDesktop = tk.Button(self.root, text="Adicionar Configuração Completa de PC", command=self.addFrameFunComputadorDesktop, bd=3, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnComputadorDesktop.place(x=30,y=580)
        addBtnTabPlacaMae = tk.Button(self.root, text="Estoque Computadores", bd=3, command=self.tabFunComputadorDesktop, relief="raised", bg="light gray", width=40, font=("Tenorite Regular", 10, "bold"))
        addBtnTabPlacaMae.place(x=30, y=615)

        self.detFrame = tk.Frame(self.root, bd=5, relief="ridge", bg="light gray")
        self.detFrame.place(x=400, y=100, width=850, height=500)

        






    def tabFunPlacaMae(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4","5"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Socket")
        self.table.heading("4", text="RAM")
        self.table.heading("5", text="Preço (R$)")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=100, stretch=False, anchor="center")
        self.table.column("4", width=100, stretch=False, anchor="center")
        self.table.column("5", width=100, stretch=False)
        self.table.pack(fill="both", expand=1)


        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)



    def tabFunProcessador(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Socket")
        self.table.heading("4", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=100, stretch=False, anchor="center")
        self.table.column("4", width=200, stretch=False)
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)



    def tabFunMemoriaRAM(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4","5"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Quantidade")
        self.table.heading("4", text="Modelo")
        self.table.heading("5", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=70, stretch=False, anchor="center")
        self.table.column("4", width=70, stretch=False, anchor="center")
        self.table.column("5", width=70, stretch=False, anchor="center")
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)



    def tabFunArmazenamento(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4","5"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Quantidade")
        self.table.heading("4", text="Capacidade")
        self.table.heading("5", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=70, stretch=False, anchor="center")
        self.table.column("4", width=70, stretch=False, anchor="center")
        self.table.column("5", width=70, stretch=False, anchor="center")
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)



    def tabFunPlacaVideo(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Marca")
        self.table.heading("4", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=100, stretch=False, anchor="center")
        self.table.column("4", width=100, stretch=False, anchor="center")
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)


    
    def tabFunFonte(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Potência")
        self.table.heading("4", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=100, stretch=False, anchor="center")
        self.table.column("4", width=100, stretch=False, anchor="center")
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)



    def tabFunGabinete(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Nome")
        self.table.heading("3", text="Tamanho")
        self.table.heading("4", text="Preço")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=100, stretch=False, anchor="center")
        self.table.column("4", width=100, stretch=False, anchor="center")
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)


    
    def tabFunComputadorDesktop(self):
        tabFrame = tk.Frame(self.detFrame, bd=4, relief="sunken", bg="cyan")
        tabFrame.place(x=0, y=0, width=840, height=490)

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(tabFrame, xscrollcommand=x_scrol.set, yscrollcommand=y_scrol.set,
                                  columns=("1","2","3","4"))
        
        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("1", text="ID")
        self.table.heading("2", text="Especificações")
        self.table.heading("3", text="Data")
        self.table.heading("4", text="Preço Final")
        self.table["show"]= "headings"
        
        self.table.column("1", width=50, stretch=False, anchor="center")
        self.table.column("3", width=70, stretch=False, anchor="center")
        self.table.column("4", width=120, stretch=False)
        self.table.pack(fill="both", expand=1)

        deleteButton = tk.Button(tabFrame, command=tabFrame.destroy, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=790, y=2, width=23, height=21)

    
    




    
    def addFrameFunProcessador(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)
        
        nomeLabelProcessador = tk.Label(self.addFrame, text="Insira o nome do Processador:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelProcessador.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeProcessador = tk.Entry(self.addFrame, width=33, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeProcessador.grid(row=0, column=1, padx=10, pady=30)

        socketLabelProcessador = tk.Label(self.addFrame, text="Insira o socket do Processador:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        socketLabelProcessador.grid(row=1, column=0, padx=20, pady=30)
        self.rollSocketProcessador = tk.Entry(self.addFrame, width=33, font=("Tenorite Regular", 16), bd=3)
        self.rollSocketProcessador.grid(row=1, column=1, padx=10, pady=30)

        precoLabelProcessador = tk.Label(self.addFrame, text="Insira o preço do Processador:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoLabelProcessador.grid(row=2, column=0, padx=20, pady=30)
        self.rollPrecoProcessador = tk.Entry(self.addFrame, width=33, font=("Tenorite Regular", 16), bd=3)
        self.rollPrecoProcessador.grid(row=2, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresProcessador, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=300, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)


        

    def addFrameFunPlacaMae(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)
        
        nomeLabelMae = tk.Label(self.addFrame, text="Insira o nome da Placa-Mãe:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelMae.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeMae = tk.Entry(self.addFrame, width=30, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeMae.grid(row=0, column=1, padx=10, pady=30)

        socketLabelMae = tk.Label(self.addFrame, text="Insira o socket da Placa-Mãe:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        socketLabelMae.grid(row=1, column=0, padx=20, pady=30)
        self.rollsocketMae = tk.Entry(self.addFrame, width=30, font=("Tenorite Regular", 16), bd=3)
        self.rollsocketMae.grid(row=1, column=1, padx=10, pady=30)

        MRamLabelMae = tk.Label(self.addFrame, text="Insira o modelo RAM da Placa-Mãe:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        MRamLabelMae.grid(row=2, column=0, padx=20, pady=30)
        self.rollMRamMae = tk.Entry(self.addFrame, width=30, font=("Tenorite Regular", 16), bd=3)
        self.rollMRamMae.grid(row=2, column=1, padx=10, pady=30)

        precoLabelMae = tk.Label(self.addFrame, text="Insira o preço da Placa-Mãe:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoLabelMae.grid(row=3, column=0, padx=20, pady=30)
        self.rollprecoMae = tk.Entry(self.addFrame, width=30, font=("Tenorite Regular", 16), bd=3)
        self.rollprecoMae.grid(row=3, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresPlacaMae, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=380, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

        

    def addFrameFunMemoria(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        nomeLabelRAM = tk.Label(self.addFrame, text="Insira o nome da Memória-RAM:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelRAM.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeRAM = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeRAM.grid(row=0, column=1, padx=10, pady=30)

        quantLabelRAM = tk.Label(self.addFrame, text="Insira a quantidade de Memórias:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        quantLabelRAM.grid(row=1, column=0, padx=20, pady=30)
        self.rollquantRAM = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 16), bd=3)
        self.rollquantRAM.grid(row=1, column=1, padx=10, pady=30)

        modeloRAMLabel = tk.Label(self.addFrame, text="Insira o modelo da Memória-RAM:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        modeloRAMLabel.grid(row=2, column=0, padx=20, pady=30)
        self.rollmodeloRAM = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 16), bd=3)
        self.rollmodeloRAM.grid(row=2, column=1, padx=10, pady=30)

        precoRAMLabel = tk.Label(self.addFrame, text="Insira o preço da Memória-RAM:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoRAMLabel.grid(row=3, column=0, padx=20, pady=30)
        self.rollprecoRAM = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 16), bd=3)
        self.rollprecoRAM.grid(row=3, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresMemoria, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=380, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

    def addFrameFunArmazenamento(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        nomeLabelArmz = tk.Label(self.addFrame, text="Insira o nome da unidade de armazenamento:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        nomeLabelArmz.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeArmz = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 13), bd=3)
        self.rollNomeArmz.grid(row=0, column=1, padx=10, pady=30)

        quantLabelArmz = tk.Label(self.addFrame, text="Insira a quantidade da unidade de armazenamento:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        quantLabelArmz.grid(row=1, column=0, padx=20, pady=30)
        self.rollquantArmz = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 13), bd=3)
        self.rollquantArmz.grid(row=1, column=1, padx=10, pady=30)

        modeloArmzLabel = tk.Label(self.addFrame, text="Insira a capacidade da unidade de armazenamento:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        modeloArmzLabel.grid(row=2, column=0, padx=20, pady=30)
        self.rollcapacidadeArmz = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 13), bd=3)
        self.rollcapacidadeArmz.grid(row=2, column=1, padx=10, pady=30)

        precoArmzLabel = tk.Label(self.addFrame, text="Insira o preço da unidade de armazenamento:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        precoArmzLabel.grid(row=3, column=0, padx=20, pady=30)
        self.rollprecoArmz = tk.Entry(self.addFrame, width=31, font=("Tenorite Regular", 13), bd=3)
        self.rollprecoArmz.grid(row=3, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresArmazenamento, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=380, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

    def addFrameFunPlacaVideo(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        nomeLabelVid = tk.Label(self.addFrame, text="Insira o nome da Placa de Vídeo:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelVid.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeVid = tk.Entry(self.addFrame, width=32, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeVid.grid(row=0, column=1, padx=10, pady=30)

        marcaLabelVid = tk.Label(self.addFrame, text="Insira a marca da Placa de Vídeo:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        marcaLabelVid.grid(row=1, column=0, padx=20, pady=30)
        self.rollmarcaVid = tk.Entry(self.addFrame, width=32, font=("Tenorite Regular", 16), bd=3)
        self.rollmarcaVid.grid(row=1, column=1, padx=10, pady=30)

        precoVidLabel = tk.Label(self.addFrame, text="Insira o preço da Placa de Vídeo:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoVidLabel.grid(row=2, column=0, padx=20, pady=30)
        self.rollprecoVid = tk.Entry(self.addFrame, width=32, font=("Tenorite Regular", 16), bd=3)
        self.rollprecoVid.grid(row=2, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresPlacaVideo, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=300, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

    def addFrameFunFonte(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        nomeLabelFonte = tk.Label(self.addFrame, text="Insira o nome da Fonte:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelFonte.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeFonte = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeFonte.grid(row=0, column=1, padx=10, pady=30)

        LabelWFonte = tk.Label(self.addFrame, text="Insira a potência (W) da Fonte:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        LabelWFonte.grid(row=1, column=0, padx=20, pady=30)
        self.rollWFonte = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollWFonte.grid(row=1, column=1, padx=10, pady=30)

        precoFonteLabel = tk.Label(self.addFrame, text="Insira o preço da Fonte:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoFonteLabel.grid(row=2, column=0, padx=20, pady=30)
        self.rollprecoFonte = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollprecoFonte.grid(row=2, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresFonte, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=300, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

    def addFrameFunGabinete(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        nomeLabelGab = tk.Label(self.addFrame, text="Insira o nome do Gabinete:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        nomeLabelGab.grid(row=0, column=0, padx=20, pady=30)
        self.rollNomeGab = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollNomeGab.grid(row=0, column=1, padx=10, pady=30)

        LabelGab = tk.Label(self.addFrame, text="Insira o tamanho do Gabinete:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        LabelGab.grid(row=1, column=0, padx=20, pady=30)
        self.rollGab = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollGab.grid(row=1, column=1, padx=10, pady=30)

        precoGabLabel = tk.Label(self.addFrame, text="Insira o preço do Gabinete:", font=("Tenorite Regular", 17, "bold"), bg="light gray")
        precoGabLabel.grid(row=2, column=0, padx=20, pady=30)
        self.rollprecoGab = tk.Entry(self.addFrame, width=34, font=("Tenorite Regular", 16), bd=3)
        self.rollprecoGab.grid(row=2, column=1, padx=10, pady=30)

        okbutton = tk.Button(self.addFrame, command=self.valoresGabinete, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=300, y=300, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)

    def addFrameFunComputadorDesktop(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="sunken", bg="light gray")
        self.addFrame.place(width=850, height=500, x=400, y=100)

        LabeldataPC = tk.Label(self.addFrame, text="Insira a data da montagem:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        LabeldataPC.grid(row=0, column=0, padx=20, pady=30)
        self.rolldataPC = tk.Entry(self.addFrame, width=41, font=("Tenorite Regular", 13), bd=3)
        self.rolldataPC.grid(row=0, column=1, padx=10, pady=30)

        precoPCLabel = tk.Label(self.addFrame, text="Insira o preço final do computador:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        precoPCLabel.grid(row=1, column=0, padx=20, pady=30)
        self.rollprecoFinalPC = tk.Entry(self.addFrame, width=41, font=("Tenorite Regular", 13), bd=3)
        self.rollprecoFinalPC.grid(row=1, column=1, padx=10, pady=30)

        especLabelPC = tk.Label(self.addFrame, text="Insira as especificações do PC montado:", font=("Tenorite Regular", 14, "bold"), bg="light gray")
        especLabelPC.grid(row=2, column=0, padx=20, pady=30)
        self.rollspecsPC = tk.Entry(self.addFrame, width=41, font=("Tenorite Regular", 13), bd=3)
        self.rollspecsPC.place(x=434, y=210, height=255)

        okbutton = tk.Button(self.addFrame, command=self.valoresPC, text="Adicionar", bd=3, relief="raised", bg="light gray", font=("Tenorite Regular", 17, "bold"))
        okbutton.place(x=115, y=335, width=200, height=50)

        deleteButton = tk.Button(self.addFrame, command=self.desAdd, text="X", bd=3, relief="raised", bg='light gray', font=("Tenorite Regular", 17, "bold"))
        deleteButton.place(x=818, y=2, width=23, height=21)


    def desAdd(self):
        self.addFrame.destroy()
    
    def valoresPlacaMae(self):

        nomePl = self.rollNomeMae.get()
        socketPl = self.rollsocketMae.get()
        RamPl = self.rollMRamMae.get()
        precoPl = self.rollprecoMae.get()

        if nomePl and socketPl and RamPl and precoPl:
            precoPldb = float(precoPl)

            try:
                self.databaseFunction()
                self.cur.execute("insert into placa_mae(nome,socketPlacaMae,modelo,preco) values(%s,%s,%s,%s)",(nomePl,socketPl,RamPl,precoPl))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Placa-Mãe {nomePl} com preço R$:{precoPldb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from placa_mae where preco=%s",precoPldb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()

        

    def valoresProcessador(self):

        nomePr = self.rollNomeProcessador.get()
        socketPr = self.rollSocketProcessador.get()
        precoPr = self.rollPrecoProcessador.get()

        if nomePr and socketPr and precoPr:
            precoPrdb = float(precoPr)

            try:
                self.databaseFunction()
                self.cur.execute("insert into processador(nome,socketProcessador,preco) values(%s,%s,%s)",(nomePr,socketPr,precoPrdb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Processador {nomePr} com preço R$:{precoPrdb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from processador where preco=%s",precoPrdb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()



    
    def valoresMemoria(self):

        nomeMem = self.rollNomeRAM.get()
        QuantMem = self.rollquantRAM.get()
        TipoMem = self.rollmodeloRAM.get()
        precoMem = self.rollprecoRAM.get()

        if nomeMem and QuantMem and TipoMem and precoMem:
            QuantMemdb = int(QuantMem)
            precoMemdb = float(precoMem)

            try:
                self.databaseFunction()
                self.cur.execute("insert into memoria_ram(nome,quantidade,modelo,preco) values(%s,%s,%s,%s)",(nomeMem,QuantMemdb,TipoMem,precoMemdb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Memória {nomeMem} com preço R$:{precoMemdb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from memoria_ram where preco=%s",precoMemdb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()



    def valoresArmazenamento(self):

        nomeArmz = self.rollNomeArmz.get()
        quantArmz = self.rollquantArmz.get()
        capacArmz = self.rollcapacidadeArmz.get()
        precoArmz = self.rollprecoArmz.get()

        if nomeArmz and quantArmz and capacArmz and precoArmz:
            quantArmzdb = int(quantArmz)
            precoArmzdb = float(precoArmz)
            
            try:
                self.databaseFunction()
                self.cur.execute("insert into armazenamento(nome,quantidade,capacidade,preco) values(%s,%s,%s,%s)",(nomeArmz,quantArmzdb,capacArmz,precoArmzdb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Armazenamento {nomeArmz} com preço R$:{precoArmzdb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from armazenamento where preco=%s",precoArmzdb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()



    
    def valoresFonte(self):

        nomeFonte = self.rollNomeFonte.get()
        potenciaFonte = self.rollWFonte.get()
        precoFonte = self.rollprecoFonte.get()

        if nomeFonte and potenciaFonte and precoFonte:
            precoFontedb = float(precoFonte)

            try:
                self.databaseFunction()
                self.cur.execute("insert into fonte(nome,potenciaW,preco) values(%s,%s,%s)",(nomeFonte,potenciaFonte,precoFontedb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Fonte {nomeFonte} com preço R$:{precoFontedb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from fonte where preco=%s",precoFontedb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()








    def valoresGabinete(self):

        nomeGab = self.rollNomeGab.get()
        tamanhoGab = self.rollGab.get()
        precoGab = self.rollprecoGab.get()

        if nomeGab and tamanhoGab and precoGab:
            precoGabdb = float(precoGab)
            try:
                self.databaseFunction()
                self.cur.execute("insert into gabinete(nome,tamanho,preco) values(%s,%s,%s)",(nomeGab,tamanhoGab,precoGabdb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Gabinete {nomeGab} com preço R$:{precoGabdb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from gabinete where preco=%s",precoGabdb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()






    def valoresPlacaVideo(self):

        nomePlacaVideo = self.rollNomeVid.get()
        marcaPlacaVideo = self.rollmarcaVid.get()
        precoPlacaVideo = self.rollprecoVid.get()

        if nomePlacaVideo and marcaPlacaVideo and precoPlacaVideo:
            precoPlacaVideodb = float(precoPlacaVideo)

            try:
                self.databaseFunction()
                self.cur.execute("insert into placa_de_video(nome,marca,preco) values(%s,%s,%s)",(nomePlacaVideo,marcaPlacaVideo,precoPlacaVideodb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Placa de vídeo {nomePlacaVideo} com preço R$:{precoPlacaVideodb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from placa_de_video where preco=%s",precoPlacaVideodb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()




    
    def valoresPC(self):

        especsPC = self.rollspecsPC.get()
        dataPC = self.rolldataPC.get()
        precoFinalPC = self.rollprecoFinalPC.get()

        if especsPC and dataPC and precoFinalPC:
            precoFinalPCdb = float(precoFinalPC)
            
            try:
                self.databaseFunction()
                self.cur.execute("insert into computador_desktop(especificacoes,data_Montagem,preco_Final) values(%s,%s,%s)",(especsPC,dataPC,precoFinalPCdb))
                self.con.commit()
                tk.messagebox.showinfo("Successo", f"Computador com preço R$:{precoFinalPCdb} foi registrada!")
                self.desAdd()

                self.cur.execute("select * from computador_desktop where preco_Final=%s",precoFinalPCdb)
                row = self.cur.fetchone()
                
                self.table.insert('', tk.END, values=row)

                self.con.close()

            
            except Exception as e:
                tk.messagebox.showerror(("Erro", f"Erro: {e}"))
                self.addFrame.destroy()
                self.desAdd()

        else:
            tk.messagebox.showerror("Erro, por favor preencha todas as opções obrigatórias:")
            self.desAdd()





    




    def databaseFunction(self):
        self.con = pymysql.connect(host="localhost", user="root", password="admin", database="bancopc")
        self.cur = self.con.cursor()


root = tk.Tk()
obj = std(root)
root.mainloop()
