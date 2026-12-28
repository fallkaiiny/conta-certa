import os
import sqlite3
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "troque-esta-chave-antes-de-publicar")
DB_PATH = os.environ.get("DATABASE_PATH", "contacerta.db")

def conectar():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def iniciar_banco():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS lancamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                tipo TEXT NOT NULL CHECK(tipo IN ('receita', 'despesa')),
                data TEXT NOT NULL
            )
        """)

@app.template_filter("brl")
def brl(valor):
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"

@app.template_filter("data_br")
def data_br(valor):
    try:
        return date.fromisoformat(valor).strftime("%d/%m/%Y")
    except (ValueError, TypeError):
        return valor

@app.route("/")
def inicio():
    with conectar() as conn:
        lancamentos = conn.execute(
            "SELECT * FROM lancamentos ORDER BY data DESC, id DESC"
        ).fetchall()
        receitas = conn.execute(
            "SELECT COALESCE(SUM(valor), 0) FROM lancamentos WHERE tipo='receita'"
        ).fetchone()[0]
        despesas = conn.execute(
            "SELECT COALESCE(SUM(valor), 0) FROM lancamentos WHERE tipo='despesa'"
        ).fetchone()[0]
    return render_template(
        "index.html",
        lancamentos=lancamentos,
        receitas=receitas,
        despesas=despesas,
        saldo=receitas-despesas,
        hoje=date.today().isoformat()
    )

@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form.get("descricao", "").strip()
    tipo = request.form.get("tipo", "")
    data_lancamento = request.form.get("data", "")
    try:
        valor = float(request.form.get("valor", "").replace(",", "."))
    except ValueError:
        valor = 0

    if not descricao or tipo not in ("receita", "despesa") or valor <= 0 or not data_lancamento:
        flash("Confira os campos e informe um valor maior que zero.", "erro")
        return redirect(url_for("inicio"))

    with conectar() as conn:
        conn.execute(
            "INSERT INTO lancamentos (descricao, valor, tipo, data) VALUES (?, ?, ?, ?)",
            (descricao, valor, tipo, data_lancamento)
        )
    flash("Lançamento adicionado!", "sucesso")
    return redirect(url_for("inicio"))

@app.route("/excluir/<int:item_id>", methods=["POST"])
def excluir(item_id):
    with conectar() as conn:
        conn.execute("DELETE FROM lancamentos WHERE id = ?", (item_id,))
    flash("Lançamento excluído.", "sucesso")
    return redirect(url_for("inicio"))

iniciar_banco()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
