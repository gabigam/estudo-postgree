import os

import pandas as pd
import matplotlib.pyplot as plt

from sqlalchemy import create_engine


DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


# cria a pasta para salvar os gráficos
os.makedirs("graficos", exist_ok=True)


# ============================================================
# 1. FILMES MAIS ALUGADOS
# ============================================================

consulta_filmes = """
SELECT
    f.title,
    COUNT(r.rental_id) AS total_alugados
FROM film f
JOIN inventory i
    ON f.film_id = i.film_id
JOIN rental r
    ON i.inventory_id = r.inventory_id
GROUP BY f.title
ORDER BY total_alugados DESC
LIMIT 10;
"""

df_filmes = pd.read_sql(consulta_filmes, engine)

print("\n=== FILMES MAIS ALUGADOS ===")
print(df_filmes)


plt.figure(figsize=(10, 5))

df_filmes = df_filmes.sort_values("total_alugados")

plt.barh(
    df_filmes["title"],
    df_filmes["total_alugados"]
)

for i, valor in enumerate(df_filmes["total_alugados"]):
    plt.text(valor, i, str(valor), va="center")

plt.title("Top 10 filmes mais alugados")
plt.xlabel("Quantidade de aluguéis")
plt.ylabel("Filme")

plt.tight_layout()

plt.savefig(
    "graficos/filmes_mais_alugados.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 2. CLIENTES QUE MAIS GASTARAM
# ============================================================

consulta_clientes = """
SELECT
    c.first_name || ' ' || c.last_name AS cliente,
    SUM(p.amount) AS total_gasto
FROM customer c
JOIN payment p
    ON c.customer_id = p.customer_id
GROUP BY c.first_name, c.last_name
ORDER BY total_gasto DESC
LIMIT 10;
"""

df_clientes = pd.read_sql(consulta_clientes, engine)

print("\n=== CLIENTES QUE MAIS GASTARAM ===")
print(df_clientes)


plt.figure(figsize=(10, 5))

df_clientes = df_clientes.sort_values("total_gasto")

plt.barh(
    df_clientes["cliente"],
    df_clientes["total_gasto"]
)

for i, valor in enumerate(df_clientes["total_gasto"]):
    plt.text(
        valor,
        i,
        f"R$ {valor:.2f}",
        va="center"
    )

plt.title("Top 10 clientes que mais gastaram")
plt.xlabel("Total gasto (R$)")
plt.ylabel("Cliente")

plt.tight_layout()

plt.savefig(
    "graficos/gastos_por_cliente.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 3. REGIÕES COM MAIS ALUGUÉIS
# ============================================================

consulta_regioes = """
SELECT
    co.country AS regiao,
    COUNT(r.rental_id) AS total_alugueis
FROM rental r
JOIN customer c
    ON r.customer_id = c.customer_id
JOIN address a
    ON c.address_id = a.address_id
JOIN city ci
    ON a.city_id = ci.city_id
JOIN country co
    ON ci.country_id = co.country_id
GROUP BY co.country
ORDER BY total_alugueis DESC
LIMIT 10;
"""

df_regioes = pd.read_sql(consulta_regioes, engine)

print("\n=== REGIÕES COM MAIS ALUGUÉIS ===")
print(df_regioes)


plt.figure(figsize=(10, 5))

df_regioes = df_regioes.sort_values("total_alugueis")

plt.barh(
    df_regioes["regiao"],
    df_regioes["total_alugueis"]
)

for i, valor in enumerate(df_regioes["total_alugueis"]):
    plt.text(valor, i, str(valor), va="center")

plt.title("Top 10 regiões com mais aluguéis")
plt.xlabel("Quantidade de aluguéis")
plt.ylabel("Região")

plt.tight_layout()

plt.savefig(
    "graficos/alugueis_por_regiao.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 4. ALUGUÉIS POR CATEGORIA
# ============================================================

consulta_categorias = """
SELECT
    ca.name AS categoria,
    COUNT(r.rental_id) AS total_alugueis
FROM category ca
JOIN film_category fc
    ON ca.category_id = fc.category_id
JOIN film f
    ON fc.film_id = f.film_id
JOIN inventory i
    ON f.film_id = i.film_id
JOIN rental r
    ON i.inventory_id = r.inventory_id
GROUP BY ca.name
ORDER BY total_alugueis DESC;
"""

df_categorias = pd.read_sql(consulta_categorias, engine)

print("\n=== ALUGUÉIS POR CATEGORIA ===")
print(df_categorias)


plt.figure(figsize=(10, 5))

df_categorias = df_categorias.sort_values("total_alugueis")

plt.barh(
    df_categorias["categoria"],
    df_categorias["total_alugueis"]
)

for i, valor in enumerate(df_categorias["total_alugueis"]):
    plt.text(valor, i, str(valor), va="center")

plt.title("Quantidade de aluguéis por categoria")
plt.xlabel("Quantidade de aluguéis")
plt.ylabel("Categoria")

plt.tight_layout()

plt.savefig(
    "graficos/alugueis_por_categoria.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 5. QUESTÃO 1 DO DESAFIO ORIGINAL
# ============================================================

consulta_noturno = """
SELECT
    f.title AS titulo,
    f.rental_duration AS tempo_aluguel,
    TO_CHAR(r.rental_date, 'Day') AS dia_semana
FROM film f
JOIN inventory i
    ON f.film_id = i.film_id
JOIN rental r
    ON i.inventory_id = r.inventory_id
WHERE f.length >= 120
AND EXTRACT(HOUR FROM r.rental_date) BETWEEN 18 AND 23
ORDER BY r.rental_date;
"""

df_noturno = pd.read_sql(consulta_noturno, engine)

print("\n=== FILMES LONGOS ALUGADOS À NOITE ===")
print(df_noturno)


# ============================================================
# 6. CIFRA DE CÉSAR
# ============================================================

def decodificar(texto, deslocamento):

    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    resultado = ""

    for letra in texto:

        posicao = alfabeto.index(letra)

        nova_posicao = (posicao - deslocamento) % 26

        resultado += alfabeto[nova_posicao]

    return resultado


texto = "LIPPSASVPH"
deslocamento = 4

resultado = decodificar(texto, deslocamento)

print("\n=== CIFRA DE CÉSAR ===")
print("Texto codificado:", texto)
print("Deslocamento:", deslocamento)
print("Texto decodificado:", resultado)