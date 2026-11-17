"""
Elnemer AI - Sovereign Enterprise AI & Multi-Agent SDK
Architect: Eng. Mahmoud Bek ElNemer (@ElNeMeR70)
Website: https://elnemer-ai.com
"""

__version__ = "1.0.0"
__author__ = "Eng. Mahmoud Bek ElNemer <tt21913@gmail.com>"

from .agents import Agent, Swarm, Tool
from .nlp import ArabicNLP

__all__ = ["Agent", "Swarm", "Tool", "ArabicNLP"]
