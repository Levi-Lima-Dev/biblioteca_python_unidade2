# ==============================================================================
# 1. INSTALAÇÃO E IMPORTAÇÃO DE BIBLIOTECAS
# ==============================================================================

# Passo 4: Instalação da biblioteca Matplotlib (necessário no Google Colab ou ambiente virtual)
!pip install matplotlib

# Importação das bibliotecas necessárias
import matplotlib.pyplot as plt # Usada para gerar o gráfico
import collections              # Usada para contagem rápida de gêneros

# ==============================================================================
# 2. DEFINIÇÃO DA CLASSE LIVRO
# Passo 1: Definir a estrutura básica do livro
# ==============================================================================

class Livro:
    """
    Define a estrutura (atributos) de um livro.
    """
    def __init__(self, titulo, autor, genero, quantidade):
        # O método __init__ é chamado ao criar um novo objeto Livro
        self.titulo = titulo.title() # .title() para padronizar o título
        self.autor = autor
        self.genero = genero.capitalize() # .capitalize() para padronizar o gênero
        self.quantidade = int(quantidade)

    def __str__(self):
        """
        Método mágico para retornar uma representação amigável do objeto.
        """
        return f"Título: {self.titulo} | Autor: {self.autor} | Gênero: {self.genero} | Qtd: {self.quantidade}"

# Passo 2: Inicializar a lista vazia para armazenar os livros
lista_de_livros = []

# ==============================================================================
# 3. FUNÇÕES PARA GERENCIAMENTO DE LIVROS
# Passo 3: Implementar funções
# ==============================================================================

def cadastrar_livro(lista):
    """
    Função para cadastrar um novo livro na lista.
    """
    print("\n--- CADASTRO DE NOVO LIVRO ---")
    titulo = input("Título do Livro: ")
    autor = input("Autor: ")
    genero = input("Gênero: ")
    try:
        quantidade = input("Quantidade em estoque: ")
        # Cria uma nova instância (objeto) da classe Livro
        novo_livro = Livro(titulo, autor, genero, quantidade)
        lista.append(novo_livro)
        print(f"\nLivro '{novo_livro.titulo}' cadastrado com sucesso!")
    except ValueError:
        print("\n Quantidade deve ser um número inteiro.")


def listar_livros(lista):
    """
    Função para listar todos os livros cadastrados.
    """
    print("\n--- LIVROS DISPONÍVEIS NA BIBLIOTECA ---")
    if not lista:
        print("Nenhum livro cadastrado.")
        return

    # Itera sobre a lista e chama o método __str__ de cada objeto Livro
    for i, livro in enumerate(lista):
        print(f"[{i+1}] {livro}")


def buscar_livro_por_titulo(lista):
    """
    Função para buscar livros que contenham o título inserido.
    """
    print("\n--- BUSCA DE LIVROS ---")
    termo_busca = input("Digite o título ou parte do título para buscar: ").strip().title()
    encontrados = []
    
    # Itera e verifica se o termo de busca está no título do livro
    for livro in lista:
        if termo_busca in livro.titulo:
            encontrados.append(livro)
            
    if encontrados:
        print(f"\n {len(encontrados)} livro(s) encontrado(s):")
        for livro in encontrados:
             print(f"- {livro.titulo}, Autor: {livro.autor}, Qtd: {livro.quantidade}")
    else:
        print(f"\n Nenhum livro encontrado com o título '{termo_busca}'.")

# ==============================================================================
# 4. GERAÇÃO DE GRÁFICO (MATPLOTLIB)
# Passo 4: Utilizar a biblioteca Matplotlib
# ==============================================================================

def gerar_grafico_por_genero(lista):
    """
    Gera um gráfico de barras simples mostrando a quantidade total de livros por gênero.
    """
    if not lista:
        print("\nNão há dados para gerar o gráfico.")
        return

    # 1. Coleta e soma das quantidades por gênero
    contagem_generos = collections.defaultdict(int)
    for livro in lista:
        # Soma a quantidade disponível de cada livro dentro do seu gênero
        contagem_generos[livro.genero] += livro.quantidade
        
    # Prepara os dados para o Matplotlib
    generos = list(contagem_generos.keys())
    quantidades = list(contagem_generos.values())
    
    # 2. Geração do Gráfico
    plt.figure(figsize=(10, 6))
    plt.bar(generos, quantidades, color='skyblue')
    plt.xlabel('Gênero')
    plt.ylabel('Quantidade Total de Livros')
    plt.title('Distribuição de Livros por Gênero na Biblioteca')
    
    # Adiciona rótulos de quantidade nas barras
    for i, v in enumerate(quantidades):
        plt.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
        
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()