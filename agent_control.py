
import streamlit as st
from datetime import datetime, timezone


class AgentControlCenter:

    def __init__(self):
        self.agents = {
            "Master Commander": "MASTER",
            "Crypto Intelligence": "CRYPTO",
            "Forex Intelligence": "FOREX",
            "Market Intelligence": "MARKET",
            "News Intelligence": "NEWS",
            "Portfolio Intelligence": "PORTFOLIO",
            "Security Intelligence": "SECURITY",
            "Risk Engine": "RISK"
        }

    def get_agents(self):
        return self.agents

    def get_status(self):
        return {
            "agents": len(self.agents),
            "system": "ONLINE",
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }


def render_agent_control():

    st.title("🧠 CYBER AI COMMAND CENTER")
    st.caption("Master control for all intelligence agents")

    center = AgentControlCenter()

    st.subheader("MASTER COMMANDER")

    command = st.text_area(
        "Give your AI agents instructions",
        placeholder="Example: Analyze BTCUSDT using BOS, FVG and liquidity sweeps."
    )

    language = st.selectbox(
        "Agent language",
        ["Norwegian", "English", "Swedish", "Danish",
         "German", "French", "Spanish", "Arabic",
         "Chinese", "Japanese"]
    )

    if st.button("SEND COMMAND"):
        if command.strip():
            st.session_state["last_command"] = command
            st.session_state["command_language"] = language
            st.success("Instruction saved for agent processing.")
        else:
            st.warning("Enter an instruction first.")

    st.divider()

    st.subheader("AGENT MANAGEMENT")

    for name, agent_id in center.get_agents().items():

        with st.expander(name):
            st.write("Agent ID:", agent_id)

            enabled = st.toggle(
                f"Enable {name}",
                key=f"agent_{agent_id}"
            )

            st.write(
                "Interface status:",
                "ENABLED" if enabled else "DISABLED"
            )

    st.divider()

    st.subheader("SYSTEM STATUS")

    status = center.get_status()

    col1, col2 = st.columns(2)

    col1.metric("Registered agents", status["agents"])
    col2.metric("Control center", status["system"])

    st.caption("Interface controls only. No live orders are sent.")


if __name__ == "__main__":
    render_agent_control()
