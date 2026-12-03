from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Função para conectar ao MySQL
def conectar_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # <-- COLOQUE A SENHA DO SEU MYSQL AQUI
        database="projeto_jogo"
    )

# Rota 1: Página inicial sobre o jogo
@app.route('/')
def index():
    return render_template('index.html')

# Rota 2: Página do formulário (exibe e salva os dados)
@app.route('/formulario', methods=['GET', 'POST'])
def formulario():
    if request.method == 'POST':
        nome = request.form['nome']
        cpf = request.form['cpf']
        senha = request.form['senha']

        conexao = conectar_banco()
        cursor = conexao.cursor()
        sql = "INSERT INTO usuarios (nome, cpf, senha) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nome, cpf, senha))
        conexao.commit()
        cursor.close()
        conexao.close()

        return redirect(url_for('registros'))

    return render_template('formulario.html')

# Rota 3: Página que lista todos os registros salvos
@app.route('/registros')
def registros():
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios")
    lista_usuarios = cursor.fetchall()
    cursor.close()
    conexao.close()

    return render_template('registros.html', usuarios=lista_usuarios)

if __name__ == '__main__':
    app.run(debug=True)
