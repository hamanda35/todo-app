import streamlit as st
import sqlite3
import pandas as pd

# Koneksi database
conn = sqlite3.connect("data_todo.db", check_same_thread=False)
cursor = conn.cursor()

# Buat tabel
cursor.execute("""
CREATE TABLE IF NOT EXISTS todo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hari TEXT,
    kegiatan TEXT,
    status TEXT
)
""")
conn.commit()

st.title("📋 Aplikasi To-Do List")

# ========================
# ➕ Tambah Data
# ========================
st.subheader("Tambah Kegiatan")

hari = st.selectbox("Pilih Hari", ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"])
kegiatan = st.text_input("Kegiatan")
status = st.selectbox("Status", ["Belum", "Selesai"])

if st.button("Tambah"):
    cursor.execute("INSERT INTO todo (hari, kegiatan, status) VALUES (?, ?, ?)", (hari, kegiatan, status))
    conn.commit()
    st.success("✅ Data berhasil ditambahkan!")

# ========================
# 📊 Tampilkan Data
# ========================
st.subheader("Daftar Kegiatan")

df = pd.read_sql_query("SELECT * FROM todo", conn)
st.dataframe(df)

# ========================
# ❌ Hapus Data
# ========================
st.subheader("Hapus Kegiatan")

id_hapus = st.number_input("Masukkan ID yang ingin dihapus", min_value=1)

if st.button("Hapus"):
    cursor.execute("DELETE FROM todo WHERE id=?", (id_hapus,))
    conn.commit()
    st.warning("🗑️ Data berhasil dihapus!")

# ========================
# 📤 Export ke Excel
# ========================
st.subheader("Export ke Excel")

if st.button("Export"):
    df.to_excel("data_todo.xlsx", index=False)
    st.success("📊 Berhasil export ke Excel!")