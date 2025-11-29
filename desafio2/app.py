import sqlite3
import os

caminho_pasta = "/dados"
caminho_banco = os.path.join(caminho_pasta, "banco.db")

os.makedirs(caminho_pasta, exist_ok=True)

print("Abrindo banco de dados...")
conexao = sqlite3.connect(caminho_banco)
cursor = conexao.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS visitas (mensagem TEXT)")

cursor.execute("INSERT INTO visitas VALUES ('Container executado com sucesso!')")
conexao.commit()

print("-" * 30)
print("HISTÓRICO DE VEZES QUE ESSE CONTAINER FOI EXECUTADO:")
cursor.execute("SELECT * FROM visitas")

registros = cursor.fetchall()
for item in registros:
    print(item[0])

print(f"\nNúmero total de execuções já feitas: {len(registros)}")
print("-" * 30)

conexao.close()