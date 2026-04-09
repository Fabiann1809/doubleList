import streamlit as st
from models.dna_chain import DNAChain
from ui.sidebar_panel import SidebarPanel
from ui.chain_visualizer import ChainVisualizer
from ui.info_panel import InfoPanel
from ui.log_panel import LogPanel
from utils.dna_helpers import DNAHelpers

class AppController:

    def __init__(self):
        self._initialize_session_state()
        self._chain: DNAChain = st.session_state.dna_chain
        self._sidebar = SidebarPanel(self._chain)
        self._visualizer = ChainVisualizer()
        self._info_panel = InfoPanel(self._chain)
        self._log_panel = LogPanel()

    def run(self) -> None:
        self._configure_page()
        self._apply_custom_theme()

        # ── Sidebar: get user action ──
        action = self._sidebar.render()

        # ── Process action ──
        if action is not None:
            self._handle_action(action)

        # ── Main content area ──
        self._render_header()

        # ── Chain Visualization ──
        chain_data = self._chain.to_dict_list()
        complement = self._chain.get_complement()
        highlighted = st.session_state.get("highlighted_positions", [])
        traversal = st.session_state.get("traversal_order", None)

        self._visualizer.render(chain_data, complement, highlighted, traversal)

        # ── Info Panel ──
        self._info_panel.render()

        # ── Traversal Result ──
        self._render_traversal_result()

        # ── Search Result ──
        self._render_search_result()

        # ── Log Panel ──
        st.divider()
        self._log_panel.render(st.session_state.operation_logs)

    def _configure_page(self) -> None:
        st.set_page_config(
            page_title="Simulador de Cadena de ADN",
            page_icon="🧬",
            layout="wide",
            initial_sidebar_state="expanded",
        )

    def _apply_custom_theme(self) -> None:
        st.markdown(
            """
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

                /* Global dark theme */
                .stApp {
                    background: linear-gradient(180deg, #0a0a1a 0%, #0f0f23 50%, #1a1a2e 100%);
                    font-family: 'Inter', sans-serif;
                }

                /* Sidebar styling */
                section[data-testid="stSidebar"] {
                    background: linear-gradient(180deg, #0d0d1f 0%, #141428 100%);
                    border-right: 1px solid #2d374850;
                }

                section[data-testid="stSidebar"] .stMarkdown h5 {
                    color: #a0aec0;
                    font-size: 0.85rem;
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                }

                /* Button styles */
                .stButton > button {
                    background: linear-gradient(135deg, #2d3748 0%, #1a202c 100%);
                    border: 1px solid #4a5568;
                    color: #e2e8f0;
                    border-radius: 8px;
                    font-weight: 600;
                    transition: all 0.3s ease;
                }

                .stButton > button:hover {
                    background: linear-gradient(135deg, #4a5568 0%, #2d3748 100%);
                    border-color: #718096;
                    transform: translateY(-1px);
                    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
                }

                /* Metric styles */
                [data-testid="stMetric"] {
                    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                    border: 1px solid #2d3748;
                    padding: 12px 16px;
                    border-radius: 12px;
                }

                [data-testid="stMetricValue"] {
                    font-size: 1.3rem !important;
                    color: #e2e8f0 !important;
                }

                /* Divider */
                hr {
                    border-color: #2d374840 !important;
                }

                /* Input fields */
                .stNumberInput input, .stTextInput input {
                    background-color: #1a1a2e !important;
                    border-color: #2d3748 !important;
                    color: #e2e8f0 !important;
                    border-radius: 8px !important;
                }

                /* Select box */
                .stSelectbox > div > div {
                    background-color: #1a1a2e !important;
                    border-color: #2d3748 !important;
                }

                /* Header area */
                header[data-testid="stHeader"] {
                    background: transparent !important;
                }
            </style>
            """,
            unsafe_allow_html=True,
        )

    def _initialize_session_state(self) -> None:
        if "dna_chain" not in st.session_state:
            st.session_state.dna_chain = DNAChain()

        if "operation_logs" not in st.session_state:
            st.session_state.operation_logs = []

        if "highlighted_positions" not in st.session_state:
            st.session_state.highlighted_positions = []

        if "traversal_order" not in st.session_state:
            st.session_state.traversal_order = None

        if "traversal_result" not in st.session_state:
            st.session_state.traversal_result = None

        if "search_result" not in st.session_state:
            st.session_state.search_result = None

    def _add_log(self, action: str, message: str) -> None:
        entry = LogPanel.create_log_entry(action, message)
        st.session_state.operation_logs.append(entry)

    def _clear_highlights(self) -> None:
        st.session_state.highlighted_positions = []
        st.session_state.traversal_order = None
        st.session_state.traversal_result = None
        st.session_state.search_result = None

    def _handle_action(self, action: dict) -> None:
        action_type = action["action"]
        self._clear_highlights()

        try:
            if action_type == "generate":
                self._action_generate(action["length"])

            elif action_type == "insert_start":
                self._action_insert_start(action["base"])

            elif action_type == "insert_end":
                self._action_insert_end(action["base"])

            elif action_type == "insert_position":
                self._action_insert_at_position(action["position"], action["base"])

            elif action_type == "delete":
                self._action_delete(action["position"])

            elif action_type == "substitute":
                self._action_substitute(action["position"], action["base"])

            elif action_type == "splice":
                self._action_splice(action["start"], action["end"])

            elif action_type == "search":
                self._action_search(action["pattern"])

            elif action_type == "traverse_forward":
                self._action_traverse_forward()

            elif action_type == "traverse_backward":
                self._action_traverse_backward()

            elif action_type == "clear":
                self._action_clear()

        except (IndexError, ValueError) as e:
            st.error(f"⚠️ Error: {e}")

    def _action_generate(self, length: int) -> None:
        self._chain.generate_random(length)
        self._add_log(
            "generate",
            f"Cadena aleatoria generada con {length} nucleótidos: "
            f"{self._chain.to_sequence()}",
        )

    def _action_insert_start(self, base: str) -> None:
        name = DNAHelpers.get_name_es(base)
        self._chain.insert_at_start(base)
        self._add_log(
            "insert_start",
            f"Insertado {base} ({name}) al inicio de la cadena.",
        )

    def _action_insert_end(self, base: str) -> None:
        name = DNAHelpers.get_name_es(base)
        self._chain.insert_at_end(base)
        self._add_log(
            "insert_end",
            f"Insertado {base} ({name}) al final de la cadena.",
        )

    def _action_insert_at_position(self, position: int, base: str) -> None:
        name = DNAHelpers.get_name_es(base)
        self._chain.insert_at_position(position, base)
        self._add_log(
            "insert_position",
            f"Insertado {base} ({name}) en la posición {position}.",
        )

    def _action_delete(self, position: int) -> None:
        deleted = self._chain.delete_at_position(position)
        name = DNAHelpers.get_name_es(deleted)
        self._add_log(
            "delete",
            f"Eliminado {deleted} ({name}) de la posición {position}.",
        )

    def _action_substitute(self, position: int, new_base: str) -> None:
        old_base = self._chain.substitute(position, new_base)
        old_name = DNAHelpers.get_name_es(old_base)
        new_name = DNAHelpers.get_name_es(new_base)
        self._add_log(
            "substitute",
            f"Mutación en posición {position}: "
            f"{old_base} ({old_name}) → {new_base} ({new_name}).",
        )

    def _action_splice(self, start: int, end: int) -> None:
        removed = self._chain.splice(start, end)
        removed_str = "".join(removed)
        self._add_log(
            "splice",
            f"Empalme: eliminados {len(removed)} nucleótidos [{start}–{end}]: "
            f"{removed_str}.",
        )

    def _action_search(self, pattern: str) -> None:
        positions = self._chain.search_pattern(pattern)

        if positions:
            # Highlight all matching positions
            all_highlighted = []
            for pos in positions:
                all_highlighted.extend(range(pos, pos + len(pattern)))
            st.session_state.highlighted_positions = all_highlighted
            st.session_state.search_result = {
                "pattern": pattern,
                "positions": positions,
                "found": True,
            }
            self._add_log(
                "search",
                f'Patrón "{pattern}" encontrado en '
                f'{len(positions)} posición(es): {positions}.',
            )
        else:
            st.session_state.search_result = {
                "pattern": pattern,
                "positions": [],
                "found": False,
            }
            self._add_log(
                "search",
                f'Patrón "{pattern}" no encontrado en la cadena.',
            )

    def _action_traverse_forward(self) -> None:
        result = self._chain.traverse_forward()
        st.session_state.traversal_order = list(range(self._chain.size))
        st.session_state.traversal_result = {
            "direction": "forward",
            "sequence": result,
        }
        self._add_log(
            "traverse_forward",
            f"Recorrido 5'→3': {''.join(result)}",
        )

    def _action_traverse_backward(self) -> None:
        result = self._chain.traverse_backward()
        st.session_state.traversal_order = list(
            range(self._chain.size - 1, -1, -1)
        )
        st.session_state.traversal_result = {
            "direction": "backward",
            "sequence": result,
        }
        self._add_log(
            "traverse_backward",
            f"Recorrido 3'→5': {''.join(result)}",
        )

    def _action_clear(self) -> None:
        self._chain.clear()
        self._add_log("clear", "Cadena limpiada completamente.")

    def _render_header(self) -> None:
        st.markdown(
            '<div style="text-align:center;padding:10px 0 24px 0;">'
            '<h1 style="font-size:2.2rem;font-weight:800;margin:0;'
            'background:linear-gradient(135deg,#2ecc71,#3498db,#f1c40f,#e74c3c);'
            '-webkit-background-clip:text;-webkit-text-fill-color:transparent;'
            'background-clip:text;">&#x1F9EC; Simulador de Cadena de ADN</h1>'
            '<p style="color:#718096;font-size:0.95rem;margin:4px 0 0 0;">'
            'Secuenciaci&oacute;n, mutaciones, empalmes y an&aacute;lisis de patrones</p></div>',
            unsafe_allow_html=True,
        )

    def _render_traversal_result(self) -> None:
        """Render the traversal result if available."""
        result = st.session_state.get("traversal_result")
        if result is None:
            return

        direction = result["direction"]
        sequence = result["sequence"]

        if direction == "forward":
            label = "5' &rarr; 3' (Adelante)"
            icon = "&rarr;"
        else:
            label = "3' &rarr; 5' (Atr&aacute;s)"
            icon = "&larr;"

        colored_seq = ""
        for base in sequence:
            color = DNAHelpers.get_color(base)
            colored_seq += ('<span style="color:' + color
                           + ';font-weight:700;">' + base + '</span> ' + icon + ' ')
        # Remove trailing icon
        if colored_seq.endswith(icon + ' '):
            colored_seq = colored_seq[:-(len(icon) + 2)]

        st.markdown(
            '<div style="background:#1a1a2e;border:1px solid #2d3748;'
            'border-radius:10px;padding:14px 18px;margin:10px 0;">'
            '<span style="color:#718096;font-size:0.8rem;">'
            '&harr; Recorrido ' + label + '</span><br>'
            '<span style="font-family:\'Courier New\',monospace;font-size:1rem;">'
            + colored_seq + '</span></div>',
            unsafe_allow_html=True,
        )

    def _render_search_result(self) -> None:
        """Render the search result if available."""
        result = st.session_state.get("search_result")
        if result is None:
            return

        pattern = result["pattern"]
        found = result["found"]
        positions = result["positions"]

        if found:
            st.success(
                f'🔍 Patrón **"{pattern}"** encontrado en '
                f'{len(positions)} posición(es): **{positions}**'
            )
        else:
            st.warning(f'🔍 Patrón **"{pattern}"** no fue encontrado en la cadena.')
