
import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="Trošak štampe - V05",
    page_icon="🖨️",
    layout="centered"
)

# Povezivanje sa Supabase bazom
try:
    db = create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )
except Exception as e:
    st.error(f"Greška prilikom povezivanja sa bazom: {e}")
    st.stop()


# Naslov aplikacije
st.title("🖨️ Kalkulator troška štampe")
st.subheader("V05 – Trošak štampe")

st.write(
    "Izračunajte cijenu štampe na osnovu "
    "unesenog broja stranica."
)

st.info(
    "Prvih 100 stranica košta 0,20 KM po stranici. "
    "Svaka naredna stranica košta 0,15 KM."
)


# Čuvanje podataka tokom rada aplikacije
if "obracun_v05" not in st.session_state:
    st.session_state.obracun_v05 = None

if "sacuvan_v05" not in st.session_state:
    st.session_state.sacuvan_v05 = False


# Unos broja stranica
broj_stranica = st.number_input(
    "Unesite broj stranica:",
    min_value=0,
    value=150,
    step=1,
    format="%d"
)


# Izračunavanje troška
if st.button("Izračunaj trošak", type="primary"):

    if broj_stranica <= 0:
        st.session_state.obracun_v05 = None
        st.session_state.sacuvan_v05 = False
        st.error("Broj stranica mora biti veći od 0.")

    else:
        if broj_stranica <= 100:
            ukupno = broj_stranica * 0.20
        else:
            ukupno = 100 * 0.20 + (broj_stranica - 100) * 0.15

        st.session_state.obracun_v05 = {
            "broj_stranica": int(broj_stranica),
            "ukupno": round(ukupno, 2)
        }

        st.session_state.sacuvan_v05 = False


# Prikaz rezultata
if st.session_state.obracun_v05 is not None:

    broj = st.session_state.obracun_v05["broj_stranica"]
    ukupno = st.session_state.obracun_v05["ukupno"]

    st.success("Obračun je uspješno izvršen!")

    st.metric(
        "Ukupan trošak štampe",
        f"{ukupno:.2f} KM"
    )

    if broj <= 100:
        st.write(
            f"{broj} stranica × 0,20 KM = {ukupno:.2f} KM"
        )
    else:
        st.write("Detaljan obračun:")
        st.write("Prvih 100 stranica: 20,00 KM")
        st.write(
            f"Dodatnih {broj - 100} stranica: "
            f"{(broj - 100) * 0.15:.2f} KM"
        )

    # Spremanje obračuna u Supabase
    if st.button(
        "Sačuvaj obračun",
        disabled=st.session_state.sacuvan_v05
    ):

        try:
            odgovor = db.table("obracuni").insert({
                "varijanta": "V05",
                "ulazi": {
                    "broj_stranica": broj
                },
                "rezultati": {
                    "trosak_stampe": ukupno
                }
            }).execute()

            st.session_state.sacuvan_v05 = True
            st.success("Obračun je uspješno sačuvan u bazu!")

        except Exception as e:
            st.error(f"Greška prilikom spremanja: {e}")


# Historija obračuna
st.divider()
st.subheader("📋 Historija obračuna")

try:
    zapisi = (
        db.table("obracuni")
        .select("*")
        .eq("varijanta", "V05")
        .order("created_at", desc=True)
        .limit(20)
        .execute()
        .data
    )

    if zapisi:
        prikaz = []

        for zapis in zapisi:
            prikaz.append({
                "Datum i vrijeme": zapis["created_at"],
                "Broj stranica": zapis["ulazi"]["broj_stranica"],
                "Trošak (KM)": zapis["rezultati"]["trosak_stampe"]
            })

        st.dataframe(
            prikaz,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Još nema sačuvanih obračuna.")

except Exception as e:
    st.error(f"Greška prilikom učitavanja historije: {e}")


# Dodatne informacije
st.divider()

st.caption(
    "V05 – Aplikacija izrađena u Pythonu, "
    "Streamlitu i Supabaseu."
)
