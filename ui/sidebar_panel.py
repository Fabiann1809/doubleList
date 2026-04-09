import streamlit as st
from models.dna_chain import DNAChain


class SidebarPanel:

    BASE_OPTIONS = ["A", "T", "C", "G"]
    BASE_LABELS = {
        "A": "A — Adenina",
        "T": "T — Timina",
        "C": "C — Citosina",
        "G": "G — Guanina",
    }

    def __init__(self, chain: DNAChain):
        self._chain = chain

    def render(self) -> dict | None:
        with st.sidebar:
            st.markdown(
                """
                <div style="text-align: center; padding: 10px 0 20px 0;">
                    <span style="font-size: 2.5rem;">🧬</span>
                    <h2 style="margin: 4px 0 0 0; color: #e2e8f0;">
                        Simulador ADN
                    </h2>
                    <p style="color: #718096; font-size: 0.85rem; margin: 0;">
                        Panel de Control
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.divider()

            # ── Generate Random Chain ──
            action = self._render_generate_section()
            if action:
                return action

            st.divider()

            # ── Insert Nucleotide ──
            action = self._render_insert_section()
            if action:
                return action

            st.divider()

            # ── Delete Nucleotide ──
            action = self._render_delete_section()
            if action:
                return action

            st.divider()

            # ── Substitute (Mutate) ──
            action = self._render_substitute_section()
            if action:
                return action

            st.divider()

            # ── Splice ──
            action = self._render_splice_section()
            if action:
                return action

            st.divider()

            # ── Search Pattern ──
            action = self._render_search_section()
            if action:
                return action

            st.divider()

            # ── Traverse ──
            action = self._render_traverse_section()
            if action:
                return action

            st.divider()

            # ── Clear Chain ──
            action = self._render_clear_section()
            if action:
                return action

        return None

    def _render_generate_section(self) -> dict | None:
        st.markdown("##### 🎲 Generar Cadena Aleatoria")
        length = st.number_input(
            "Longitud de la cadena",
            min_value=1,
            max_value=50,
            value=8,
            step=1,
            key="gen_length",
        )
        if st.button("🎲 Generar", key="btn_generate", use_container_width=True):
            return {"action": "generate", "length": int(length)}
        return None

    def _render_insert_section(self) -> dict | None:
        st.markdown("##### ➕ Insertar Nucleótido")

        base = st.selectbox(
            "Base",
            options=self.BASE_OPTIONS,
            format_func=lambda x: self.BASE_LABELS[x],
            key="insert_base",
        )

        insert_mode = st.radio(
            "Posición de inserción",
            options=["Inicio", "Final", "Posición específica"],
            key="insert_mode",
            horizontal=True,
        )

        position = None
        if insert_mode == "Posición específica":
            max_pos = max(self._chain.size, 0)
            position = st.number_input(
                "Posición (índice)",
                min_value=0,
                max_value=max_pos,
                value=0,
                step=1,
                key="insert_position",
            )

        if st.button("➕ Insertar", key="btn_insert", use_container_width=True):
            if insert_mode == "Inicio":
                return {"action": "insert_start", "base": base}
            elif insert_mode == "Final":
                return {"action": "insert_end", "base": base}
            else:
                return {
                    "action": "insert_position",
                    "base": base,
                    "position": int(position),
                }
        return None

    def _render_delete_section(self) -> dict | None:
        st.markdown("##### 🗑️ Eliminar Nucleótido")

        if self._chain.is_empty:
            st.caption("La cadena está vacía.")
            return None

        max_pos = max(self._chain.size - 1, 0)
        position = st.number_input(
            "Posición a eliminar",
            min_value=0,
            max_value=max_pos,
            value=0,
            step=1,
            key="delete_position",
        )

        if st.button("🗑️ Eliminar", key="btn_delete", use_container_width=True):
            return {"action": "delete", "position": int(position)}
        return None

    def _render_substitute_section(self) -> dict | None:
        st.markdown("##### 🔄 Mutación (Sustitución)")

        if self._chain.is_empty:
            st.caption("La cadena está vacía.")
            return None

        max_pos = max(self._chain.size - 1, 0)
        position = st.number_input(
            "Posición a mutar",
            min_value=0,
            max_value=max_pos,
            value=0,
            step=1,
            key="sub_position",
        )

        new_base = st.selectbox(
            "Nueva base",
            options=self.BASE_OPTIONS,
            format_func=lambda x: self.BASE_LABELS[x],
            key="sub_base",
        )

        if st.button("🔄 Mutar", key="btn_substitute", use_container_width=True):
            return {
                "action": "substitute",
                "position": int(position),
                "base": new_base,
            }
        return None

    def _render_splice_section(self) -> dict | None:
        st.markdown("##### ✂️ Empalme (Splice)")

        if self._chain.size < 2:
            st.caption("Se necesitan al menos 2 nucleótidos.")
            return None

        max_pos = max(self._chain.size - 1, 0)
        col1, col2 = st.columns(2)

        with col1:
            start = st.number_input(
                "Desde",
                min_value=0,
                max_value=max_pos,
                value=0,
                step=1,
                key="splice_start",
            )
        with col2:
            end = st.number_input(
                "Hasta",
                min_value=0,
                max_value=max_pos,
                value=min(1, max_pos),
                step=1,
                key="splice_end",
            )

        if st.button("✂️ Cortar", key="btn_splice", use_container_width=True):
            return {
                "action": "splice",
                "start": int(start),
                "end": int(end),
            }
        return None

    def _render_search_section(self) -> dict | None:
        st.markdown("##### 🔍 Buscar Patrón")

        if self._chain.is_empty:
            st.caption("La cadena está vacía.")
            return None

        pattern = st.text_input(
            "Patrón a buscar (ej: ATG, GATTACA)",
            key="search_pattern",
            max_chars=20,
        ).upper().strip()

        if st.button("🔍 Buscar", key="btn_search", use_container_width=True):
            if pattern:
                return {"action": "search", "pattern": pattern}
            else:
                st.warning("Ingresa un patrón para buscar.")
        return None

    def _render_traverse_section(self) -> dict | None:
        st.markdown("##### ↔️ Recorrer Cadena")

        if self._chain.is_empty:
            st.caption("La cadena está vacía.")
            return None

        col1, col2 = st.columns(2)
        with col1:
            if st.button("→ Adelante", key="btn_forward", use_container_width=True):
                return {"action": "traverse_forward"}
        with col2:
            if st.button("← Atrás", key="btn_backward", use_container_width=True):
                return {"action": "traverse_backward"}
        return None

    def _render_clear_section(self) -> dict | None:
        if st.button(
            "🧹 Limpiar Cadena", key="btn_clear", use_container_width=True
        ):
            return {"action": "clear"}
        return None
