"""Client-side reference state machine. Only the host can enforce deadlines."""
from dataclasses import dataclass


@dataclass
class Route:
    stage: str = 'attach'
    pending: bool = False
    blocked: bool = False

    def begin(self, stage):
        if self.blocked or self.pending or stage != self.stage or stage == 'ready':
            raise RuntimeError('probe unavailable')
        self.pending = True

    def finish(self, result):
        if not self.pending:
            raise RuntimeError('no pending probe')
        self.pending = False
        if result == 'ok':
            self.stage = 'initialize' if self.stage == 'attach' else 'ready'
        else:
            self.blocked = True
