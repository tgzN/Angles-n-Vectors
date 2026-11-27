import time
import numpy as np
import matplotlib.pyplot as plt

# CALCULADORA DE GEOMETRIA ANALITICA 3D
# BSI - 2026/2 - UDESC CEPLAN
#
# Ângulos utilizando de vetores
# Integrantes: Bruno, Guilherme, Léo, Leandro, Tiago e Yuri
#
# Bibliotecas:
# NumPy: https://numpy.org/doc/stable/
# Matplotlib: https://matplotlib.org/stable/
#
# Representacoes:
# Reta: P + t.V
# Plano: Ax + By + Cz + D = 0


# ---------------- leitura dos dados ----------------

def ler_numero(msg):
    while True:
        try:
            valor = float(input(msg))
            if np.isfinite(valor):
                return valor
            print("Digite um numero valido.")
        except ValueError:
            print("Digite um numero valido.")


def ler_ponto(msg):
    print(msg)
    x = ler_numero("x: ")
    y = ler_numero("y: ")
    z = ler_numero("z: ")
    return np.array([x, y, z])


def criar_reta(nome):
    print(f"\n----- Reta {nome} -----")
    p = ler_ponto("Ponto da reta:")
    v = ler_ponto("Vetor diretor:")

    while np.linalg.norm(v) == 0:
        print("O vetor diretor nao pode ser nulo.")
        v = ler_ponto("Vetor diretor:")

    return p, v


def criar_plano(nome):
    print(f"\n----- Plano {nome} -----")
    print("Ax + By + Cz + D = 0")

    while True:
        a = ler_numero("A: ")
        b = ler_numero("B: ")
        c = ler_numero("C: ")
        if a != 0 or b != 0 or c != 0:
            break
        print("A, B e C nao podem ser todos zero.")

    d = ler_numero("D: ")

    return np.array([a, b, c]), d


def escolher_reta(r1, r2):
    print("\n1 - Reta R1")
    print("2 - Reta R2")
    op = input("Escolha a reta: ").strip()
    if op == "1":
        return r1
    if op == "2":
        return r2
    return None


def escolher_plano(p1, p2):
    print("\n1 - Plano P1")
    print("2 - Plano P2")
    op = input("Escolha o plano: ").strip()
    if op == "1":
        return p1
    if op == "2":
        return p2
    return None


# ---------------- funcoes auxiliares ----------------

def ponto_no_plano(plano):
    # ponto do plano mais perto da origem
    n, d = plano
    return -d * n / np.dot(n, n)


def angulo(u, v):
    # angulo entre dois vetores usando o produto escalar
    # o modulo deixa o resultado sempre entre 0 e 90 graus
    cos = abs(np.dot(u, v)) / (np.linalg.norm(u) * np.linalg.norm(v))
    cos = min(cos, 1)  # o arredondamento pode passar um pouco de 1
    return np.degrees(np.arccos(cos))


# ---------------- angulos ----------------

def angulo_retas(r1, r2):
    v1 = r1[1]
    v2 = r2[1]

    # cos(theta) = |V1 . V2| / (|V1| . |V2|)
    produto = np.dot(v1, v2)
    norma1 = np.linalg.norm(v1)
    norma2 = np.linalg.norm(v2)
    cos = min(abs(produto) / (norma1 * norma2), 1)
    theta = np.degrees(np.arccos(cos))

    print("\nANGULO ENTRE AS RETAS R1 E R2")
    print("Vetor diretor V1:", v1)
    print("Vetor diretor V2:", v2)
    print(f"V1 . V2 = {produto:.4f}")
    print(f"|V1| = {norma1:.4f}   |V2| = {norma2:.4f}")
    print(f"cos(theta) = |V1 . V2| / (|V1| . |V2|) = {cos:.4f}")
    print(f"theta = {theta:.2f} graus")

    # V1 x V2 = 0 -> mesma direcao / V1 . V2 = 0 -> perpendiculares
    if np.allclose(np.cross(v1, v2), 0):
        print("Os vetores sao paralelos: retas paralelas ou coincidentes.")
    elif np.isclose(produto, 0):
        print("V1 . V2 = 0: as retas sao ortogonais (90 graus).")


def angulo_reta_plano(reta, plano):
    p, v = reta
    n, d = plano

    # a normal e perpendicular ao plano, entao o angulo entre V e n
    # e o complemento do angulo que queremos. por isso usa o seno:
    # sen(theta) = |V . n| / (|V| . |n|)
    produto = np.dot(v, n)
    norma_v = np.linalg.norm(v)
    norma_n = np.linalg.norm(n)
    sen = min(abs(produto) / (norma_v * norma_n), 1)
    theta = np.degrees(np.arcsin(sen))

    print("\nANGULO ENTRE RETA E PLANO")
    print("Vetor diretor V:", v)
    print("Vetor normal n: ", n)
    print(f"V . n = {produto:.4f}")
    print(f"|V| = {norma_v:.4f}   |n| = {norma_n:.4f}")
    print(f"sen(theta) = |V . n| / (|V| . |n|) = {sen:.4f}")
    print(f"theta = {theta:.2f} graus")

    if np.isclose(produto, 0):
        # V perpendicular a normal: a reta nao corta o plano
        if np.isclose(np.dot(n, p) + d, 0):
            print("V . n = 0 e P esta no plano: a reta esta contida no plano.")
        else:
            print("V . n = 0: a reta e paralela ao plano.")
    elif np.allclose(np.cross(v, n), 0):
        print("V e paralelo a n: a reta e perpendicular ao plano (90 graus).")


def angulo_planos(p1, p2):
    n1, d1 = p1
    n2, d2 = p2

    # cos(theta) = |n1 . n2| / (|n1| . |n2|)
    produto = np.dot(n1, n2)
    norma1 = np.linalg.norm(n1)
    norma2 = np.linalg.norm(n2)
    cos = min(abs(produto) / (norma1 * norma2), 1)
    theta = np.degrees(np.arccos(cos))

    print("\nANGULO ENTRE OS PLANOS P1 E P2")
    print("Vetor normal n1:", n1)
    print("Vetor normal n2:", n2)
    print(f"n1 . n2 = {produto:.4f}")
    print(f"|n1| = {norma1:.4f}   |n2| = {norma2:.4f}")
    print(f"cos(theta) = |n1 . n2| / (|n1| . |n2|) = {cos:.4f}")
    print(f"theta = {theta:.2f} graus")

    if np.allclose(np.cross(n1, n2), 0):
        # normais paralelas: testa se um ponto de P1 tambem esta em P2
        if np.isclose(np.dot(n2, ponto_no_plano(p1)) + d2, 0):
            print("Normais paralelas: os planos sao coincidentes.")
        else:
            print("Normais paralelas: os planos sao paralelos.")
    elif np.isclose(produto, 0):
        print("n1 . n2 = 0: os planos sao perpendiculares (90 graus).")


# ---------------- graficos ----------------

def novo_grafico(titulo):
    fig = plt.figure(figsize=(9, 8))
    ax = fig.add_subplot(projection="3d")
    ax.set_title(titulo)
    ax.set_xlabel("Eixo X")
    ax.set_ylabel("Eixo Y")
    ax.set_zlabel("Eixo Z")
    return ax


def ajustar_eixos(ax, xs, ys, zs, escala_z=1):
    # deixa os 3 eixos na mesma escala (o Z pode ficar maior)
    xs = np.array(xs)
    ys = np.array(ys)
    zs = np.array(zs)

    meio_x = (xs.max() + xs.min()) / 2
    meio_y = (ys.max() + ys.min()) / 2
    meio_z = (zs.max() + zs.min()) / 2

    r = max(xs.max() - xs.min(), ys.max() - ys.min(), zs.max() - zs.min()) / 2 + 1
    r = max(r, 3)

    ax.set_xlim(meio_x - r, meio_x + r)
    ax.set_ylim(meio_y - r, meio_y + r)
    ax.set_zlim(meio_z - r * escala_z, meio_z + r * escala_z)
    ax.set_box_aspect([1, 1, escala_z])


def desenhar_reta(ax, reta, centro, tam, cor, nome, xs, ys, zs):
    p, v = reta
    u = v / np.linalg.norm(v)  # vetor unitario

    # a reta e desenhada em duas partes, antes e depois do centro.
    # assim, quando o centro e a intersecao, da pra ver ela atravessando o plano
    t1 = np.linspace(-tam, 0, 30)
    t2 = np.linspace(0, tam, 30)

    ax.plot(centro[0] + t1 * u[0], centro[1] + t1 * u[1], centro[2] + t1 * u[2],
            color=cor, linewidth=2, label=nome)
    ax.plot(centro[0] + t2 * u[0], centro[1] + t2 * u[1], centro[2] + t2 * u[2],
            color=cor, linewidth=2)

    # ponto P e vetor diretor
    ax.scatter(p[0], p[1], p[2], color=cor, s=40)
    ax.quiver(p[0], p[1], p[2], u[0], u[1], u[2], length=1.5, color=cor)

    xs.extend([centro[0] - tam * u[0], centro[0] + tam * u[0], p[0]])
    ys.extend([centro[1] - tam * u[1], centro[1] + tam * u[1], p[1]])
    zs.extend([centro[2] - tam * u[2], centro[2] + tam * u[2], p[2]])


def desenhar_plano(ax, plano, centro, tam, cor, nome, xs, ys, zs):
    n, d = plano
    a, b, c = n

    valores = np.linspace(-tam, tam, 15)
    m1, m2 = np.meshgrid(valores, valores)

    # isola a variavel que tem o maior coeficiente
    # (evita divisao por zero e o plano nao fica muito esticado)
    if abs(c) >= abs(a) and abs(c) >= abs(b):
        x = centro[0] + m1
        y = centro[1] + m2
        z = (-d - a * x - b * y) / c
    elif abs(b) >= abs(a):
        x = centro[0] + m1
        z = centro[2] + m2
        y = (-d - a * x - c * z) / b
    else:
        y = centro[1] + m1
        z = centro[2] + m2
        x = (-d - b * y - c * z) / a

    ax.plot_surface(x, y, z, color=cor, alpha=0.35)
    ax.text(x[0, 0], y[0, 0], z[0, 0], nome, color=cor)

    xs.extend(x.flatten())
    ys.extend(y.flatten())
    zs.extend(z.flatten())


def mostrar_grafico():
    plt.show()
    plt.close("all")
    # no Google Colab o campo do input sumia quando aparecia logo depois
    # do grafico. esperar um pouco deixa o grafico terminar de carregar
    time.sleep(1)


def grafico_retas(r1, r2, intersecao=None):
    theta = angulo(r1[1], r2[1])
    ax = novo_grafico(f"Retas R1 e R2 - angulo de {theta:.2f} graus")
    xs, ys, zs = [], [], []

    desenhar_reta(ax, r1, r1[0], 5, "blue", "Reta R1", xs, ys, zs)
    desenhar_reta(ax, r2, r2[0], 5, "red", "Reta R2", xs, ys, zs)

    if intersecao is not None:
        ax.scatter(intersecao[0], intersecao[1], intersecao[2],
                   color="green", s=100, marker="X", label="Intersecao")

    ajustar_eixos(ax, xs, ys, zs)
    ax.legend()
    mostrar_grafico()


def grafico_planos(p1, p2, reta=None):
    theta = angulo(p1[0], p2[0])
    ax = novo_grafico(f"Planos P1 e P2 - angulo de {theta:.2f} graus")
    xs, ys, zs = [], [], []

    if reta is None:
        desenhar_plano(ax, p1, ponto_no_plano(p1), 4, "blue", "Plano P1", xs, ys, zs)
        desenhar_plano(ax, p2, ponto_no_plano(p2), 4, "red", "Plano P2", xs, ys, zs)
    else:
        # se tiver intersecao, os dois planos ficam em volta da reta
        ponto, direcao = reta
        desenhar_plano(ax, p1, ponto, 4, "blue", "Plano P1", xs, ys, zs)
        desenhar_plano(ax, p2, ponto, 4, "red", "Plano P2", xs, ys, zs)

        t = np.linspace(-5, 5, 50)
        x = ponto[0] + t * direcao[0]
        y = ponto[1] + t * direcao[1]
        z = ponto[2] + t * direcao[2]
        ax.plot(x, y, z, color="green", linewidth=3, label="Reta de intersecao")
        xs.extend(x)
        ys.extend(y)
        zs.extend(z)
        ax.legend()

    ajustar_eixos(ax, xs, ys, zs)
    mostrar_grafico()


def grafico_reta_plano(reta, plano, intersecao=None):
    # angulo entre reta e plano = 90 - angulo entre V e a normal
    theta = 90 - angulo(reta[1], plano[0])
    ax = novo_grafico(f"Reta e plano - angulo de {theta:.2f} graus")
    xs, ys, zs = [], [], []
    p = reta[0]

    if intersecao is not None:
        # centraliza tudo na intersecao e deixa a reta grande o
        # suficiente pra passar pelo plano e chegar no ponto P
        tam = max(6, np.linalg.norm(p - intersecao) + 2)

        desenhar_plano(ax, plano, intersecao, tam * 0.8, "orange", "Plano", xs, ys, zs)
        desenhar_reta(ax, reta, intersecao, tam, "blue", "Reta", xs, ys, zs)

        ax.scatter(intersecao[0], intersecao[1], intersecao[2], color="green",
                   s=120, marker="X", depthshade=False, label="Ponto de intersecao")
    else:
        desenhar_plano(ax, plano, p, 5, "orange", "Plano", xs, ys, zs)
        desenhar_reta(ax, reta, p, 6, "blue", "Reta", xs, ys, zs)

    # eixo Z 50% maior
    ajustar_eixos(ax, xs, ys, zs, escala_z=1.5)
    ax.legend()
    mostrar_grafico()


# ---------------- posicao relativa + grafico ----------------

def mostrar_retas(r1, r2):
    p1, v1 = r1
    p2, v2 = r2
    w = p2 - p1
    n = np.cross(v1, v2)

    # vetores diretores paralelos
    if np.allclose(n, 0):
        if np.allclose(np.cross(w, v1), 0):
            print("\nAs retas sao coincidentes.")
        else:
            print("\nAs retas sao paralelas.")
        grafico_retas(r1, r2)
        return

    # produto misto diferente de zero: as retas nao estao no mesmo plano
    if not np.isclose(np.dot(w, n), 0):
        print("\nAs retas sao reversas (nao se encontram).")
        grafico_retas(r1, r2)
        return

    # concorrentes: p1 + t.v1 = p2 + s.v2
    # fazendo o produto vetorial dos dois lados com v2 sobra so o t
    t = np.dot(np.cross(w, v2), n) / np.dot(n, n)
    ponto = p1 + t * v1

    print("\nAs retas sao concorrentes.")
    print("Ponto de intersecao:", np.round(ponto, 3))
    grafico_retas(r1, r2, ponto)


def mostrar_planos(p1, p2):
    n1, d1 = p1
    n2, d2 = p2
    direcao = np.cross(n1, n2)

    # normais paralelas
    if np.allclose(direcao, 0):
        if np.isclose(np.dot(n2, ponto_no_plano(p1)) + d2, 0):
            print("\nOs planos sao coincidentes.")
        else:
            print("\nOs planos sao paralelos.")
        grafico_planos(p1, p2)
        return

    direcao = direcao / np.linalg.norm(direcao)

    # para achar um ponto da reta usa as duas equacoes dos planos
    # e uma terceira (direcao . X = 0) para o sistema ter solucao unica
    A = np.array([n1, n2, direcao])
    B = np.array([-d1, -d2, 0])
    ponto = np.linalg.solve(A, B)

    print("\nOs planos sao secantes (se cortam em uma reta).")
    print("Ponto da reta:", np.round(ponto, 3))
    print("Direcao:", np.round(direcao, 3))
    grafico_planos(p1, p2, (ponto, direcao))


def mostrar_reta_plano(reta, plano):
    p, v = reta
    n, d = plano

    # substituindo P + t.V na equacao do plano:
    # n.(P + t.V) + D = 0  ->  t = -(n.P + D) / (n.V)
    cima = np.dot(n, p) + d
    baixo = np.dot(n, v)

    ponto = None

    if np.isclose(baixo, 0):
        if np.isclose(cima, 0):
            print("\nA reta esta contida no plano.")
        else:
            print("\nA reta e paralela ao plano.")
    else:
        t = -cima / baixo
        ponto = p + t * v
        print("\nA reta corta o plano.")
        print("Ponto de intersecao:", np.round(ponto, 3))

    grafico_reta_plano(reta, plano, ponto)


# ---------------- menu ----------------

def menu():
    print("=" * 45)
    print("       CALCULADORA DE GEOMETRIA 3D")
    print("       ANGULOS UTILIZANDO VETORES")
    print("          UDESC - CEPLAN - 2026")
    print("=" * 45)

    print("\nCADASTRO DAS RETAS")
    r1 = criar_reta("R1")
    r2 = criar_reta("R2")

    print("\nCADASTRO DOS PLANOS")
    p1 = criar_plano("P1")
    p2 = criar_plano("P2")

    while True:
        print("\n" + "=" * 45)
        print("                 MENU")
        print("=" * 45)
        print("\n--- ANGULOS ---")
        print("1 - Angulo entre as duas retas")
        print("2 - Angulo entre reta e plano")
        print("3 - Angulo entre os dois planos")
        print("\n--- GRAFICOS ---")
        print("4 - Grafico das duas retas")
        print("5 - Grafico dos dois planos")
        print("6 - Grafico de reta e plano")
        print("\n--- OUTROS ---")
        print("7 - Alterar dados das retas")
        print("8 - Alterar dados dos planos")
        print("0 - Sair")

        opcao = input("\nEscolha uma opcao: ").strip()

        if opcao == "1":
            angulo_retas(r1, r2)

        elif opcao == "2":
            reta = escolher_reta(r1, r2)
            plano = escolher_plano(p1, p2)
            if reta is None or plano is None:
                print("Opcao invalida!")
            else:
                angulo_reta_plano(reta, plano)

        elif opcao == "3":
            angulo_planos(p1, p2)

        elif opcao == "4":
            mostrar_retas(r1, r2)

        elif opcao == "5":
            mostrar_planos(p1, p2)

        elif opcao == "6":
            reta = escolher_reta(r1, r2)
            plano = escolher_plano(p1, p2)
            if reta is None or plano is None:
                print("Opcao invalida!")
            else:
                mostrar_reta_plano(reta, plano)

        elif opcao == "7":
            print("\n1 - R1")
            print("2 - R2")
            op = input("Qual reta deseja alterar? ").strip()
            if op == "1":
                r1 = criar_reta("R1")
            elif op == "2":
                r2 = criar_reta("R2")
            else:
                print("Opcao invalida!")

        elif opcao == "8":
            print("\n1 - P1")
            print("2 - P2")
            op = input("Qual plano deseja alterar? ").strip()
            if op == "1":
                p1 = criar_plano("P1")
            elif op == "2":
                p2 = criar_plano("P2")
            else:
                print("Opcao invalida!")

        elif opcao == "0":
            print("\nEncerrando a calculadora...")
            break

        else:
            print("\nOpcao invalida! Tente novamente.")


if __name__ == "__main__":
    menu()
