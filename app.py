import streamlit as st
import pandas as pd

# Pengaturan halaman
st.set_page_config(
    page_title="Dashboard Kantin",
    page_icon="🍜",
    layout="wide"
)

# Judul
st.title("🍜 Dashboard Pengeluaran Kantin Harian")
st.write("Laporan pemasukan dan pengeluaran kantin setiap hari.")

# Membaca file CSV
df = pd.read_csv("kantin.csv")
df["tanggal"] = pd.to_datetime(df["tanggal"])

# SIDEBAR FILTER
st.sidebar.title("Filter Data")

tanggal = st.sidebar.selectbox(
    "Pilih Tanggal",
    sorted(df["tanggal"].dt.strftime("%Y-%m-%d").unique())
)

kategori = st.sidebar.selectbox(
    "Pilih Kategori",
    ["Semua", "Pemasukan", "Pengeluaran"]
)

# FILTER DATA
data = df[
    df["tanggal"].dt.strftime("%Y-%m-%d") == tanggal
]

if kategori != "Semua":
    data = data[data["kategori"] == kategori]

# MENGHITUNG PEMASUKAN DAN PENGELUARAN
pemasukan = data[
    data["kategori"] == "Pemasukan"
]["jumlah"].sum()

pengeluaran = data[
    data["kategori"] == "Pengeluaran"
]["jumlah"].sum()

# METRIC
col1, col2 = st.columns(2)

col1.metric(
    "Total Pemasukan",
    f"Rp {pemasukan:,.0f}".replace(",", ".")
)

col2.metric(
    "Total Pengeluaran",
    f"Rp {pengeluaran:,.0f}".replace(",", ".")
)

# GRAFIK
st.subheader("Grafik Pemasukan dan Pengeluaran")

grafik = df.copy()

grafik["tanggal"] = grafik["tanggal"].dt.strftime("%d-%m-%Y")

grafik = grafik.groupby(
    ["tanggal", "kategori"]
)["jumlah"].sum().unstack(fill_value=0)

st.bar_chart(grafik)

# RIWAYAT TRANSAKSI
st.subheader("Riwayat Transaksi Kantin")

st.dataframe(
    data,
    use_container_width=True,
    hide_index=True
)

# KETERANGAN
st.caption("Dashboard Kantin - Data Januari 2026")