# Angles-n-Vectors

> Trabalho de Extensão de **Álgebra Linear e Geometria Analítica**: Bacharelado em Sistemas de Informação, **UDESC CEPLAN** (2026/2)

Calculadora de geometria analítica 3D em Python que **calcula ângulos usando vetores** entre retas e planos no espaço. Ela também mostra a posição relativa entre eles e desenha **gráficos 3D interativos** de cada situação.

---

## 👤 Autor

**Tiago Cordeiro** ([@tgzN](https://github.com/tgzN))

---

## ✨ Funcionalidades

### Ângulos
| Opção | Cálculo | Fórmula |
|:---:|---|---|
| 1 | Ângulo entre duas retas | $\cos\theta = \dfrac{\lvert \vec{v}_1 \cdot \vec{v}_2 \rvert}{\lVert \vec{v}_1 \rVert \, \lVert \vec{v}_2 \rVert}$ |
| 2 | Ângulo entre reta e plano | $\sin\theta = \dfrac{\lvert \vec{v} \cdot \vec{n} \rvert}{\lVert \vec{v} \rVert \, \lVert \vec{n} \rVert}$ |
| 3 | Ângulo entre dois planos | $\cos\theta = \dfrac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lVert \vec{n}_1 \rVert \, \lVert \vec{n}_2 \rVert}$ |

Além do ângulo final (sempre entre **0° e 90°**), o programa mostra o passo a passo: os vetores usados, o produto escalar, as normas e o valor do cosseno ou seno. Ele também identifica os casos especiais:

- retas **paralelas/coincidentes** ou **ortogonais**;
- reta **paralela**, **contida** ou **perpendicular** ao plano;
- planos **paralelos**, **coincidentes** ou **perpendiculares**.

### Gráficos e posição relativa
| Opção | Gráfico | O que é calculado |
|:---:|---|---|
| 4 | Duas retas | Coincidentes, paralelas, **reversas** (produto misto ≠ 0) ou **concorrentes**, com o ponto de interseção |
| 5 | Dois planos | Coincidentes, paralelos ou **secantes**, com a reta de interseção (ponto + direção) |
| 6 | Reta e plano | Contida, paralela ou **secante**, com o ponto de interseção |

Os gráficos usam escala igual nos eixos, marcam o ponto $P$ e o vetor diretor de cada reta e destacam as interseções.

### Outros
| Opção | Ação |
|:---:|---|
| 7 | Alterar os dados de uma reta (R1 ou R2) |
| 8 | Alterar os dados de um plano (P1 ou P2) |
| 0 | Sair |

---

## 📐 Representações utilizadas

- **Reta:** forma vetorial $\;X = P + t\,\vec{v}$, onde $P$ é um ponto da reta e $\vec{v}$ é o vetor diretor (não nulo).
- **Plano:** equação geral $\;Ax + By + Cz + D = 0$, onde $\vec{n} = (A, B, C)$ é o vetor normal (não nulo).

### Como as posições relativas são obtidas

- **Retas:** com $\vec{w} = P_2 - P_1$ e $\vec{n} = \vec{v}_1 \times \vec{v}_2$:
  - $\vec{n} = \vec{0}$: direções paralelas. Se também $\vec{w} \times \vec{v}_1 = \vec{0}$, as retas são coincidentes; senão, paralelas.
  - $\vec{w} \cdot \vec{n} \neq 0$ (produto misto): **reversas**.
  - Caso contrário, **concorrentes**, com $t = \dfrac{(\vec{w} \times \vec{v}_2) \cdot \vec{n}}{\lVert \vec{n} \rVert^2}$.
- **Reta × plano:** substituindo $P + t\vec{v}$ na equação do plano, $t = -\dfrac{\vec{n} \cdot P + D}{\vec{n} \cdot \vec{v}}$.
- **Planos:** a direção da reta de interseção é $\vec{n}_1 \times \vec{n}_2$. Um ponto dela sai do sistema formado pelas duas equações dos planos mais a condição $\vec{d} \cdot X = 0$.

---

## 🛠️ Tecnologias

- [Python 3](https://www.python.org/)
- [NumPy](https://numpy.org/doc/stable/): operações vetoriais (produto escalar, vetorial, normas, sistemas lineares)
- [Matplotlib](https://matplotlib.org/stable/): gráficos 3D

---

## 🚀 Como executar

### Localmente

```bash
# clonar o repositório
git clone https://github.com/<usuario>/Angles-n-Vectors.git
cd Angles-n-Vectors

# instalar as dependências
pip install numpy matplotlib

# executar
python main.py
```

### No Google Colab

1. Crie um novo notebook.
2. Cole o código do arquivo em uma célula.
3. Execute a célula. NumPy e Matplotlib já vêm instalados.

> O programa espera 1 segundo depois de mostrar cada gráfico, porque no Colab o campo de `input` às vezes sumia quando aparecia logo após a imagem.

---

## 🧭 Uso

Ao iniciar, o programa pede os dados de **duas retas** (R1 e R2) e **dois planos** (P1 e P2). Depois disso o menu fica disponível:

```
=============================================
       CALCULADORA DE GEOMETRIA 3D
       ANGULOS UTILIZANDO VETORES
          UDESC - CEPLAN - 2026
=============================================

CADASTRO DAS RETAS

----- Reta R1 -----
Ponto da reta:
x: 0
y: 0
z: 0
Vetor diretor:
x: 1
y: 0
z: 0
...
```

### Exemplo: ângulo entre planos

Planos $P_1: x = 0$ e $P_2: x + y = 0$:

```
ANGULO ENTRE OS PLANOS P1 E P2
Vetor normal n1: [1. 0. 0.]
Vetor normal n2: [1. 1. 0.]
n1 . n2 = 1.0000
|n1| = 1.0000   |n2| = 1.4142
cos(theta) = |n1 . n2| / (|n1| . |n2|) = 0.7071
theta = 45.00 graus
```

### Validações de entrada

- Só aceita números finitos (`inf` e `nan` são recusados).
- O vetor diretor de uma reta não pode ser nulo.
- Os coeficientes $A$, $B$ e $C$ de um plano não podem ser todos zero.

---

## 📂 Estrutura do código

| Seção | Funções |
|---|---|
| Leitura dos dados | `ler_numero`, `ler_ponto`, `criar_reta`, `criar_plano`, `escolher_reta`, `escolher_plano` |
| Auxiliares | `ponto_no_plano`, `angulo` |
| Ângulos | `angulo_retas`, `angulo_reta_plano`, `angulo_planos` |
| Gráficos | `novo_grafico`, `ajustar_eixos`, `desenhar_reta`, `desenhar_plano`, `grafico_retas`, `grafico_planos`, `grafico_reta_plano` |
| Posição relativa | `mostrar_retas`, `mostrar_planos`, `mostrar_reta_plano` |
| Menu | `menu` |

---

## 🎓 Contexto acadêmico

Projeto feito como **Trabalho de Extensão** da disciplina de Álgebra Linear e Geometria Analítica do curso de **Bacharelado em Sistemas de Informação** da **Universidade do Estado de Santa Catarina (UDESC), Centro de Educação Superior do Alto Vale do Itajaí (CEPLAN)**, no semestre 2026/2.
