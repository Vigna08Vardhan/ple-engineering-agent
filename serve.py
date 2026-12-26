"""PLE WebSocket server entry point."""
import taskbridge
from harness import solve

if __name__ == "__main__":
    taskbridge.run(solve)
