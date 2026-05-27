from app.ui import create_ui

if __name__ == "__main__":
    ui, css = create_ui()
    ui.launch(css=css, ssr_mode=False)
