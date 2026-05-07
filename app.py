from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Tabla intermedia N-M
libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libros.id'), primary_key=True),
    db.Column('genero_id', db.Integer, db.ForeignKey('generos.id'), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = 'autores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))
    libros = db.relationship('Libro', backref='autor', cascade="all, delete")

class Libro(db.Model):
    __tablename__ = 'libros'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer)
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'), nullable=False)
    generos = db.relationship('Genero', secondary=libro_genero, backref='libros')

class Genero(db.Model):
    __tablename__ = 'generos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)

# Funciones CRUD
def init_db():
    with app.app_context():
        db.create_all()
        print("✅ Tablas creadas exitosamente")

def insertar_datos():
    with app.app_context():
        # Autores
        a1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
        a2 = Autor(nombre="Isabel Allende", nacionalidad="Chilena")
        a3 = Autor(nombre="Mario Vargas Llosa", nacionalidad="Peruana")

        # Libros
        l1 = Libro(titulo="Cien años de soledad", anio=1967, autor=a1)
        l2 = Libro(titulo="El amor en los tiempos del cólera", anio=1985, autor=a1)
        l3 = Libro(titulo="La casa de los espíritus", anio=1982, autor=a2)
        l4 = Libro(titulo="Paula", anio=1994, autor=a2)
        l5 = Libro(titulo="La ciudad y los perros", anio=1963, autor=a3)

        # Géneros
        g1 = Genero(nombre="Ficción")
        g2 = Genero(nombre="Historia")
        g3 = Genero(nombre="Lenguaje")
        g4 = Genero(nombre="Ciencia")

        # Asociaciones N-M
        l1.generos.append(g1)
        l2.generos.append(g1)
        l3.generos.append(g1)
        l4.generos.append(g2)
        l5.generos.append(g3)

        db.session.add_all([a1,a2,a3,l1,l2,l3,l4,l5,g1,g2,g3,g4])
        db.session.commit()
        print("✅ Datos insertados correctamente")

def consultar_datos():
    with app.app_context():
        autores = Autor.query.all()
        for a in autores:
            print(f"👤 Autor: {a.nombre}")
            for libro in a.libros:
                print(f"   📖 Libro: {libro.titulo}")

        generos = Genero.query.all()
        for g in generos:
            print(f"🎭 Género: {g.nombre}")
            for libro in g.libros:
                print(f"   📖 Libro: {libro.titulo}")

def actualizar_datos():
    with app.app_context():
        libro = Libro.query.filter_by(titulo="Paula").first()
        if libro:
            libro.titulo = "Paula (Edición Revisada)"
            db.session.commit()
            print("✏️ Libro actualizado")

def eliminar_datos():
    with app.app_context():
        autor = Autor.query.filter_by(nombre="Isabel Allende").first()
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("🗑️ Autor y sus libros eliminados en cascada")

if __name__ == "__main__":
    init_db()
    insertar_datos()
    consultar_datos()
    actualizar_datos()
    eliminar_datos()
