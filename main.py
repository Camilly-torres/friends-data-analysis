import sqlite3

import pandas as pd
import matplotlib.pyplot as plt

"""
Friends Data Analysis

Projeto para análise dos diálogos da série Friends utilizando
Python, SQLite, Pandas e Matplotlib.
"""

DATABASE = "friends.db"

con = sqlite3.connect(DATABASE)

df = pd.read_sql_query(
    "SELECT * FROM FRIENDS",
    con   
)


def mostrar_total_falas(df):
    total_falas = df.shape[0]
    print("=" * 50)
    print(f"Total de falas registradas: {total_falas}")
    print("=" * 50)
    
mostrar_total_falas(df)

def mostrar_top_personagens(df):
    contagem_por_personagem = (
        df["Speaker"]
        .value_counts()
    )

    print("\nTop 10 personagens com mais falas:")
    print(contagem_por_personagem.head(10))
    
mostrar_top_personagens(df)

PROTAGONISTAS = ['Rachel', "Ross", "Chandler", "Joey", "Monica", "Phoebe"]


protagonistas_sql = ", ".join(f"'{personagem}'" for personagem in PROTAGONISTAS)

fala_por_temporada = pd.read_sql_query(f"""
    SELECT Season, Speaker, COUNT(*) AS Total_Falas
    FROM FRIENDS
    WHERE Speaker IN ({protagonistas_sql})
    GROUP BY Season, Speaker
""", con)

df_pivot = fala_por_temporada.pivot(index='Season', columns='Speaker', values='Total_Falas')

def mostrar_falas_por_temporada(df_pivot):
    print("\nPersonagem com mais falas por temporada:")
    print(df_pivot.idxmax(axis=1))

    df_pivot.plot(kind="line", marker="o", figsize=(10, 6))
    plt.title("Evolução do Número de Falas por Temporada")
    plt.xlabel("Temporada")
    plt.ylabel("Quantidade de Falas")
    plt.grid(True)
    plt.legend(title="Personagens")
    plt.savefig("line-chart.png", dpi=300, bbox_inches="tight")
    plt.show()
    
mostrar_falas_por_temporada(df_pivot)

episodios_mais_falas = pd.read_sql_query("""
    SELECT Season, Episode, COUNT(*) as Total_Falas
    FROM FRIENDS
    GROUP BY Season, Episode
    ORDER BY Total_Falas DESC
    LIMIT 5
""", con)
print("Top 5 episódios com maior volume de falas gerais:")
print(episodios_mais_falas)


df_protagonistas = df[df["Speaker"].isin(PROTAGONISTAS)].copy()
df_protagonistas["Speaker"].value_counts().plot(kind='pie', autopct='%1.1f%%', figsize=(8, 8), startangle=90)
plt.title("Proporção de Diálogos entre os Protagonistas")
plt.ylabel("") 
plt.savefig("pie-chart.png", dpi=300, bbox_inches="tight")
plt.show()


df_pivot.head(3).plot(kind='bar', figsize=(12, 6))
plt.title('Comparativo de Falas: Temporadas 1 a 3')
plt.xlabel('Temporada')
plt.ylabel('Falas')
plt.xticks(rotation=0)
plt.savefig("bar-chart.png", dpi=300, bbox_inches="tight")
plt.show()



con.close()




