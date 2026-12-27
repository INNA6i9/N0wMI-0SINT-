import argparse
from .about import print_developer_info
from .agent import run_agent
from .config import CONFIG_FILE, load_config, save_config


def main():
    parser = argparse.ArgumentParser(
        prog="n0wmi",
        description="N0wMI 0SINT - Cross-platform autonomous terminal AI & OSINT agent",
    )
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("info", help="Show developer and founder information")

    cfg_p = sub.add_parser("config", help="Configure BYOK provider and API key")
    cfg_p.add_argument("--provider", default="gemini", choices=["gemini", "openai", "deepseek"])
    cfg_p.add_argument("--key", required=True, help="API key")
    cfg_p.add_argument("--model", default="gemini-2.5-flash")
    cfg_p.add_argument("--base-url", default="")

    run_p = sub.add_parser("run", help="Run an autonomous task")
    run_p.add_argument("task", nargs="+", help="Task prompt")
    run_p.add_argument("--turns", type=int, default=10, help="Max turns")

    args = parser.parse_args()
    cfg = load_config()

    if args.cmd == "info":
        print_developer_info()
    elif args.cmd == "config":
        cfg.update(
            {
                "provider": args.provider,
                "api_key": args.key,
                "model": args.model,
                "base_url": args.base_url,
            }
        )
        save_config(cfg)
        print(f"[+] N0wMI 0SINT config saved -> {CONFIG_FILE}")
    elif args.cmd == "run":
        run_agent(cfg, " ".join(args.task), max_turns=args.turns)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
