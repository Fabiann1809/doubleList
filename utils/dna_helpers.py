class DNAHelpers:

    # Color palette for each nucleotide base
    BASE_COLORS = {
        "A": "#2ecc71",  # Emerald green - Adenine
        "T": "#e74c3c",  # Coral red - Thymine
        "C": "#3498db",  # Electric blue - Cytosine
        "G": "#f1c40f",  # Golden yellow - Guanine
    }

    # Complementary base mapping
    COMPLEMENTS = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
    }

    # Full names in Spanish for UI display
    BASE_NAMES_ES = {
        "A": "Adenina",
        "T": "Timina",
        "C": "Citosina",
        "G": "Guanina",
    }

    # Emoji indicators for each base
    BASE_EMOJIS = {
        "A": "🟢",
        "T": "🔴",
        "C": "🔵",
        "G": "🟡",
    }

    @staticmethod
    def get_color(base: str) -> str:
        return DNAHelpers.BASE_COLORS.get(base.upper(), "#95a5a6")

    @staticmethod
    def get_complement(base: str) -> str:
        return DNAHelpers.COMPLEMENTS.get(base.upper(), "?")

    @staticmethod
    def get_name_es(base: str) -> str:
        return DNAHelpers.BASE_NAMES_ES.get(base.upper(), "Desconocido")

    @staticmethod
    def get_emoji(base: str) -> str:
        return DNAHelpers.BASE_EMOJIS.get(base.upper(), "⚪")

    @staticmethod
    def get_text_color(base: str) -> str:
        if base.upper() == "G":
            return "#1a1a2e"
        return "#ffffff"
