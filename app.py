
import streamlit as st

# Naslov aplikacije
st.set_page_config(
    page_title="Trošak štampe - V05",
    page_icon="🖨️",
    layout="centered"
)

st.title("🖨️ Kalkulator troška štampe")
st.subheader("V05 – Trošak štampe")

st.write(
    "Izračunajte cijenu štampe na osnovu "
    "broja stranica."
)

st.info(
    "Prvih 100 stranica košta 0,20 KM po stranici. "
    "Svaka naredna stranica košta 0,15 KM."
)

# Unos podataka
broj_stranica = st.number_input(
    "Unesite broj stranica:",
    min_value=0,
    value=150,
    step=1,
    format="%d"
)

# Obračun
if st.button("Izračunaj trošak", type="primary"):

    if broj_stranica <= 0:
        st.error("Greška: Broj stranica mora biti veći od 0.")

    elif broj_stranica <= 100:
        ukupno = broj_stranica * 0.20
        st.success("Obračun je uspješno izvršen!")
        st.metric("Ukupan trošak", f"{ukupno:.2f} KM")

    else:
        prvih_100 = 100 * 0.20
        dodatne = (broj_stranica - 100) * 0.15
        ukupno = prvih_100 + dodatne

        st.success("Obračun je uspješno izvršen!")

        st.metric("Ukupan trošak", f"{ukupno:.2f} KM")

        st.write("Detaljan obračun:")
        st.write(f"Prvih 100 stranica: {prvih_100:.2f} KM")
        st.write(
            f"Dodatnih {broj_stranica - 100} stranica: "
            f"{dodatne:.2f} KM"
        )

st.divider()

st.caption("V05 – Aplikacija izrađena u Pythonu i Streamlitu.")

st.markdown ("[Izvorni kod na GitHubu](https://github.com/lajla4444/trosak-stampe-v05)")
