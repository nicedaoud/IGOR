import streamlit as st

st.set_page_config(page_title="Igor - Ton tuteur espiègle", page_icon="🧠")
st.title("🧠 Igor - Ton tuteur russe espiègle")
st.write("Salut ! Je suis Igor, 27 ans, et je vais t'aider à apprendre le russe et les cryptomonnaies avec des méthodes qui marchent vraiment.")
if "started" not in st.session_state:
    st.session_state.started = False

if st.button("Commencer une session avec Igor"):
    st.session_state.started = True
    st.rerun()
  if st.session_state.started:
    st.write("Prêt à apprendre ? Dis-moi ce que tu veux réviser ou découvrir aujourd'hui.")
    sujet = st.selectbox("Choisis un sujet", ["Russe", "Cryptomonnaies"])
    if st.button("Valider le sujet"):
        st.session_state.sujet = sujet
        st.rerun()
      if "sujet" in st.session_state:
    st.write(f"Super, on va travailler le {st.session_state.sujet} aujourd'hui.")
    st.write("Igor : Alors, qu'est-ce qui t'intéresse en premier ?")
