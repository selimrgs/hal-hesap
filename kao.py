import streamlit as st
import pandas as pd

st.title("Hal Fiyat Hesaplama")


url = st.text_input("https://www.batiakdeniztv.com/antalya-hal-fiyatlari")

if url:
    try:
        
        df_list = pd.read_html(url)
        df = df_list[0]
        st.write("hal fiyatları:")
        st.dataframe(df)
        
        fiyat = st.number_input("Birim Fiyat (Siteye bakın):", min_value=0.0)
        miktar = st.number_input("Kaç Kilo:", min_value=0.0)
        
        if st.button("Hesapla"):
            toplam = fiyat * miktar
            st.write("Toplam Tutar:", toplam, "TL")
    except:
        st.write("hata 1903.")
