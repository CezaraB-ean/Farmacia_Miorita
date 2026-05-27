from flask import Flask, render_template,jsonify,request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__,template_folder='templates',static_folder='static')
CORS(app, resources={
    r"/*": {"origins": "http://localhost:5173"}
})


db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "farmacia_miorita"
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

# Functie POST pentru creare de cont
@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json()

    nume = data.get("name")
    parola = data.get("password")
    telefon = data.get("phone")
    email = data.get("email")


    conn = get_db_connection()
    cursor = conn.cursor()

    query = "INSERT INTO utilizatori (nume,parola,telefon,email) VALUES (%s, %s,%s,%s)"
    cursor.execute(query, (nume,parola,telefon,email))
    conn.commit()

    new_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({
        "id": new_id,
        "username": nume
    }), 201

@app.route('/items', methods=['GET'])
def get_items():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    category = request.args.get('category')

    if category:
        cursor.execute(
            "SELECT * FROM medicamente m inner join categorii c on m.id_categorie=c.id_categorie WHERE categorie = %s",
            (category,)
        )
    else:
        cursor.execute("SELECT * FROM medicamente")

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(result)

@app.route('/checkout', methods=['POST'])
def checkout():
    data = request.json
    cart = data['cart']
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # 1. Insert into vanzari
        insert_vanzare = """
            INSERT INTO vanzari (
                id_farmacie,
                id_utilizator
            )
            VALUES (%s, %s)
        """

        cursor.execute(insert_vanzare, (1, 1))

        # VERY IMPORTANT:
        # get generated id_vanzare
        id_vanzare = cursor.lastrowid

        # 2. Insert all cart items
        insert_detalii = """
            INSERT INTO vanzaridetalii (
                id_vanzare,
                id_medicament,
                id_stoc,
                cantitate,
                pret
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        for item in cart:
            cursor.execute(
                insert_detalii,
                (
                    id_vanzare,
                    item['id'],
                    1,
                    item['cantitate'],
                    item['pret']
                )
            )

        conn.commit()

        return jsonify({
            "success": True,
            "id_vanzare": id_vanzare
        })

    except Exception as e:
        conn.rollback()

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/reteta', methods=['POST'])
def create_reteta():
    data = request.json

    id_farmacie = data['id_farmacie']
    id_utilizator = data['id_utilizator']
    items = data['items']
    conn = get_db_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            INSERT INTO retete (id_farmacie, id_utilizator)
            VALUES (%s, %s)
        """, (id_farmacie, id_utilizator))

        id_reteta = cursor.lastrowid

        for item in items:
            cursor.execute("""
                INSERT INTO retetedetalii (
                    id_reteta,
                    id_medicament,
                    id_stoc
                )
                VALUES (%s, %s, %s)
            """, (
                id_reteta,
                item['id'],
                1
            ))

        conn.commit()

        return jsonify({
            "success": True,
            "id_reteta": id_reteta
        })

    except Exception as e:
        conn.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/farmacii')
def get_farmacii():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id_farmacie, denumire FROM farmacii")
    return jsonify(cursor.fetchall())

@app.route('/verifica-stoc', methods=['POST'])
def verifica_stoc():

    data = request.json

    id_farmacie = data.get('id_farmacie')
    items = data.get('items')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True,buffered=True)

    try:

        for item in items:
            id_produs = item.get('id')
            cant = item.get('cantitate')

            query = """
                SELECT cantitate
                FROM stocfarmacie
                
                WHERE id_farmacie = %s
                AND id_medicament = %s
            """

            params = (id_farmacie, id_produs)
            cursor.execute(query,params)

            rezultat = cursor.fetchone()
            if rezultat is None:
                return jsonify({
                    "success": False,
                    "message": f"Nu exista stoc pe produsul {item.get('denumire')} in farmacia selectata."
                })
            elif rezultat.get('cantitate')<cant:
                return jsonify({
                    "success": False,
                    "message": f"Nu exista stoc pe produsul {item.get('denumire')}"
                })
        return jsonify({
            "success": True,
        })
    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route("/create-user", methods=["POST"])
def create_user():

    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO utilizatori
    (nume, prenume, email, telefon, localitate, judet, cnp, parola)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["nume"],
        data["prenume"],
        data["email"],
        data["telefon"],
        data["localitate"],
        data["judet"],
        data["cnp"],
        data["parola"]
    )

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Utilizator creat cu succes"
    })

@app.route("/create-partner", methods=["POST"])
def create_partner():

    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO partener
    (denumire, cif, judet, localitate, adresa, email, parola, stare)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["denumire"],
        data["cif"],
        data["judet"],
        data["localitate"],
        data["adresa"],
        data["email"],
        data["parola"],
        "Neprocesat"
    )

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Cerere partener trimisa"
    })

@app.route("/login", methods=["POST"])
def login():

    try:

        data = request.get_json()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        sql = """
        SELECT * FROM utilizatori
        WHERE email = %s
        """

        cursor.execute(sql, (data["email"],))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if not user:
            return jsonify({
                "success": False,
                "message": "Email invalid"
            }), 401

        if user["parola"] != data["parola"]:
            return jsonify({
                "success": False,
                "message": "Parola invalida"
            }), 401

        return jsonify({
            "success": True,
            "user": {
                "id": user["id_utilizator"],
                "nume": user["nume"],
                "email": user["email"],
                "cif": user.get("CIF")
            }
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route("/login_partener", methods=["POST"])
def login_partener():

    try:

        data = request.get_json()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        sql = """
        SELECT * FROM partener
        WHERE email = %s
        """

        cursor.execute(sql, (data["email"],))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if not user:
            return jsonify({
                "success": False,
                "message": "Email invalid"
            }), 401

        if user["parola"] != data["parola"]:
            return jsonify({
                "success": False,
                "message": "Parola invalida"
            }), 401

        return jsonify({
            "success": True,
            "user": {
                "id": user["id_partener"],
                "nume": user["denumire"],
                "email": user["email"],
                "cif": user.get("CIF")
            }
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route("/add-product", methods=["POST"])
def add_product():

    data = request.json

    denumire = data.get("denumire")
    pret = data.get("pret")
    descriere = data.get("descriere")

    try:

        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO medicamente (denumire, pret, descriere)
        VALUES (%s, %s, %s)
        """

        values = (denumire, pret, descriere)

        cursor.execute(query, values)

        conn.commit()

        cursor.close()

        return jsonify({
            "message": "Produs adăugat cu succes!"
        }), 201

    except Exception as e:

        return jsonify({
            "message": str(e)
        }), 500

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
