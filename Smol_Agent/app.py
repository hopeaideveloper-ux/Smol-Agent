from agents.smol_agent import create_agent
from config import AGENT_NAME
from metrics import monitor, print_metrics


@monitor()
def run_agent(agent, query):
    return agent.run(query)


def main():
    agent = create_agent()

    print("\n" + "=" * 70)
    print(AGENT_NAME.upper())
    print("=" * 70)

    while True:
        query = input("\nEnter Query: ").strip()

        if query.lower() in {"exit", "quit"}:
            break

        if not query:
            continue

        try:
            result = run_agent(agent, query)

            print(f"\n{result['answer']}")
            print_metrics(result["metrics"])

        except Exception as e:
            print(f"\nAgent Error:\n{e}")


if __name__ == "__main__":
    main()