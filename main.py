"""
DNA Chain Simulator — Entry Point.
Launches the Streamlit application for DNA chain visualization and manipulation.
"""

from ui.app_controller import AppController


def main():
    """Application entry point."""
    app = AppController()
    app.run()


if __name__ == "__main__":
    main()
