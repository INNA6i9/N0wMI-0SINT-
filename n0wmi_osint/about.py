DEVELOPER_INFO = {
    "tool": "N0wMI 0SINT",
    "organization": "0SINT C0DEX-INDU [6-I-9] INDUSTRY'S",
    "founder": "N0Y0N",
    "aliases": ["YIIB6I9", "Cqcpzxllc"],
    "role": "Founder & Developer",
}


def print_developer_info() -> None:
    aliases = ", ".join(DEVELOPER_INFO["aliases"])
    print("==============================================")
    print(f"Tool         : {DEVELOPER_INFO['tool']}")
    print(f"Organization : {DEVELOPER_INFO['organization']}")
    print(f"Role         : {DEVELOPER_INFO['role']}")
    print(f"Founder      : {DEVELOPER_INFO['founder']}")
    print(f"Aliases      : {aliases}")
    print("==============================================")
