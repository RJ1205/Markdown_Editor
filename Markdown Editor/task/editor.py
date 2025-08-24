

def plain(text: str) -> str:
    return text


def bold(text: str) -> str:
    return f"**{text}**"


def italic(text: str) -> str:
    return f"*{text}*"


def inline_code(text: str) -> str:
    return f"`{text}`"


def link(label: str, url: str) -> str:
    return f"[{label}]({url})"


def header():
    while True:
        try:
            level = int(input("Level: "))
            if 1 <= level <= 6:
                break
            else:
                print("The level should be within the range of 1 to 6")
        except ValueError:
            print("Please enter a valid number.")
    text = input("Text: ")
    return f"{'#' * level} {text}\n"


def new_line():
    return "\n"


def make_list(ordered: bool):
    while True:
        try:
            rows = int(input("Number of rows: "))
            if rows > 0:
                break
            else:
                print("The number of rows should be greater than zero")
        except ValueError:
            print("Please enter a valid number.")

    result = []
    for i in range(1, rows + 1):
        row_text = input(f"Row #{i}: ")
        if ordered:
            result.append(f"{i}. {row_text}")
        else:
            result.append(f"* {row_text}")

    return "\n".join(result) + "\n"


def main():
    result = ""

    formatters = {
        "plain": plain,
        "bold": bold,
        "italic": italic,
        "inline-code": inline_code,
        "link": link,
        "header": header,
        "new-line": new_line,
        "ordered-list": lambda: make_list(True),
        "unordered-list": lambda: make_list(False),
    }

    special_commands = ["!help", "!done"]

    while True:
        command = input("Choose a formatter: ")

        if command == "!help":
            print("Available formatters:", " ".join(formatters.keys()))
            print("Special commands:", " ".join(special_commands))

        elif command == "!done":
            file = open("output.md", "w", encoding="utf-8")
            file.write(result)
            file.close()
            break


        elif command in formatters:

            if command == "link":
                label = input("Label: ")

                url = input("URL: ")

                result += link(label, url)


            elif command in ["plain", "bold", "italic", "inline-code"]:
                text = input("Text: ")

                result += formatters[command](text)

            else:
                result += formatters[command]()

            print(result)

        else:
            print("Unknown formatting type or command.")


if __name__ == "__main__":
    main()
