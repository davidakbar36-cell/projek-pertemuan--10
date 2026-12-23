from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data produk awal (tersimpan di memori selama server jalan)
produk_list = [
    {"kode": "PRD-01", "nama": "Sepatu Lari Carbon X", "kategori": "Running", "stok": 15, "harga": 1250000},
    {"kode": "PRD-02", "nama": "Jersey Dry-Fit Untag", "kategori": "Apparel", "stok": 32, "harga": 175000},
    {"kode": "PRD-03", "nama": "Raket Badminton Pro Series", "kategori": "Badminton", "stok": 4, "harga": 650000},
    {"kode": "PRD-04", "nama": "Bola Futsal Size 4", "kategori": "Futsal", "stok": 18, "harga": 220000},
    {"kode": "PRD-05", "nama": "Matras Yoga Anti-Slip", "kategori": "Fitness", "stok": 3, "harga": 195000},
    {"kode": "PRD-06", "nama": "Botol Minum Olahraga 750ml", "kategori": "Aksesoris", "stok": 40, "harga": 85000},
]

@app.route("/")
def dashboard():
    total_produk = len(produk_list)
    stok_menipis = sum(1 for p in produk_list if p["stok"] <= 5)
    return render_template("index.html", produk_list=produk_list, total_produk=total_produk, stok_menipis=stok_menipis)

@app.route("/produk")
def produk():
    return render_template("produk.html", produk_list=produk_list)

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        produk_baru = {
            "kode": request.form["kode"],
            "nama": request.form["nama"],
            "kategori": request.form["kategori"],
            "stok": int(request.form["stok"]),
            "harga": int(request.form["harga"]),
        }
        produk_list.append(produk_baru)
        return redirect(url_for("produk"))
    return render_template("tambah.html")

@app.route("/profil")
def profil():
    return render_template("profil.html")

@app.route("/bantuan")
def bantuan():
    return render_template("bantuan.html")

if __name__ == "__main__":
    app.run(debug=True)
