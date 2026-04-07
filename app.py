import streamlit as st
from llm_engine import generate_all_answers


def initialize_session() -> None:
    """Initialize Streamlit session state variables."""
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "responses" not in st.session_state:
        st.session_state.responses = {}
    if "selected_option" not in st.session_state:
        st.session_state.selected_option = "ReAct"


def clear_history() -> None:
    """Clear chat history and response state."""
    st.session_state.chat_history = []
    st.session_state.responses = {}
    st.session_state.selected_option = "ReAct"


def update_chat_history(query: str, choice: str, answer: str) -> None:
    """Save or refresh the current query and selected answer in chat history."""
    entry = {
        "question": query,
        "choice": choice,
        "answer": answer,
    }
    if st.session_state.chat_history and st.session_state.chat_history[-1]["question"] == query:
        st.session_state.chat_history[-1] = entry
    else:
        st.session_state.chat_history.append(entry)


def main() -> None:
    """Render the Streamlit UI for the chatbot."""
    st.set_page_config(page_title="Customer Support Reasoning Chatbot", page_icon="💬")
    st.title("Customer Support Reasoning Chatbot")
    st.write(
        "This demo generates three support responses using ReAct, Chain of Thought, and Self Reflection reasoning. "
        "Choose the best answer to display as the final result."
    )

    initialize_session()

    query = st.text_input("Ask question")

    button_col1, button_col2 = st.columns([3, 1])
    with button_col1:
        generate_button = st.button("Generate Responses")
    with button_col2:
        clear_button = st.button("Clear chat")

    if clear_button:
        clear_history()
        st.success("Chat history cleared.")

    if generate_button:
        if not query.strip():
            st.warning("Please enter a question before generating responses.")
        else:
            with st.spinner("Generating responses..."):
                try:
                    st.session_state.responses = generate_all_answers(query)
                    st.session_state.selected_option = "ReAct"
                except Exception as error:
                    st.error(f"Response generation failed: {error}")
                    st.session_state.responses = {}

    if st.session_state.responses:
        st.markdown("---")
        with st.expander("ReAct ⚙️"):
            st.write(st.session_state.responses.get("ReAct", "No ReAct response available."))

        with st.expander("Chain of Thought 🧠"):
            st.write(st.session_state.responses.get("Chain of Thought", "No Chain of Thought response available."))

        with st.expander("Self Reflection 🔍"):
            st.write(st.session_state.responses.get("Self Reflection", "No Self Reflection response available."))

        choice = st.radio(
            "Choose best response",
            ["ReAct", "Chain of Thought", "Self Reflection"],
            index=["ReAct", "Chain of Thought", "Self Reflection"].index(st.session_state.selected_option),
            key="selected_option",
        )

        final_text = st.session_state.responses.get(choice, "No response selected.")
        st.success(final_text)
        update_chat_history(query, choice, final_text)

    if st.session_state.chat_history:
        with st.sidebar:
            st.header("Chat History")
            for entry in reversed(st.session_state.chat_history):
                st.markdown(f"**Q:** {entry['question']}")
                st.markdown(f"**Selected:** {entry['choice']}")
                st.markdown(f"**Answer:** {entry['answer']}")
                st.markdown("---")


if __name__ == "__main__":
    main()
