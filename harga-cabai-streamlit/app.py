import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

st.set_page_config(page_title="Prediksi Harga Cabai", layout="wide")
st.title("🌶️ Prediksi Harga Cabai — Interpolasi")

st.write("Masukkan data UMKM (format contoh: 1,2,3,4 dan 38000,42000,40000,39000)")

hari_input = st.text_input("Minggu (pisah koma)", "1,2,3,4")
harga_input = st.text_input("Harga (pisah koma)", "38000,42000,40000,39000")

if st.button("Gunakan Data UMKM"):
    try:
        hari = np.array([int(x.strip()) for x in hari_input.split(",") if x.strip()!=''])
        harga = np.array([float(x.strip()) for x in harga_input.split(",") if x.strip()!=''])
        order = np.argsort(hari)
        hari = hari[order]
        harga = harga[order]

        x_min, x_max = int(np.min(hari)), int(np.max(hari))
        minggu_pred = st.slider("Pilih Minggu untuk prediksi", x_min, x_max, x_min)

        spline = CubicSpline(hari, harga, bc_type='natural')
        pred = float(spline(minggu_pred))

        fig, ax = plt.subplots()
        xs = np.linspace(x_min, x_max, 200)
        ys = spline(xs)
        ax.plot(hari, harga, 'o-', label='Data UMKM')
        ax.plot(xs, ys, '-', alpha=0.7, label='Spline Cubic')
        ax.scatter([minggu_pred], [pred], color='red', s=80, label=f'Prediksi: Rp {int(pred):,}')
        ax.set_xlabel("Minggu")
        ax.set_ylabel("Harga (Rp)")
        ax.legend()
        ax.grid(True)
        st.pyplot(fig)

        if pred >= 55000:
            st.error(f"⚠️ ALERT! Prediksi Harga: Rp {int(pred):,}")
        elif pred >= 45000:
            st.warning(f"⚠️ WASPADA! Prediksi Harga: Rp {int(pred):,}")
        else:
            st.success(f"✅ NORMAL. Prediksi Harga: Rp {int(pred):,}")

        df = pd.DataFrame({"minggu": hari, "harga": harga})
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download data (CSV)", data=csv, file_name="data_harga.csv", mime="text/csv")

    except Exception as e:
        st.error("Format input salah.")
        st.write(e)
