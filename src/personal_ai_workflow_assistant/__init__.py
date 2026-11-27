"""Personal AI Workflow Assistant — early development (v0.1.0-alpha).

A practical assistant that combines conversational help, browser-based
task execution, document preparation, structured reporting and PDF
generation in a single workflow.
"""

__version__ = "0.1.0a0"
__author__ = "Dfox Agency"

from .assistant import Assistant
from .memory import ConsentMemory

__all__ = ["Assistant", "ConsentMemory", "__version__"]
