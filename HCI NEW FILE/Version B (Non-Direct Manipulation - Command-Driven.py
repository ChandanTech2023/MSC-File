class CommandDrivenWordProcessor:
    def __init__(self):
        self.lines = []  # Document stored invisibly in memory until VIEW command is run

    def display_help(self):
        print("\nAvailable Commands:")
        print("  APPEND <text>          - Add a new line at the end of document")
        print("  INSERT <line_no> <txt> - Insert text at specific line number")
        print("  REPLACE <old> <new>    - Replace word/phrase across document")
        print("  DELETE <line_no>       - Delete a specific line")
        print("  VIEW                   - Print current document content")
        print("  SAVE <filename>        - Save document to a file")
        print("  EXIT                   - Quit editor\n")

    def run(self):
        print("===============================================================")
        print("   VERSION B: COMMAND-DRIVEN WORD PROCESSOR (NON-DM)           ")
        print("===============================================================")
        self.display_help()

        while True:
            raw_cmd = input("CMD> ").strip()
            if not raw_cmd:
                continue

            parts = raw_cmd.split(" ", 1)
            action = parts[0].upper()
            arg = parts[1] if len(parts) > 1 else ""

            if action == "APPEND":
                if not arg:
                    print("Error: Specify text to append.")
                else:
                    self.lines.append(arg)
                    print("OK: Line appended.")

            elif action == "INSERT":
                sub_parts = arg.split(" ", 1)
                if len(sub_parts) < 2 or not sub_parts[0].isdigit():
                    print("Error: Usage -> INSERT <line_no> <text>")
                else:
                    idx = int(sub_parts[0]) - 1
                    if 0 <= idx <= len(self.lines):
                        self.lines.insert(idx, sub_parts[1])
                        print(f"OK: Inserted at line {idx + 1}.")
                    else:
                        print("Error: Line number out of range.")

            elif action == "REPLACE":
                sub_parts = arg.split(" ", 1)
                if len(sub_parts) < 2:
                    print("Error: Usage -> REPLACE <old_word> <new_word>")
                else:
                    old_w, new_w = sub_parts[0], sub_parts[1]
                    self.lines = [line.replace(old_w, new_w) for line in self.lines]
                    print(f"OK: Replaced '{old_w}' with '{new_w}'.")

            elif action == "DELETE":
                if not arg.isdigit():
                    print("Error: Usage -> DELETE <line_no>")
                else:
                    idx = int(arg) - 1
                    if 0 <= idx < len(self.lines):
                        removed = self.lines.pop(idx)
                        print(f"OK: Deleted line {idx + 1}: '{removed}'")
                    else:
                        print("Error: Invalid line number.")

            elif action == "VIEW":
                print("\n--- DOCUMENT CONTENT ---")
                if not self.lines:
                    print("[Empty Document]")
                else:
                    for i, line in enumerate(self.lines, 1):
                        print(f"{i}: {line}")
                print("------------------------\n")

            elif action == "SAVE":
                if not arg:
                    print("Error: Specify filename.")
                else:
                    with open(arg, "w", encoding="utf-8") as f:
                        f.write("\n".join(self.lines))
                    print(f"OK: Saved to {arg}")

            elif action == "EXIT":
                print("Exiting editor.")
                break

            else:
                print("Unknown command. Valid commands: APPEND, INSERT, REPLACE, DELETE, VIEW, SAVE, EXIT")

if __name__ == "__main__":
    editor = CommandDrivenWordProcessor()
    editor.run()