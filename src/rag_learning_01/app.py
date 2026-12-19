from datetime import date

import streamlit as st

from rag_learning_01.assistant import create_assistant
from rag_learning_01.config import require_api_key
from rag_learning_01.index import load_vectorstore

EXAMPLE_QUESTIONS = [
    "Do unused sick leaves carry forward to the next year?",
    "How many days of paternity leave do I get?",
    "What is the daily meal allowance when I travel to Mumbai?",
    "How many days a week do I need to be in the office?",
    "What is the stock option vesting schedule?",
]


@st.cache_resource
def get_assistant():
    require_api_key()
    return create_assistant(load_vectorstore())


def render_sidebar() -> date:
    with st.sidebar:
        st.header("Try a question")
        for example in EXAMPLE_QUESTIONS:
            if st.button(example, use_container_width=True):
                st.session_state["question"] = example

        st.header("Pretend today is")
        today = st.date_input("Date", value=date.today())
        st.caption(
            "Move the date to before 1 April 2026 and ask about sick leave or office days "
            "to see a circular switch from in effect to not yet effective."
        )
    return today


def main() -> None:
    st.set_page_config(page_title="PolicyPilot", layout="centered")
    st.title("PolicyPilot")
    st.caption(
        "HR policy assistant demo on synthetic documents from a fictional company. "
        "Newer circulars override older policies once they take effect."
    )

    today = render_sidebar()
    question = st.text_input(
        "Ask about leave, work from home, expenses, conduct or maternity policy", key="question"
    )
    if not question:
        return

    with st.spinner("Searching the policies..."):
        answer = get_assistant().ask(question, today=today)

    st.markdown(answer.text)
    with st.expander("Sources used"):
        for label in answer.sources:
            st.text(label)


main()
