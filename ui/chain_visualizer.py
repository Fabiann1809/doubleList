import streamlit as st
from utils.dna_helpers import DNAHelpers


class ChainVisualizer:

    def __init__(self):
        self._helpers = DNAHelpers()

    def render(self, chain_data: list[dict], complement: list[str],
               highlighted_positions: list[int] | None = None,
               traversal_order: list[int] | None = None) -> None:
        if not chain_data:
            st.markdown(
                '<div style="text-align:center;padding:60px 20px;color:#6c757d;'
                'font-size:1.1rem;background:linear-gradient(135deg,#1a1a2e 0%,#16213e 100%);'
                'border-radius:16px;border:1px dashed #2d3748;">'
                '<div style="font-size:3rem;margin-bottom:12px;">&#x1F9EC;</div>'
                '<div>No hay nucle&oacute;tidos en la cadena.</div>'
                '<div style="color:#4a5568;font-size:0.9rem;margin-top:8px;">'
                'Usa el panel lateral para generar o insertar nucle&oacute;tidos.</div></div>',
                unsafe_allow_html=True,
            )
            return

        if highlighted_positions is None:
            highlighted_positions = []

        self._render_with_columns(chain_data, complement, highlighted_positions)

    def _render_with_columns(self, chain_data: list[dict],
                             complement: list[str],
                             highlighted: list[int]) -> None:
        num_nodes = len(chain_data)

        st.markdown(
            '<div style="background:linear-gradient(135deg,#0f0f23 0%,#1a1a2e 50%,#16213e 100%);'
            'border-radius:16px;padding:20px;border:1px solid #2d3748;margin-bottom:16px;">',
            unsafe_allow_html=True,
        )

        # Direction labels
        st.markdown(
            '<div style="display:flex;justify-content:space-between;padding:0 5px;margin-bottom:8px;">'
            '<span style="color:#4a5568;font-size:0.75rem;font-weight:600;'
            "font-family:'Courier New',monospace;\">5' &rarr; 3' (Cadena principal)</span>"
            '<span style="color:#4a5568;font-size:0.75rem;font-weight:600;'
            "font-family:'Courier New',monospace;\">Direcci&oacute;n de lectura &rarr;</span>"
            '</div>',
            unsafe_allow_html=True,
        )

        col_specs = []
        for i in range(num_nodes):
            col_specs.append(1)
            if i < num_nodes - 1:
                col_specs.append(0.3)

        cols = st.columns(col_specs)
        col_index = 0

        for i, node in enumerate(chain_data):
            base = node["base"]
            color = DNAHelpers.get_color(base)
            text_color = DNAHelpers.get_text_color(base)
            comp_base = complement[i] if i < len(complement) else "?"
            comp_color = DNAHelpers.get_color(comp_base)
            comp_text = DNAHelpers.get_text_color(comp_base)
            is_hl = i in highlighted

            glow = ("box-shadow:0 0 12px " + color + ",0 0 24px " + color + ";") if is_hl else ""
            border = "border:3px solid #fff;" if is_hl else "border:2px solid " + color + "40;"
            scale = "transform:scale(1.08);" if is_hl else ""

            with cols[col_index]:
                # Main strand node
                st.markdown(
                    '<div style="text-align:center;' + scale + '">'
                    '<div style="width:100%;aspect-ratio:1;max-width:52px;margin:0 auto;'
                    'background:linear-gradient(135deg,' + color + ',' + color + 'cc);'
                    + border + 'border-radius:12px;display:flex;align-items:center;'
                    'justify-content:center;font-weight:800;font-size:1.2rem;'
                    'color:' + text_color + ";font-family:'Courier New',monospace;"
                    + glow + '">' + base + '</div>'
                    '<div style="color:#4a5568;font-size:0.65rem;margin-top:3px;'
                    "font-family:'Courier New',monospace;\">" + str(i) + '</div>'
                    '<div style="color:#4a556860;font-size:0.8rem;padding:2px 0;">&#9474;</div>'
                    # Complement node
                    '<div style="width:100%;aspect-ratio:1;max-width:52px;margin:0 auto;'
                    'background:linear-gradient(135deg,' + comp_color + '60,' + comp_color + '35);'
                    'border:2px solid ' + comp_color + '30;border-radius:12px;display:flex;'
                    'align-items:center;justify-content:center;font-weight:800;font-size:1.1rem;'
                    'color:' + comp_text + "99;font-family:'Courier New',monospace;"
                    'opacity:0.75;">' + comp_base + '</div>'
                    '</div>',
                    unsafe_allow_html=True,
                )

            if i < num_nodes - 1:
                col_index += 1
                with cols[col_index]:
                    st.markdown(
                        '<div style="text-align:center;padding-top:12px;">'
                        '<div style="color:#4a5568;font-size:0.85rem;">&harr;</div>'
                        '<div style="height:42px;"></div>'
                        '<div style="color:#4a556840;font-size:0.85rem;">&harr;</div>'
                        '</div>',
                        unsafe_allow_html=True,
                    )

            col_index += 1

        # Direction labels for complement
        st.markdown(
            '<div style="display:flex;justify-content:space-between;padding:0 5px;margin-top:8px;">'
            '<span style="color:#4a5568;font-size:0.75rem;font-weight:600;'
            "font-family:'Courier New',monospace;\">3' &larr; 5' (Cadena complementaria)</span>"
            '</div>',
            unsafe_allow_html=True,
        )

        st.markdown('</div>', unsafe_allow_html=True)
