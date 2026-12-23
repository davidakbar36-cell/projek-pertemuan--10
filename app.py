from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

# Data username terdaftar untuk fitur /cek/<username>
USERNAME_TERDAFTAR = ["admin", "david", "budi", "citra"]

# Data produk (sekarang diberi 'id' integer untuk route /produk/<int:id>)
produk_list = [
    {"id": 1, "kode": "PRD-01", "nama": "Sepatu Lari Carbon X", "kategori": "Running", "stok": 15, "harga": 1250000},
    {"id": 2, "kode": "PRD-02", "nama": "Jersey Dry-Fit Untag", "kategori": "Apparel", "stok": 32, "harga": 175000},
    {"id": 3, "kode": "PRD-03", "nama": "Raket Badminton Pro Series", "kategori": "Badminton", "stok": 4, "harga": 650000},
    {"id": 4, "kode": "PRD-04", "nama": "Bola Futsal Size 4", "kategori": "Futsal", "stok": 18, "harga": 220000},
    {"id": 5, "kode": "PRD-05", "nama": "Matras Yoga Anti-Slip", "kategori": "Fitness", "stok": 3, "harga": 195000},
    {"id": 6, "kode": "PRD-06", "nama": "Botol Minum Olahraga 750ml", "kategori": "Aksesoris", "stok": 40, "harga": 85000},
]

# 1. ROUTE STATIS (Minimal 4: /, /produk, /profil, /bantuan, /tambah)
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
        id_baru = max((p["id"] for p in produk_list), default=0) + 1
        produk_baru = {
            "id": id_baru,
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

# 2. REDIRECT + URL_FOR (URL lama /home dialihkan ke beranda /)
@app.route("/home")
def home_lama():
    return redirect(url_for("dashboard"))

# 3. DYNAMIC ROUTE: /cek/<username> (dengan validasi min. 4 karakter)
@app.route("/cek/<username>")
def cek_username(username):
    u = username.lower()
    link_beranda = f"<br><a href='{url_for('dashboard')}'>Kembali ke Beranda Untag Sport</a>"

    if len(u) < 4:
        return f"<h3>Error: Username '{u}' minimal harus 4 karakter!</h3>{link_beranda}", 400
    if u in USERNAME_TERDAFTAR:
        return f"<h3>Maaf, username '{u}' sudah dipakai.</h3>{link_beranda}", 200
    return f"<h3>Selamat! Username '{u}' masih tersedia.</h3>{link_beranda}", 200

# 4. DYNAMIC ROUTE: /user/<username>
@app.route("/user/<username>")
def profil_user(username):
    link_beranda = f"<br><a href='{url_for('dashboard')}'>Kembali ke Beranda Untag Sport</a>"
    status = "Member Terdaftar Untag Sport" if username.lower() in USERNAME_TERDAFTAR else "Pengunjung / Tamu"
    return f"<h1>Profil Pengguna: {username.title()}</h1><p>Status: {status}</p>{link_beranda}"

# 5. DYNAMIC ROUTE DENGAN CONVERTER INT: /produk/<int:id> + abort(404)
@app.route("/produk/<int:id>")
def detail_produk(id):
    p = next((item for item in produk_list if item["id"] == id), None)
    if p is None:
        abort(404)
    return (
        f"<h1>{p['nama']}</h1>"
        f"<p>Kode: {p['kode']} | Kategori: {p['kategori']}</p>"
        f"<p>Stok: {p['stok']} | Harga: Rp {p['harga']:,}</p>"
        f"<a href='{url_for('produk')}'>Kembali ke Daftar Produk</a>"
    )

# 6. CUSTOM ERROR HANDLER 404
@app.errorhandler(404)
def tidak_ditemukan(e):
    return (
        "<h1>404 - Halaman Tidak Ditemukan</h1>"
        "<p>Maaf, alamat atau produk Untag Sport yang kamu cari tidak ada.</p>"
        f"<a href='{url_for('dashboard')}'>Kembali ke Beranda</a>",
        404,
    )

if __name__ == "__main__":
    app.run(debug=True)
