# This is the Python script for your project
#funcao 2.1.1
def cria_intersecao(col, lin):
    if not isinstance(col, str):
        raise ValueError('cria_intersecao: argumentos invalidos')
    if len(col) != 1:
        raise ValueError('cria_intersecao: argumentos invalidos')
    if not 65 <= ord(col) <= 83:
        raise ValueError('cria_intersecao: argumentos invalidos')
    if not isinstance(lin, int) or isinstance(lin, bool):
        raise ValueError('cria_intersecao: argumentos invalidos')
    if not 1 <= lin <= 19:
        raise ValueError('cria_intersecao: argumentos invalidos')
    return (col, lin)

def obtem_col(i):
    return i[0]
def obtem_lin(i):
    return i[1]

def eh_intersecao(arg):
    if not isinstance(arg, tuple):
        return False 
    if len(arg) != 2:
        return False
    if not isinstance(obtem_col(arg), str):
        return False
    if len(obtem_col(arg)) != 1:
        return False 
    if not isinstance(obtem_lin(arg), int):
        return False
    return True
    
def intersecoes_iguais(i1, i2):
    return i1 == i2

def intersecao_para_str(i):
    return obtem_col(i) + str(obtem_lin(i))

def str_para_intersecao(s):
    return cria_intersecao(s[0], int(s[1:]))

def obtem_intersecoes_adjacentes(i, l):
    col_i, lin_i = obtem_col(i), obtem_lin(i)
    col_l, lin_l = obtem_col(l), obtem_lin(l)
    intersecoes_adjacentes = []

    if col_i > 'A':
        intersecoes_adjacentes.append((chr(ord(col_i) - 1), lin_i))
    if col_i < col_l:
        intersecoes_adjacentes.append((chr(ord(col_i) + 1), lin_i))
    if lin_i < lin_l:
        intersecoes_adjacentes.append((col_i, lin_i + 1))
    if lin_i > 1:
        intersecoes_adjacentes.append((col_i, lin_i - 1))
    return ordena_intersecoes(intersecoes_adjacentes)

def ordena_intersecoes(t):
    resultado = list(t)
    return tuple(sorted(resultado, key=lambda x: (obtem_lin(x), obtem_col(x))))

#funcao 2.1.2
def cria_pedra_branca():
    return 'O'
def cria_pedra_preta():
    return 'X'
def cria_pedra_neutra():
    return '.'

def eh_pedra(arg):
    return arg == 'O' or arg == 'X' or arg == '.'
def eh_pedra_branca(p):
    return p == 'O'
def eh_pedra_preta(p):
    return p == 'X'

def pedras_iguais(p1, p2):
    return p1 == p2

def pedra_para_str(p):
    if p == 'O':
        return 'O'
    elif p == 'X':
        return 'X'
    else:
        return '.'
    
def eh_pedra_jogador(p):
    return eh_pedra_branca(p) or eh_pedra_preta(p)

#funcao 2.1.3
def cria_goban_vazio(n):
    if not isinstance(n, int) or (n not in (9, 13, 19)):
        raise ValueError('cria_goban_vazio: argumento invalido')
    goban = []
    for colunas in range(ord('A'), ord('A') + n):
        for linhas in range(1, n + 1):
            goban.append([(chr(colunas), linhas), cria_pedra_neutra()])
    return goban

def cria_goban(n, ib, ip):
    if not isinstance(n, int) or (n not in (9, 13, 19)):
        raise ValueError('cria_goban: argumentos invalidos')
    if not isinstance(ib, tuple) or not isinstance(ip, tuple):
        raise ValueError('cria_goban: argumentos invalidos')

    if len(ib) > 0 and not all(eh_intersecao(intersecao) for intersecao in ib):
        raise ValueError('cria_goban: argumentos invalidos')

    if len(ip) > 0 and not all(eh_intersecao(intersecao) for intersecao in ip):
        raise ValueError('cria_goban: argumentos invalidos')
    if any(intersecao in ib for intersecao in ip):
        raise ValueError('cria_goban: argumentos invalidos')
    for intersecao in ib:
        if (obtem_lin(intersecao) > n or 65 <= ord(obtem_col(intersecao)) <= n):
            raise ValueError('cria_goban: argumentos invalidos')
    for intersecao in ip:
        if (obtem_lin(intersecao) > n or 65 <= ord(obtem_col(intersecao)) <= n):
            raise ValueError('cria_goban: argumentos invalidos')
    if len(set(ib)) != len(ib) or len(set(ip)) != len(ip):
        raise ValueError('cria_goban: argumentos invalidos')

    goban = []
    for coluna in range(ord('A'), ord('A') + n):
        for linha in range(1, n + 1):
            posicao = (chr(coluna), linha)
            if posicao in ib:
                goban.append([posicao, cria_pedra_branca()])
            elif posicao in ip:
                goban.append([posicao, cria_pedra_preta()])
            else:
                goban.append([posicao, cria_pedra_neutra()])
    return goban
def cria_copia_goban(t):
    novo_goban = []
    for intersecao in t:
        nova_intersecao = [obtem_col(intersecao), obtem_lin(intersecao)]
        novo_goban.append(nova_intersecao)
    return novo_goban

def obtem_ultima_intersecao(g):
    ultima_intersecao = None
    for intersecao in g:
        ultima_intersecao = intersecao[0]
    return ultima_intersecao

def obtem_pedra(g, i):
    for intersecao in g:
        coordenadas, pedra = intersecao
        if i == coordenadas:
            return pedra
        
def obtem_cadeia(g, i):
    ultima_intersecao = obtem_ultima_intersecao(g)
    resultado = []
    fila = [i]
    while fila:
        intersecao = fila.pop()
        resultado.append(intersecao)
        intersecoes_adjacentes = obtem_intersecoes_adjacentes(intersecao, ultima_intersecao)
        if eh_pedra_branca(obtem_pedra(g, intersecao)) or eh_pedra_preta(obtem_pedra(g, intersecao)):
            for adjacente in intersecoes_adjacentes:
                if obtem_pedra(g, adjacente) == obtem_pedra(g, intersecao) and adjacente not in resultado + fila:
                    fila.append(adjacente)
        else:
            for adjacente in intersecoes_adjacentes:
                if obtem_pedra(g, adjacente) == obtem_pedra(g, intersecao) and adjacente not in resultado + fila:
                    fila.append(adjacente)
    return ordena_intersecoes(tuple(resultado))

def coloca_pedra(g, i, p):
    for intersecao in g:
        if i == intersecao[0]:
            intersecao[1] = p
    return g
def remove_pedra(g, i):
    for intersecao in g:
        if i == intersecao[0]:
            intersecao[1] = cria_pedra_neutra()
    return g
def remove_cadeia(g, t):
    for intersecao in g:
        for tuplo in t:
            if intersecao[0] == tuplo:
                intersecao[1] = cria_pedra_neutra()
    return g

def eh_goban(arg):
    return isinstance(arg, list) and all(isinstance(intersecao, list) and len(intersecao) == 2 for intersecao in arg)

def eh_intersecao_valida(g, i):
    for intersecoes in g:
        if i in intersecoes:
            return True
    return False

def gobans_iguais(g1, g2):
    if not eh_goban(g1) or not eh_goban(g2):
        return False
    return g1 == g2

def goban_para_str(g):
    def divide_em_linhas(g):
        n = int(len(g) ** 0.5)
        return [g[i:i + n] for i in range(0, len(g), n)]
    n = int(len(g) ** 0.5)
    sorted_list = sorted(g, key=lambda subl: (obtem_lin(subl[0]), obtem_col(subl[0])))
    linhas = divide_em_linhas(sorted_list)
    linhas.reverse()  # Inverte a ordem das linhas
    string = '   ' + ' '.join(chr(ord('A') + letra) for letra in range(n)) + '\n'
    for numero, linha in zip(range(n , 0, -1), linhas):
        if numero > 9:
            string += str(numero) + ' '
        else:
            string += ' ' + str(numero) + ' '
        for sublista in linha:
            pedra = sublista[1]
            if eh_pedra_branca(pedra):
                string += 'O '
            elif eh_pedra_preta(pedra):
                string += 'X '
            else:
                string += '. '
        if numero > 9:
            string += str(numero) + '\n'
        else:
            string += ' ' + str(numero) + '\n'
    return string + '   ' + ' '.join(chr(ord('A') + letra) for letra in range(n))

def obtem_territorios(g):
    territorios = set()
    for intersecao, pedra in g:
        if not (eh_pedra_branca(obtem_pedra(g, intersecao)) or eh_pedra_preta(obtem_pedra(g, intersecao))):
            cadeia = obtem_cadeia(g, intersecao)
            territorios.add(cadeia)
    return tuple(sorted(territorios, key=lambda terr: (obtem_lin(terr[0]), obtem_col(terr[0]))))


def obtem_adjacentes_diferentes(g, t):
    ultima_intersecao = obtem_ultima_intersecao(g)
    adjacentes_diferentes = set()
    for intersecao in t:
        adjacentes = obtem_intersecoes_adjacentes(intersecao, ultima_intersecao)
        for adjacente in adjacentes:
            if obtem_pedra(g, intersecao) == cria_pedra_neutra() and obtem_pedra(g, adjacente) != obtem_pedra(g, intersecao) \
            and adjacente not in adjacentes_diferentes:
                adjacentes_diferentes.add(adjacente)
            elif (eh_pedra_branca(obtem_pedra(g, intersecao)) or eh_pedra_preta(obtem_pedra(g, intersecao))) and obtem_pedra(g, adjacente) == cria_pedra_neutra() \
            and adjacente not in adjacentes_diferentes:
                adjacentes_diferentes.add(adjacente)
    return ordena_intersecoes(adjacentes_diferentes)


def jogada(g, i, p):
    coloca_pedra(g, i, p)
    ultima_intersecao = obtem_ultima_intersecao(g)
    adjacentes = obtem_intersecoes_adjacentes(i, ultima_intersecao)
    adjacentes_dif = []
    for intersecao in adjacentes:
        if obtem_pedra(g, i) != obtem_pedra(g, intersecao):
            adjacentes_dif.append(intersecao)
    for intersecao in adjacentes_dif:
        adjacentes_dif = obtem_cadeia(g, intersecao)

    if obtem_adjacentes_diferentes(g, adjacentes_dif) == ():
        for intersecao in adjacentes_dif:
            coloca_pedra(g, intersecao, cria_pedra_neutra())
    return g

def obtem_pedras_jogadores(g):
    num_pedras_branco = 0
    num_pedras_preta = 0
    for intersecao in g:
        posicao = intersecao[0]
        if eh_pedra_branca(obtem_pedra(g, posicao)):
            num_pedras_branco += 1
        elif eh_pedra_preta(obtem_pedra(g, posicao)):
            num_pedras_preta += 1
    return (num_pedras_branco, num_pedras_preta)

def calcula_pontos(g):
    num_pontos_branco, num_pontos_preto = obtem_pedras_jogadores(g)
    terr = obtem_territorios(g)
    for territorio in terr:
        fronteira = obtem_adjacentes_diferentes(g, territorio)
        if not fronteira:
            break
        cor_fronteira = eh_pedra_branca(obtem_pedra(g, fronteira[0]))
        if all(eh_pedra_branca(obtem_pedra(g, i)) == cor_fronteira for i in fronteira):
            if cor_fronteira:
                num_pontos_branco += len(territorio)
            else:
                num_pontos_preto += len(territorio)
    return (num_pontos_branco, num_pontos_preto)


def eh_jogada_legal(g, i, p, l):
    # Verifica se a interseção é válida
    if not eh_intersecao(i) or not eh_intersecao_valida(g, i):
        return False
    
    # Verifica se a interseção está vazia
    if obtem_pedra(g, i) != cria_pedra_neutra():
        return False
    
    # Faz uma cópia temporária do tabuleiro e realiza a jogada temporária
    temp_g = cria_copia_goban(g)
    jogada(temp_g, i, p)
    
    # Verifica se a jogada é repetição
    if gobans_iguais(temp_g, l):
        return False
    
    # Verifica se a jogada é suicida
    if not tem_liberdade(temp_g, i):
        return False
    
    return True

def tem_liberdade(g, i):
    # Verifica se a cadeia de pedras à qual a interseção pertence tem liberdades
    cadeia = obtem_cadeia(g, i)
    for intersecao in cadeia:
        adjacentes = obtem_intersecoes_adjacentes(intersecao, obtem_ultima_intersecao(g))
        for adjacente in adjacentes:
            if obtem_pedra(g, adjacente) == cria_pedra_neutra():
                return True
    return False


def turno_jogador(g, p, l):
    while True:
        try:
            jogada = input(f"Escreva uma intersecao ou 'P' para passar [{pedra_para_str(p)}]:").upper()
         
            if jogada == 'P':
                return False

            intersecao = str_para_intersecao(jogada)
        
            # Verifica se a jogada é válida e a interseção está vazia
            if eh_jogada_legal(g, intersecao, p, l) and eh_intersecao_valida(g, intersecao) and obtem_pedra(g, intersecao) == cria_pedra_neutra():
                coloca_pedra(g, intersecao, p)
                return True
        
        except (ValueError, TypeError, IndexError):
            continue


def go(n, tb, tn):
    if not isinstance(n, int) and (n != 9 or n != 13 or n!= 19):
        raise ValueError('go: argumentos invalidos')
    if not isinstance(tb, tuple) or not isinstance(tn, tuple):
        raise ValueError('go: argumentos invalidos')
    if len(tb) > 0 and not all(eh_intersecao(intersecao) for intersecao in tb):
        raise ValueError('go: argumentos invalidos')

    if len(tn) > 0 and not all(eh_intersecao(intersecao) for intersecao in tn):
        raise ValueError('go: argumentos invalidos')
    
    for intersecao in tb:
        if (intersecao[1] > n or 65 <= ord(intersecao[0]) <= n):
            raise ValueError('go: argumentos invalidos')
    for intersecao in tb:
        if (intersecao[1] > n or 65 <= ord(intersecao[0]) <= n):
            raise ValueError('go: argumentos invalidos')
    if len(set(tb)) != len(tb) or len(set(tn)) != len(tn):
        raise ValueError('go: argumentos invalidos')


    #VERIFICAR AINDA
    g = cria_goban(n, tb, tn)
    passa_vez = 0

    while True:
        num_pontos_branco, num_pontos_preto = calcula_pontos(g)
        copia_g = cria_copia_goban(g)
        print(f'Branco (O) tem {num_pontos_branco} pontos')
        print(f'Preto (X) tem {num_pontos_preto} pontos')
        print(goban_para_str(g))
        turno_preto = turno_jogador(g, cria_pedra_preta(), copia_g)
        if not turno_preto:
            passa_vez += 1
        else:
            passa_vez = 0

        if passa_vez == 2:
            break

        num_pontos_branco, num_pontos_preto = calcula_pontos(g)
        copia_g = cria_copia_goban(g)
        print(f'Branco (O) tem {num_pontos_branco} pontos')
        print(f'Preto (X) tem {num_pontos_preto} pontos')
        print(goban_para_str(g))
        turno_branco = turno_jogador(g, cria_pedra_branca(), copia_g)
        if not turno_branco:
            passa_vez += 1
        else:
            passa_vez = 0

        if passa_vez == 2:
            break

    num_pontos_branco, num_pontos_preto = calcula_pontos(g)
    print(f'Branco (O) tem {num_pontos_branco} pontos')
    print(f'Preto (X) tem {num_pontos_preto} pontos')
    print(goban_para_str(g))
    return num_pontos_branco > num_pontos_preto