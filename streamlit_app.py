import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

# Import local agents
from app.agent_product import get_agent as get_product_agent
from app.agent_social import get_agent as get_social_agent

st.set_page_config(page_title="Multi-Agent AI System", layout="centered")
st.title("🤖 Multi-Agent AI System")

tabs = st.tabs(["Product Recommender", "Social Media Generator"])

# ---------------------------
# Product Recommendation Agent
# ---------------------------
with tabs[0]:
    st.header("🛒 Product Recommendation Agent")

    p_q = st.text_input(
        "Describe your preferences (budget, style, category, purpose):",
        key="prod_q"
    )

    if st.button("Recommend Product", key="prod_btn"):
        agent = get_product_agent()
        try:
            if hasattr(agent, "invoke"):
                resp = agent.invoke(p_q)  # ✅ FIXED
                result = resp.get("result", resp)
                st.write(result)
            else:
                st.write(agent.run(p_q))
        except Exception as e:
            st.error(f"Error: {e}")


# ---------------------------
# Social Media Content Agent
# ---------------------------
with tabs[1]:
    st.header("📲 Social Media Content Generator")

    s_q = st.text_area(
        "Enter prompt (e.g., 'Create 10 Instagram captions for a smoothie brand'):",
        key="soc_q"
    )

    if st.button("Generate Content", key="soc_btn"):
        agent = get_social_agent()
        try:
            if hasattr(agent, "invoke"):
                resp = agent.invoke(s_q)  # ✅ FIXED
                result = resp.get("result", resp)
                st.write(result)
            else:
                st.write(agent.run(s_q))
        except Exception as e:
            st.error(f"Error: {e}")


st.markdown("---")
st.caption("If no OPENAI_API_KEY is set, agents will return demo responses.")
