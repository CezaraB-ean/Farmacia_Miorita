from flask import Blueprint, jsonify, request
import mysql.connector

app = Blueprint('items', __name__)

# Configuratia bazei de date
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
                    item['quantity'],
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

@app.route('/verifica-stoc', methods=['POST'])
def verifica_stoc():

    data = request.json

    print(data)

    id_farmacie = data.get('id_farmacie')
    items = data.get('items')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        for item in items:

            id_produs = item.get('id')
            cantitate = item.get('quantity')
            print(type(id_produs))
            print(type(cantitate))
            cursor.execute("""
                SELECT cantitate
                FROM stocfarmacie
                WHERE id_farmacie = %s
                AND id_medicament = %s
            """, (id_farmacie, id_produs))

            rezultat = cursor.fetchone()

            if rezultat is None:
                return jsonify({
                    "success": False,
                    "message": f"Produsul {id_produs} nu există"
                })

            stoc_disponibil = rezultat['cantitate']

            if stoc_disponibil < cantitate:
                return jsonify({
                    "success": False,
                    "message": f"Stoc insuficient pentru produsul {item.get('denumire')}"
                })

        return jsonify({
            "success": True
        })

    except Exception as e:
        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

    finally:
        cursor.close()

@app.route('/farmacii')
def get_farmacii():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id_farmacie, denumire FROM farmacii")
    return jsonify(cursor.fetchall())
