import json
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

import streamlit as st

from questions import QUESTIONS

API = "https://en.wikipedia.org/api/rest_v1/page/summary/"
HEADERS = {"User-Agent": "PhysioDiving/1.0 (student project)"}
MODELS = {
    "Muscles": "31b40fd809b14665b93773936d67c52c",
    "Blood vessels": "0caae8f894cc40b69f3f78adf14b9665",
    "Muscle attachments": "5f2a69f2b0cc47c2ab9853cabdea881f",
}


@st.cache_data(ttl=86400, show_spinner="Searching...")
def fetch(term):
    url = API + quote(term.replace(" ", "_"), safe="")
    with urlopen(Request(url, headers=HEADERS), timeout=10) as response:
        return json.load(response)


st.set_page_config(page_title="PhysioDiving", page_icon="🤿")
st.title("🤿 PhysioDiving")
dictionary, structures, practice = st.tabs(["Dictionary", "3D structures", "Questions"])

with dictionary:
    term = st.text_input("Enter a physiology term").strip()
    if term:
        try:
            data = fetch(term)
        except HTTPError as error:
            if error.code == 404:
                st.warning("Term not found. Check the spelling.")
            else:
                st.error(f"Wikipedia returned error {error.code}. Try again later.")
        except OSError:
            st.error("Could not connect to Wikipedia. Try again.")
        else:
            if data.get("type") == "disambiguation":
                st.info("This word has several meanings. Try a more specific term.")
            else:
                st.subheader(data.get("title", term))
                st.write(data.get("extract", "No description available."))
    st.caption("Source: Wikipedia (CC BY-SA). For study only, not medical advice.")

with structures:
    choice = st.selectbox("Choose a system", list(MODELS))
    st.iframe(f"https://sketchfab.com/models/{MODELS[choice]}/embed", height=500)
    st.caption("3D models by Z-Anatomy on Sketchfab (CC BY-SA), based on BodyParts3D.")

with practice:
    topic = st.selectbox("Choose a topic", list(QUESTIONS))
    for number, (question, answer) in enumerate(QUESTIONS[topic], start=1):
        st.markdown(f"**{number}. {question}**")
        with st.expander(f"Show answer {number}"):
            st.write(answer)
