import streamlit as st
from models.dna_chain import DNAChain
from utils.dna_helpers import DNAHelpers


class InfoPanel:

    def __init__(self, chain: DNAChain):
        self._chain = chain

    def render(self) -> None:
        if self._chain.is_empty:
            return

        # ── Metrics Row ──
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Tamaño", f"{self._chain.size} nt")

        with col2:
            head_base = self._chain.head.base if self._chain.head else "—"
            head_name = DNAHelpers.get_name_es(head_base) if head_base != "—" else "—"
            st.metric(
                "Inicio (Head)",
                f"{DNAHelpers.get_emoji(head_base)} {head_base}",
                delta=head_name,
                delta_color="off",
            )

        with col3:
            tail_base = self._chain.tail.base if self._chain.tail else "—"
            tail_name = DNAHelpers.get_name_es(tail_base) if tail_base != "—" else "—"
            st.metric(
                "Final (Tail)",
                f"{DNAHelpers.get_emoji(tail_base)} {tail_base}",
                delta=tail_name,
                delta_color="off",
            )

        with col4:
            gc_content = self._calculate_gc_content()
            st.metric("Contenido GC", f"{gc_content:.1f}%")

        # ── Sequences ──
        col_seq, col_comp = st.columns(2)

        with col_seq:
            sequence = self._chain.to_sequence()
            colored = self._colorize_sequence(sequence)
            st.markdown(
                '<div style="background:#1a1a2e;border:1px solid #2d3748;border-radius:8px;'
                'padding:12px 16px;font-family:\'Courier New\',monospace;font-size:0.9rem;'
                'color:#e2e8f0;word-break:break-all;">'
                '<span style="color:#718096;font-size:0.75rem;">Secuencia 5\'&rarr;3\'</span><br>'
                '<strong>' + colored + '</strong></div>',
                unsafe_allow_html=True,
            )

        with col_comp:
            complement = "".join(self._chain.get_complement())
            colored_comp = self._colorize_sequence(complement)
            st.markdown(
                '<div style="background:#1a1a2e;border:1px solid #2d3748;border-radius:8px;'
                'padding:12px 16px;font-family:\'Courier New\',monospace;font-size:0.9rem;'
                'color:#e2e8f0;word-break:break-all;opacity:0.8;">'
                '<span style="color:#718096;font-size:0.75rem;">Complemento 3\'&rarr;5\'</span><br>'
                '<strong>' + colored_comp + '</strong></div>',
                unsafe_allow_html=True,
            )

        # ── Base Counts ──
        counts = self._chain.count_bases()
        total = max(self._chain.size, 1)

        cols = st.columns(4)
        for i, (base, count) in enumerate(counts.items()):
            with cols[i]:
                color = DNAHelpers.get_color(base)
                emoji = DNAHelpers.get_emoji(base)
                name = DNAHelpers.get_name_es(base)
                pct = (count / total) * 100

                st.markdown(
                    '<div style="background:' + color + '15;border:1px solid ' + color + '40;'
                    'border-radius:8px;padding:10px 12px;text-align:center;">'
                    '<div style="font-size:1.5rem;">' + emoji + '</div>'
                    '<div style="color:' + color + ';font-weight:700;font-size:1.3rem;">'
                    + str(count) + '</div>'
                    '<div style="color:#718096;font-size:0.75rem;">'
                    + name + ' (' + f"{pct:.0f}" + '%)</div></div>',
                    unsafe_allow_html=True,
                )

    def _colorize_sequence(self, sequence: str) -> str:
        colored = ""
        for char in sequence:
            color = DNAHelpers.get_color(char)
            colored += '<span style="color:' + color + ';">' + char + '</span>'
        return colored

    def _calculate_gc_content(self) -> float:
        if self._chain.is_empty:
            return 0.0
        counts = self._chain.count_bases()
        gc = counts.get("G", 0) + counts.get("C", 0)
        return (gc / self._chain.size) * 100
