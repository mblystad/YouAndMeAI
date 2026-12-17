import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class StartupTest(unittest.TestCase):
    def test_game_draws_a_frame_when_launched_outside_checkout(self):
        root = Path(__file__).resolve().parents[1]
        runner = '''
import runpy
import sys

import pygame

entrypoint = sys.argv[1]
sys.path.insert(0, sys.argv[2])
flip = pygame.display.flip

def flip_and_quit():
    flip()
    print("First frame rendered", flush=True)
    pygame.event.post(pygame.event.Event(pygame.QUIT))

pygame.display.flip = flip_and_quit
runpy.run_path(entrypoint, run_name="__main__")
'''
        with tempfile.TemporaryDirectory() as cwd:
            result = subprocess.run(
                [sys.executable, "-c", runner, str(root / "main.py"), str(root)],
                cwd=cwd,
                env={**os.environ, "SDL_VIDEODRIVER": "dummy", "SDL_AUDIODRIVER": "dummy"},
                capture_output=True,
                text=True,
                timeout=15,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("First frame rendered", result.stdout)
