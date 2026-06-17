from flask import Flask, render_template

app = Flask(__name__, template_folder='.')

# Lista de eventos correta na província da Huíla-Lubango
atividades_igreja = [
    {
        "data": "Próximo Domingo - 10:00h",
        "titulo": "Grande Culto da Reconciliação na igreja provincial da Huila-Lubango",
        "descricao": "Um momento especial de louvor, adoração e comunhão entre todos os irmãos. Contamos com a sua presença e da sua família!"
    },
    {
        "data": "25 de Julho",
        "titulo": "Ação Social e Confraternização",
        "descricao": "Actividade jovem focada no apoio às famílias da nossa comunidade e fortalecimento dos laços da nossa igreja."
    },
    {
        "data": "Amanhã - 18:30h",
        "titulo": "Círculo de Oração da Juventude Tocoísta na igreja provincial da Huila-Lubango",
        "descricao": "Momento de união e clamor espiritual focado no fortalecimento da fé dos nossos jovens na Terceira Missão."
    }
]

@app.route('/')
def home():
    return render_template('index.html')

# Rotas limpas e modernas (sem o .html no link)
@app.route('/uniao')
def uniao():
    return render_template('uniao.html')

@app.route('/historial')
def historial():
    return render_template('historial.html')

@app.route('/livro')
def livro():
    return render_template('livro.html')

@app.route('/eventos')
def eventos():
    return render_template('eventos.html', eventos=atividades_igreja)

# NOVA ROTA ADICIONADA PARA A GALERIA DE FOTOS
@app.route('/galeria')
def galeria():
    return render_template('galeria.html')

@app.route('/dirigente')
def dirigente():
    return render_template('dirigente.html')

if __name__ == '__main__':
    app.run(debug=True)