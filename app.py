from flask import Flask 
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///tutorial.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)


#Definicion de modelo

class User(db.Model):
    __tablename__="users"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String, nullable=False)
    email= db.Column(db.String, nullable=False,unique=True)

    def __repr__(self):
        return f"<user(name='{self.name}', email = '{self.email}')"
#crear la base de datos
#funcion para inicializar la base de datos 
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")

#OPERACIONES CRUD
def insert_users():
    with app.app_context():
        # instanciacion de objetos de tipo User
        user1 = User(name="bruno diaz", email="bruno@gmail.com")
        user2 =User(name="ricardo tapia", email="ricky@email.com")
        user3 = User(name="mateo paz", email="zaca@gmail.com")


        # ADICCION DE OBJETOS (registros en la tabla)
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
        # CONSOLIDA  LOS CAMBIOS  EN LA BASE DE DATOS
        db.session.commit()
        print("USUARIOS INSERTADOS")

# CONSULTAS A LA BASE DE DATOS
def query_users():
    with app.app_context():
        # CONSULTAR TODOS LOS REGISTROS DE  UNA TABLA
        print("LISTADO DE USUARIOS")
        users= User.query.all()
        for us in users:
            print(us)

            # CONSULTAS QUE CUMPLAN CIERTA CONDICION
            print("Listado de registros filtrados")
            filtrados=User.query.filter(User.id>=2).all()
            for it in filtrados:
                print(it)

            # CONSULTA DE UN SOLO USUARIO
            print("Obtener un solo registro")
            reg= User.query.filter_by(id=1).first()
            if reg:
                print(reg)
            else:
                print("usuario no encontrado")

# ACTUALIZAR UN REGISTRO
def update_user():
    with app.app_context():
        print("\n actualizacion de registros")
        user=User.query.filter_by(id=1).first()
        if user:
            user.name ="jhuliana medina"
            user.email ="medina@gmail.com"
             # CONSOLIDA  LOS CAMBIOS  EN LA BASE DE DATOS
            db.session.commit()
            print("usuario actualizado = ",user)
        else:
            print("usuario no encontrado")


# funcion para elimiar usuarios
def delete_user():
    with app.app_context():
        print("\n Eliminacion de registro")
        fi=User.query.filter_by(id=3).first()
        if fi:
            db.session.delete(fi)
            # CONsolida los cambios  en la base de datos
            db.session.commit()
            print("USUARIO eliminado satisfactoriamente")
        else:
            print("Usuario no encontrado")


if __name__== "__main__":
    init_db()
    insert_users()
    query_users()
    update_user()
    delete_user()
