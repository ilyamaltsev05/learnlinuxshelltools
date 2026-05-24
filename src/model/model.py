from typing import Sequence, Any, List
from docker.models.containers import ExecResult
import docker


class model():
    def __init__(self, setup_commands: Sequence[str], answer_is_text: bool, answer_checker: List[str], answer: Any):
        self.state = "/tmp/.state.sh"
        self.answer_is_text = answer_is_text
        self.answer_checker = answer_checker
        self.answer = answer
        client = docker.from_env()
        self.container = client.containers.run(
            "debian:stable-slim", init=True, tty=True, detach=True
        )
        self.container.exec_run(f"bash -c 'echo \"cd /\" > {self.state}'")

        for cmd in setup_commands:
            result = self._run(cmd)
            if result.exit_code != 0:
                print("Setup failed:", result.output.decode())
                self.stop()
                break

    def _run(self, command: str) -> ExecResult:
        full = (
            f"source {self.state} 2>/dev/null;"
            f"{command};"
            f"EXIT=$?;"
            f"echo \"cd $(pwd)\" > {self.state};"
            f"declare -px >> {self.state};"
            f"exit $EXIT"
        )
        if self.container:
            return self.container.exec_run(["bash", "-c", full])
        else:
            return ExecResult(-1, "unexpected error")

    def exec(self, command: str) -> ExecResult:
        parts = command.split()
        if len(parts) > 0 and parts[0] == "answer":
            if self.answer_is_text:
                if len(parts) > 1 and " ".join(parts[1:]) == self.answer:
                    return ExecResult(0, b"Solved successfully")
                else:
                    return ExecResult(1, b"Wrong answer!")
            else:
                res = ExecResult(0, "")
                for cmd in self.answer_checker:
                    res = self._run(cmd)
                if res.output.decode().rstrip() == self.answer:
                    return ExecResult(0, b"Solved successfully")
                else:
                    return ExecResult(1, b"Wrong answer!")

        return self._run(command) if len(command.split()) > 0 else ExecResult(0, b"")

    def stop(self) -> None:
        if self.container:
            self.container.remove(force=True)
            self.container = None
