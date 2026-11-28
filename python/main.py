from os import system # Módulo referente a limpeza das saídas do terminal


import primeira_unidade
import segunda_unidade
import terceira_unidade


if __name__ == "__main__":
    system("clear||cls") #Limpeza geral ao iniciar terminal

    # Apresentação
    print("="*50)
    LT = "LINHAS DE TRANSMISSÃO"
    print(LT.center(50, ' '))

    EQ3 = "EQUACIONAMENTOS PARA ÁS 3 UNIDADES"
    print(EQ3.center(50, ' '))

    PP = "José de Patrocínio"
    print(PP.center(50, ' '))

    SEMESTRE = "2026.2"
    print(SEMESTRE.center(50, ' '))

    NOME = "Wellington S.O"
    print(NOME.center(50, ' '))

    #MENU DE OPÇOES
    def menu_prin():        
        print("="*50)
        menu1 = "MENU DE OPÇÕES"
        print(menu1.center(50, ' '))
        #print("0 - APRESENTAR MENU")
        print("0 - SOBRE O ALGORITMO")
        print("1 - UNIDADE 1")
        print("2 - UNIDADE 2")
        print("3 - UNIDADE 3")
        print("="*50)
        
        nn = 0; 
        nn = int(input()) #ARMAZENA ENTRADA DOS USUÁRIOS

        while (nn > 4):
            print("Somente números inteiros de 1 a 4")
            nn = int(input()) #ARMAZENA ENTRADA DOS USUÁRIOS
            
        if nn == 5:
            print("zero")
            system("clear||cls")
            return
        elif nn == 0:
            print("ZERO")
        elif nn == 1:
            exit2 = 0
            while True: 
                system("clear||cls")
                
                print("="*50)

                print("LISTA DE EQUAÇÕES DA PRIMEIRA UNIDADE".center(50, ' '))
                menu1 = "MENU DE OPÇÕES"
                print(menu1.center(50, ' '))
                print("0 - VOLTAR AO MENU PRINCIPAL")
                print("1 - VELOCIDADE DE PROPAGAÇÃO")
                print("2 - CÁLCULO DA FREQUÊNCIA (1/T)")
                print("3 - CÁLCULO DA FREQUÊNCIA (v_prop/com_onda)")
                print("4 - TANGENTE DE PERDAS (DELTA)")
                print("5 - CONSTANTE DE PROPAGAÇÃO (GAMA)")
                print("6 - IMPEDÂNCIA INTRÍSECA DO MEIO (n)")
                print("7 - VELOCIDADE DE PROPAGAÇAO (LAMBDA E F)")
                print("8 - VELOCIDADE DE PROPAGAÇAO (BETA E F)")
                print("9 - TENSÃO CABO COAXIAL (V)")
                print("10 - CAMPO ELÉTRICO CABO COAXIAL (E)")
                print("11 - PRÂMETROS DISTRIBUÍDOS CABO COAXIAL (R, L, G, C)")
                print("12 - PRÂMETROS DISTRIBUÍDOS LINHA BIFILAR (R, L, G, C)")
                print("13 - CONSTANTE DE PROPAGAÇÃO GERAL (R, L, G, C, f)")
                print("14 - CONSTANTE DE PROPAGAÇÃO SEM PERDAS (R, L, G, C, f)")
                print("15 - CONSTANTE DE PROPAGAÇÃO SEM DISTORÇÃO OU CABO COAXIAL COM DIELÉTRICO NÃO MAGNÉTICO(R, L, G, C, f)")
                print("16 - IMPEDÂNCIA CARACTERÍSTICA GERAL Z0 (R, L, G, C, f)")
                print("17 - IMPEDÂNCIA CARACTERÍSTICA SEM PERDAS OU SEM DISTORÇÃO Z0 (L, C)")
                print("18 - IMPEDÂNCIA CARACTERÍSTICA CABO COAXIAL COM DIELÉTRICO NÃO MAGNÉTICO Z0 (er, a, b)")
 
                #COEFICINETE DE REFLEXÃO (GAMA+)

                print("="*50)

                nn = int(input()) #ARMAZENA ENTRADA DOS USUÁRIOS

                if nn == 0:
                    return
                elif nn == 1:
                    print("Permeabilidade relativa:", end=" ")
                    mi_r  = float(input())
                    print("Permissividade relativa:", end=" ")
                    eps_r = float(input())

                    print("Velocidade encontrada m/s: ", end=" ")
                    print(primeira_unidade.vel_prop(mi_r,  eps_r ))
                    exit = input()


                    #primeira_unidade.coef_refl()
                    #print(f'O coeficiente calculado é: {(Z_L - Z_0) / (Z_L + Z_0)}')
                elif nn == 2:
                    print("Período (s): ", end=" ")
                    t_1  = float(input())
                    print("Frequência calculada: ", end=" ")
                    print(primeira_unidade.freq_1(t_1))
                    exit = input()
                elif nn == 3:
                    print("Velocidade de Propagação: ", end=" ")
                    v_prop  = float(input())
                    print("Comprimento de onda: ", end=" ")
                    com_onda = float(input())
                    
                    print("Frequência calculada: ", end=" ")
                    print(primeira_unidade.freq_2(v_prop, com_onda))
                    # Velocidade: 300000000
                    # Comprimento de onda: 0.000000620
                    # Frequência: 483870967741935.5 
                    exit = input()
                elif nn == 4:
                    print("Condutância: ", end=" ")
                    cond_  = float(input())
                    print("Frequência: ", end=" ")
                    f_2 = float(input())
                    print("Permissividade: ", end=" ")
                    permi_ = complex(input())
                    
                    print("Tangente de perdas: ", end=" ")
                    print(primeira_unidade.tang_perdas(cond_, f_2, permi_))
                    
                    #Cobre
                    # cond: 58000000
                    # f: 100000000
                    #  1+0j
                    exit = input()
                elif nn == 5:
                    print("Permeabilidade: ", end=" ")
                    mi_ = float(input())
                    print("Permissividade: ", end=" ")
                    pe_ = float(input())
                    print("Condutividade: ", end=" ")
                    con_ = float(input())
                    print("Frequência: ", end=" ")
                    f_ = float(input())
                    
                    a_, b_ = primeira_unidade.constant_prop(mi_, pe_, con_,f_)
                    print(f'A constante de prppagação encontrada é igual a: {a_}, {b_}')
                    exit = input()
                    # Permeabilidade:  1
                    # Permissividade:  1
                    # Condutividade:  56000000
                    # Frequência:  2500000000
                    # Saída: A constante de prppagação encontrada é igual a: 743436.5122595922, 743436.5122595922               
                elif nn == 6:
                    print("Permeabilidade: ", end=" ")
                    mi_ = float(input())
                    print("Permissividade: ", end=" ")
                    pe_ = float(input())
                    print("Condutividade: ", end=" ")
                    con_ = float(input())
                    print("Frequência: ", end=" ")
                    f_ = float(input())
                    
                    a_ = primeira_unidade.Z0(mi_, pe_, con_, f_)
                    print(f'A impedância intríseca do meio é: {a_}')
                    exit = input()
                    # Permeabilidade:  1
                    # Permissividade:  0.0001
                    # Condutividade:  56000000
                    # Frequência:  2400000000
                    # Saída: A impedância caracteristica da linha encontrada é: (0.013007429349494476+0.013007429349491374j)
                elif nn == 7:
                    print("Frequência: ", end=" ")
                    f = float(input())
                    print("Lambda : ", end=" ")
                    lambd_ = float(input())
                    print(f'A velocidade encontarda é: {primeira_unidade.velo_2(f, lambd_)}')
                    exit = input()
                    # Frequência:  2400000000
                    # Lambda :  0.124
                    # A velocidade encontarda é: 297600000.0
                elif nn == 8:  #testado
                    print("Frequência: ", end=" ")
                    f = float(input())
                    print("Beta : ", end=" ")
                    beta_ = float(input())
                    print(f'A velocidade encontarda é: {primeira_unidade.vel_3(f, beta_)}')
                    exit = input()
                    # Frequência:  2400000000
                    # Lambda :  0.124
                    # A velocidade encontarda é: 297600000.0
                elif nn == 9:
                    print("Diferença de potêncial (V_0): ", end ="")
                    V_o = float(input())
                    print("Raio do condutor interno (a): ", end ="")
                    a = float(input())
                    print("Raio do dielétrico (b): ", end ="")
                    b = float(input())
                    print("Distância a ser calculada (p): ", end ="")
                    p = float(input())
                    print(f'A tensão calculada é: {primeira_unidade.v_cabo_coaxial(V_o, a, b, p)}')                                        
                    exit = input()
                elif nn == 10:
                    print("Diferença de potêncial (V_0): ", end ="")
                    V_o = float(input())
                    print("Raio do condutor interno (a): ", end ="")
                    a = float(input())
                    print("Raio do dielétrico (b): ", end ="")
                    b = float(input())
                    print("Distância a ser calculada (p): ", end ="")
                    p = float(input())
                    print(f'O campo encontrado é: {primeira_unidade.e_t(V_o, a, b, p)}')                                        
                    exit = input()
                elif nn == 11:  
                    
                    print("Raio do condutor interno (a): ", end ="")
                    a = float(input())
                    print("Raio do dielétrico (b): ", end ="")
                    b = float(input())
                    print("Permissividade (e): ", end ="")
                    e = float(input())
                    print("Permeabiliade (m):", end ="")
                    m = float(input())
                    print("Condutividade do condutor (qc):", end ="")
                    c = float(input())
                    print("Condutividade do dielétrico (qd):", end ="")
                    d = float(input())
                    print("Frequência ():", end ="")
                    f = float(input())
                    print(f'Os parâmetros encontrados para o cabo coaxial foram (R, L, G, C): {primeira_unidade.p_d_cabocoaxial(a, b, e, m, c, d, f)}')                                        
                    exit = input()
                elif nn == 12:  
                    
                    print("Raio do condutor interno (a): ", end ="")
                    a = float(input())
                    print("Distancia dos condutores (d): ", end ="")
                    d = float(input())
                    print("Permissividade (e): ", end ="")
                    e = float(input())
                    print("Permeabiliade (m):", end ="")
                    m = float(input())
                    print("Condutividade do condutor (qc):", end ="")
                    c = float(input())
                    print("Condutividade do dielétrico (qd):", end ="")
                    d = float(input())
                    print("Frequência ():", end ="")
                    f = float(input())
                    print(f'Os parâmetros encontrados para a linha bifilar foram (R, L, G, C): {primeira_unidade.p_d_linhabifilar(a, d, e, m, c, d, f)}')                                        
                    exit = input()                   
                elif nn == 13:  
                    
                    print("Resistência por unidade de comprimento (R): ", end ="")
                    r = float(input())
                    print("Indutância por unidade de comprimento (L): ", end ="")
                    l = float(input())
                    print("Condutância por unidade de comprimento (G): ", end ="")
                    g = float(input())
                    print("Capacitância por unidade de comprimento (C):", end ="")
                    c = float(input())
                    print("Frequência (f):", end ="")
                    f = float(input())
        
                    print(f'A constate de propagação encontrada foi: {primeira_unidade.cont_prop_geral(r, l, g, c, f)}') 
                                                           
                    exit = input()       
                elif nn == 14:  
                    print("Indutância por unidade de comprimento (L): ", end ="")
                    l = float(input())
                    print("Capacitância por unidade de comprimento (C):", end ="")
                    c = float(input())
                    print("Frequência (f):", end ="")
                    f = float(input())
        
                    print(f'A constate de propagação encontrada foi: {primeira_unidade.cont_prop_sp(l, c, f)}') 
                                                           
                    exit = input()  
                elif nn == 15:  
                    
                    print("Resistência por unidade de comprimento (R): ", end ="")
                    r = float(input())
                    print("Indutância por unidade de comprimento (L): ", end ="")
                    l = float(input())
                    print("Condutância por unidade de comprimento (G): ", end ="")
                    g = float(input())
                    print("Capacitância por unidade de comprimento (C):", end ="")
                    c = float(input())
                    print("Frequência (f):", end ="")
                    f = float(input())
        
                    print(f'A constate de propagação encontrada foi: {primeira_unidade.cont_prop_sd(r, l, g, c, f)}') 
                                                           
                    exit = input()    
                elif nn == 16:  
                    
                    print("Resistência por unidade de comprimento (R): ", end ="")
                    r = float(input())
                    print("Indutância por unidade de comprimento (L): ", end ="")
                    l = float(input())
                    print("Condutância por unidade de comprimento (G): ", end ="")
                    g = float(input())
                    print("Capacitância por unidade de comprimento (C):", end ="")
                    c = float(input())
                    print("Frequência (f):", end ="")
                    f = float(input())
        
                    print(f'A impedãncia característica encontrada foi: {primeira_unidade.z0_geral(r, l, g, c, f)}') 
                    exit = input()   
                elif nn == 17:  
                
                    print("Indutância por unidade de comprimento (L): ", end ="")
                    l = float(input())
                    print("Capacitância por unidade de comprimento (C):", end ="")
                    c = float(input())

                    print(f'A impedãncia característica encontrada foi: {primeira_unidade.z0_spd(l, c)}') 
                    exit = input()  
                elif nn == 18:   #TESTADO er = 2.5, a = 0.5, b = 1.5 -> z0 = ~46  
                    
                    print("Permissividade relativa (er): ", end ="")
                    er = float(input())
                    print("Raio do condutor interno (a): ", end ="")
                    a = float(input())
                    print("Raio do dielétrico (b): ", end ="")
                    b = float(input())
        
                    print(f'A impedãncia característica encontrada foi: {primeira_unidade.z0_cabocoaxial_dnmag(er, a, b )}') 
                    exit = input()                                            
                print("="*50)


        
        elif nn == 3:
            print("tres")
        elif nn == 4:
            print("4")
        else:
            print("Somente números inteiros de 0 a 4")

    while True:
            menu_prin()
            system("clear||cls")



        




    
