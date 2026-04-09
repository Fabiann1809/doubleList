import streamlit as st
from datetime import datetime


class LogPanel:

    # Icons for each operation type
    OPERATION_ICONS = {
        "generate": "&#x1F3B2;",
        "insert_start": "&#x2795;",
        "insert_end": "&#x2795;",
        "insert_position": "&#x2795;",
        "delete": "&#x1F5D1;",
        "substitute": "&#x1F504;",
        "splice": "&#x2702;",
        "search": "&#x1F50D;",
        "traverse_forward": "&rarr;",
        "traverse_backward": "&larr;",
        "clear": "&#x1F9F9;",
    }

    def __init__(self):
        pass

    def render(self, logs: list[dict]) -> None:
        st.markdown("##### 📋 Registro de Operaciones")

        if not logs:
            st.caption("Aún no se han realizado operaciones.")
            return

        # Build scrollable log entries
        entries = ""
        for entry in reversed(logs):
            icon = self.OPERATION_ICONS.get(entry.get("action", ""), "&#x25B6;")
            time_str = entry.get("timestamp", "")
            message = entry.get("message", "")

            entries += (
                '<div style="display:flex;align-items:flex-start;gap:8px;'
                'padding:6px 10px;border-bottom:1px solid #2d374830;font-size:0.82rem;">'
                '<span style="flex-shrink:0;">' + icon + '</span>'
                '<span style="color:#4a5568;flex-shrink:0;font-size:0.72rem;margin-top:2px;">'
                + time_str + '</span>'
                '<span style="color:#cbd5e0;">' + message + '</span>'
                '</div>'
            )

        st.markdown(
            '<div style="background:#0f0f23;border:1px solid #2d3748;border-radius:10px;'
            'max-height:250px;overflow-y:auto;padding:6px 0;">'
            + entries + '</div>',
            unsafe_allow_html=True,
        )

    @staticmethod
    def create_log_entry(action: str, message: str) -> dict:
        return {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "action": action,
            "message": message,
        }
