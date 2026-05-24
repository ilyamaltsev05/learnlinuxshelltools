import asyncio

from textual.app import ComposeResult
from textual.screen import Screen
from textual import events, on
from textual.widgets import Header, Collapsible, Button, Static, RichLog
from textual.containers import Center, Vertical, Horizontal, VerticalScroll

from model.tasks import Task, LStask, CDtask, MKDIRtask, RMtask, DIFFtask, LOCATEtask
from model.tasks import TAILtask, HEADtask, CATtask, ECHOtask, GREPtask, EXPORTtask
from model.model import model
from model.progress import mark_solved


TASK_MAP = {
    "ls":     LStask,
    "cd":     CDtask,
    "mkdir":  MKDIRtask,
    "rm":     RMtask,
    "diff":   DIFFtask,
    "locate": LOCATEtask,
    "tail":   TAILtask,
    "head":   HEADtask,
    "cat":    CATtask,
    "echo":   ECHOtask,
    "grep":   GREPtask,
    "export": EXPORTtask,
}


class Menu(Screen):
    CSS_PATH = "menu.tcss"
    ENABLE_COMMAND_PALETTE = False
    TITLE = "Learn Linux shell"

    def compose(self) -> ComposeResult:
        yield Header()
        with Center():
            with VerticalScroll():
                with Vertical(id="menu"):
                    for name in TASK_MAP:
                        with Collapsible(collapsed=True, title=name):
                            yield Button("man", id=f"{name}man")
                            yield Button("problem", id=f"{name}problem")

    def on_mount(self) -> None:
        self.screen.styles.background = "black"

    def on_resize(self) -> None:
        self.refresh()

    def on_key(self, event: events.Key) -> None:
        if event.key == "down":
            self.screen.focus_next()
        elif event.key == "up":
            self.screen.focus_previous()

    @on(Button.Pressed)
    def pressed(self, event: Button.Pressed):
        bid = event.button.id or ""
        for key, cls in TASK_MAP.items():
            if bid == f"{key}man":
                self.app.push_screen(Man(cls()))
                return
            elif bid == f"{key}problem":
                self.app.push_screen(Problem(cls()))
                return


class Man(Screen):
    CSS_PATH = "man.tcss"
    ENABLE_COMMAND_PALETTE = False
    TITLE = ""

    def __init__(self, problem: Task):
        super().__init__()
        self.problem = problem
        self.title = problem.man_title

    def compose(self) -> ComposeResult:
        yield Header()
        with Center():
            yield Static(self.problem.man_text)
        with Horizontal(id="bottom-bar"):
            yield Button("back to menu")
            yield Button("next")

    def on_mount(self) -> None:
        self.screen.styles.background = "black"

    def on_key(self, event: events.Key):
        if event.key == "left":
            self.screen.focus_next()
        if event.key == "right":
            self.screen.focus_previous()

    @on(Button.Pressed)
    def on_button(self, event: Button.Pressed):
        if str(event.button.label) == "back to menu":
            self.app.pop_screen()
        elif str(event.button.label) == "next":
            self.app.push_screen(Problem(self.problem))


class Problem(Screen):
    ENABLE_COMMAND_PALETTE = False
    TITLE = ""
    CSS_PATH = "problem.tcss"

    def __init__(self, problem: Task):
        super().__init__()
        self.prompt = "[green]user@linux:[/green] "
        self.problem = problem
        self.title = problem.task_title
        self.model = model(problem.task_setup, problem.ans_is_text, problem.ans_checker, problem.ans)
        self.current_input = ""
        self.lines = ["Welcome to Learn Linux Shell!", problem.task_text]

    def compose(self) -> ComposeResult:
        yield Header()
        yield RichLog(id="output", wrap=True, markup=True)
        with Horizontal(id="bottom-bar"):
            yield Button("back to menu")
            yield Button("hint")
            yield Button("next")

    def on_mount(self) -> None:
        self.query_one(RichLog).focus()
        self._redraw()

    def _redraw(self) -> None:
        log = self.query_one(RichLog)
        log.clear()
        for line in self.lines:
            log.write(line)
        log.write(self.prompt + self.current_input)

    @on(Button.Pressed)
    def on_pressed(self, event: Button.Pressed):
        if str(event.button.label) == "hint":
            self.lines.append(self.prompt)
            self.lines.append(self.problem.task_hint)
        else:
            self.model.stop()
            while len(self.app.screen_stack) > 2:
                self.app.pop_screen()
        self._redraw()

    async def on_key(self, event: events.Key) -> None:
        if event.key == "down":
            self.screen.focus_next()
        elif event.key == "up":
            self.screen.focus_previous()
        elif event.key == "enter" and not isinstance(self.focused, Button):
            cmd = self.current_input
            self.lines.append(self.prompt + cmd)
            if cmd == "clear":
                self.lines = [self.problem.task_text]
            else:
                res = await asyncio.get_running_loop().run_in_executor(None, self.model.exec, cmd)
                output = res.output.decode("utf-8")
                if output.strip():
                    self.lines.append(output.rstrip())
                if res.exit_code == 0 and output.strip() == "Solved successfully":
                    mark_solved(self.problem.key)
            self.current_input = ""
        elif event.key == "backspace":
            self.current_input = self.current_input[:-1]
        elif event.is_printable:
            self.current_input += event.character
        else:
            return
        self._redraw()

    def on_unmount(self) -> None:
        self.model.stop()
