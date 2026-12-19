"""rmf-assess: one entry point for every platform provider.

    rmf-assess aws   [AWS Bedrock AgentCore options]
    rmf-assess azure [Microsoft Foundry options]
"""

from __future__ import annotations

import sys

PROVIDERS = {
    "aws": "AWS Bedrock AgentCore",
    "azure": "Microsoft Foundry",
}


def _usage() -> str:
    lines = ["usage: rmf-assess {" + ",".join(PROVIDERS) + "} [options]", "", "providers:"]
    lines += [f"  {k:<6} {v}" for k, v in PROVIDERS.items()]
    lines += ["", "Run 'rmf-assess <provider> --help' for that provider's options."]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] in ("-h", "--help"):
        print(_usage())
        return 0
    provider, rest = args[0], args[1:]
    if provider == "aws":
        from rmf_assessor.providers.aws.cli import main as aws_main

        return aws_main(rest)
    if provider == "azure":
        from rmf_assessor.providers.azure.assessor import main as azure_main

        return azure_main(rest)
    print(f"unknown provider {provider!r}\n\n{_usage()}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
