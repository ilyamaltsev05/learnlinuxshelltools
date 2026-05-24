from textual.app import App

from view.screens import Menu


class APP(App):
    def on_mount(self) -> None:
        self.push_screen(Menu())


if __name__ == "__main__":
    app = APP()
    app.run()
