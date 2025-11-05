# RELACIONES 1 - N CON ORM

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# CONFIGURACION DE SQLALCHEMY
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Declaracion para usar el ORM SQLAlchemy
db = SQLAlchemy(app)


# DEFINICION DE MODELOS
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)

    posts = db.relationship('Post', back_populates='user',cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Usuario (name={self.name}, email={self.email})>"


class Post(db.Model):
    __tablename__ = "posts"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    
    # Llave foránea
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    user = db.relationship('User', back_populates='posts')

    def __repr__(self):
        return f"POST: title:{self.title} user:{self.user.name} email:{self.user.email}"


# FUNCION PARA INICIALIZAR LA BASE DE DATOS
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")


# OPERACIONES CRUD
def insert_data():
    with app.app_context():
        # Crear objetos de tipo usuario
        user1 = User(name="gruno", email="gruno@email.com")
        user2 = User(name="danilo", email="danilo@email.com")
        user3 = User(name="demian", email="demian@email.com")
        
        # Crear objetos para entradas
        post1 = Post(title="primer post de gruno",
                     content="primera publicacion",
                     user=user1)
        
        post2 = Post(title="segundo post de gruno",
                     content="segunda publicacion",
                     user=user1)
        
        post3 = Post(title="post de demian",
                     content="entrada uno de demian",
                     user=user3)
        
        post4 = Post(title="primera entrada de danilo",
                     content="entrada de danilo",
                     user=user2)

        db.session.add_all([user1, user2, user3, post1, post2, post3, post4])
        db.session.commit()
        print("Usuarios y entradas insertadas correctamente")


def query_data():
    with app.app_context():
        print("\nListado de usuarios y sus publicaciones:")
        # Obtener todos los registros
        users = User.query.all()
        for user in users:
            print(user)
            for post in user.posts:
                print(post)


def update_data():
    with app.app_context():
        print("\nActualización:")
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "entrada actualizada"
            db.session.commit()
            print("Post actualizado correctamente")
        else:
            print("No se encontró el post con id=3")

def delete_data():
    #elimniar un usuario y sus publicaciones
    with app.app_context():
        print("\n eliminar usuarios en cascada")
        user=User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("\n se elimino el usuario")

        else:
            print("\n usuario no encontrado")



if __name__ == "__main__":
    #init_db()
    #insert_data()
    #query_data()
    delete_data()
    update_data()
