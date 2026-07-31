from agent.workflow import run_agent


def main():

    print("=" * 50)
    print("Lead Generation Agent")
    print("=" * 50)

    prompt = input("\nEnter your search query:\n\n> ")

    run_agent(prompt)


if __name__ == "__main__":
    main()