import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random

# Seite konfigurieren
st.set_page_config(page_title="Asymptoten-Trainer", layout="centered")

# Session State initialisieren
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'a' not in st.session_state:
    # Initialisierung der Parameter
    st.session_state.a = random.choice([i for i in range(-5, 6) if i != 0])
    st.session_state.b = random.randint(-5, 5)
    st.session_state.c = random.randint(-5, 5)
if 'solved' not in st.session_state:
    st.session_state.solved = False

def neue_aufgabe():
    st.session_state.a = random.choice([i for i in range(-5, 6) if i != 0])
    st.session_state.b = random.randint(-5, 5)
    st.session_state.c = random.randint(-5, 5)
    st.session_state.solved = False

# Titel und Score
st.title("📈 Funktions-Trainer")
st.subheader(f"Erreichte Punkte: {st.session_state.score} / 10")

# Parameter laden
a, b, c = st.session_state.a, st.session_state.b, st.session_state.c
x_luecke = -b

# --- GRAPH ERSTELLEN ---
fig, ax = plt.subplots(figsize=(6, 6))

# Definitionslücke beachten: x1 links der Polstelle, x2 rechts davon
x1 = np.linspace(x_luecke - 12, x_luecke - 0.1, 400)
x2 = np.linspace(x_luecke + 0.1, x_luecke + 12, 400)
y1 = a / (x1 + b) + c
y2 = a / (x2 + b) + c

ax.plot(x1, y1, 'b', linewidth=2.5, label="f(x)")
ax.plot(x2, y2, 'b', linewidth=2.5)

# Koordinatensystem-Design
ax.axhline(0, color='black', linewidth=1.2)
ax.axvline(0, color='black', linewidth=1.2)
ax.grid(True, which='both', linestyle=':', alpha=0.7)

# WICHTIG: Skalierung und Ausschnitt
limit = 8
ax.set_xlim(x_luecke - limit, x_luecke + limit)
ax.set_ylim(c - limit, c + limit)
ax.set_aspect('equal', adjustable='box') # Quadratisches Gitter

# Ticks an Ganzzahlen ausrichten
ax.set_xticks(np.arange(x_luecke - limit, x_luecke + limit + 1, 1))
ax.set_yticks(np.arange(c - limit, c + limit + 1, 1))

st.pyplot(fig)

# --- EINGABEBEREICH ---
st.info("Untersuche den Graphen und bestimme die Parameter:")

col1, col2 = st.columns(2)
with col1:
    ans_x = st.number_input("Senkrechte Asymptote x =", value=0, step=1)
    ans_y = st.number_input("Waagerechte Asymptote y =", value=0, step=1)

with col2:
    ans_sign = st.radio("Vorzeichen von 'a':", ["positiv (+)", "negativ (-)"])

# --- AUSWERTUNG ---
if st.button("Ergebnis prüfen", use_container_width=True):
    # Logik-Check
    correct_sign = "positiv (+)" if a > 0 else "negativ (-)"
    
    if ans_x == -b and ans_y == c and ans_sign == correct_sign:
        if not st.session_state.solved:
            st.session_state.score += 1
            st.session_state.solved = True
        
        st.success(f"Sehr gut! Das ist richtig. (a={a}, b={b}, c={c})")
        
        if st.session_state.score >= 10:
            st.balloons()
            st.success("🎉 Wahnsinn! Du hast 10 Aufgaben gemeistert!")
            # Score wird erst bei "Nächste Aufgabe" nach der 10. zurückgesetzt,
            # damit die Gratulation stehen bleibt.
    else:
        st.error("Das stimmt noch nicht ganz. Schau dir die Polstelle und den waagerechten Verlauf an.")
        if ans_sign != correct_sign:
            st.warning("Hinweis zum Vorzeichen: Liegt der Graph im I. und III. Quadranten (bezogen auf die Asymptoten), ist a positiv.")

if st.button("Nächste Aufgabe ➡️", use_container_width=True):
    if st.session_state.score >= 10 and st.session_state.solved:
        st.session_state.score = 0
    neue_aufgabe()
    st.rerun()