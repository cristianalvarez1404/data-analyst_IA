from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.syntax import Syntax
from rich.text import Text

console = Console()

def show_welcome():
  console.print(Panel("Ask anything about the store."))
