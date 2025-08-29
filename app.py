import streamlit as st

st.sidebar.title("Tugas Pemanfaatan Streamlit")
menu = st.sidebar.radio("Pilih fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

if menu == "Kalkulator":
    st.title("🧮 kalkulator sederhana")
    num1 = st.number_input("Masukkan angka pertama :", value=0)
    num2 = st.number_input("Masukkan angka kedua :", value=0)
    operator = st.selectbox("Pilih operator", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            hasil = num1 + num2
        elif operator == "-":
            hasil = num1 - num2
        elif operator == "×":
            hasil = num1 * num2
        elif operator == "÷":
            hasil = "Tidak bisa dibagi 0" if num2 == 0 else num1 / num2
        st.success(f"Hasil: {hasil}")

elif menu == "Konversi Suhu":
    st.title("🌡️ Konversi Suhu")
    suhu = st.number_input("Masukkan nilai suhu", value= 0)
    asal = st.selectbox("Satuan asal", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Satuan tujuan", ["Celcius", "Reamur", "Fahrenheit"])

    def konversi(suhu, asal, tujuan):
        if asal == tujuan:
            return suhu
        # Celcius ke lainnya 
        if asal == "Celcius" and tujuan == "Reamur":
            return 4/5 * suhu
        if asal == "Celcius" and tujuan == "Fahrenheit":
            return 9/5 * suhu + 32
        # Reamur ke lainnya
        if asal == "Reamur" and tujuan == "Celcius":
            return 5/4 * suhu
        if asal == "Reamur" and tujuan == "Fahrenheit":
            return 9/4 * suhu + 32
        # Fahrenheit ke lainnya
        if asal == "Fahrenheit" and tujuan == "Celcius":
            return (suhu - 32) * 5/9
        if asal == "Fahrenheit" and tujuan == "Reamur":
            return (suhu - 32) * 4/9

    if st.button("Konversi"):
        hasil = konversi(suhu, asal, tujuan)
        st.success(f"Hasil konversi: {hasil} {tujuan}")

elif menu == "Deret Fibonacci":
    st.title("🔢 Deret Fibonacci")
    n = st.number_input("Masukkan jumlah bilangan (n)", min_value=1, step=1)

    def fibonacci(n):
        deret = []
        a, b = 0, 1
        for _ in range(n):
            deret.append(a)
            a, b = b, a + b
        return deret

    if st.button("Generate"):
        hasil = fibonacci(n)
        st.success(f"Deret Fibonacci ({n} bilangan): {hasil}")
