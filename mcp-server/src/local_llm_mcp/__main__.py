"""Entry point: the MCP server on stdio, configured from LOCAL_LLM_* environment variables."""

from .config import Config
from .server import create_server


def main() -> None:
    create_server(Config.from_env()).run()


if __name__ == "__main__":
    main()
