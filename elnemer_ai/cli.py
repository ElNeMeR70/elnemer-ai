"""
Command line interface for elnemer-ai
"""
import sys
from .nlp import ArabicNLP
from .agents import Agent, Swarm

def main():
    args = sys.argv[1:]
    if not args or args[0] in ["--help", "-h"]:
        print("⚡ elnemer-ai CLI v1.0.0 — by Eng. Mahmoud Bek ElNemer")
        print("Usage:")
        print("  elnemer-ai nlp strip <arabic-text>")
        print("  elnemer-ai nlp jummal <arabic-text>")
        print("  elnemer-ai swarm test")
        return

    cmd = args[0]
    if cmd == "nlp":
        sub = args[1] if len(args) > 1 else ""
        text = " ".join(args[2:])
        if sub == "strip":
            print(ArabicNLP.strip_tashkeel(text))
        elif sub == "jummal":
            print(f"Jummal value: {ArabicNLP.jummal_value(text)}")
        else:
            print("Unknown nlp subcommand.")
    elif cmd == "swarm":
        s = Swarm()
        s.add_agent(Agent("Scout", "Analyzer"))
        s.add_agent(Agent("Executor", "Coder"))
        res = s.broadcast("Initialize baseline check")
        for r in res:
            print(f"[{r['agent']}] {r['output']}")
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()
