from pathlib import Path
import shutil

BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"


def display_tree(path: Path, indent: str = "", prefix: str = ""):
    #Виводить дерево директорій та файлів.
    if path.is_dir():
        print(indent + prefix + BLUE + path.name + RESET)
        new_indent = indent + ("    " if prefix else "")

        children = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))

        for i, child in enumerate(children):
            is_last = i == len(children) - 1
            new_prefix = "└── " if is_last else "├── "
            display_tree(child, new_indent, new_prefix)
    else:
        print(indent + prefix + path.name)


def copy_file_by_extension(file_path: Path, dest_root: Path):
    #Копіює файл у папку за розширенням.
    ext = file_path.suffix.lower().lstrip(".") or "no_extension"
    target_dir = dest_root / ext
    target_dir.mkdir(parents=True, exist_ok=True)

    target_file = target_dir / file_path.name

    if target_file.exists():
        counter = 1
        while target_file.exists():
            target_file = target_dir / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

    shutil.copy2(file_path, target_file)
    print(f"{GREEN}Скопійовано:{RESET} {file_path} → {target_file}")


def process_directory(path: Path, dest_root: Path):
    #Рекурсивно обходить директорії і копіює файли.
    for item in path.iterdir():
        if item.is_file():
            copy_file_by_extension(item, dest_root)
        elif item.is_dir():
            process_directory(item, dest_root)


def main():
    print("РЕКУРСИВНЕ КОПІЮВАННЯ ТА СОРТУВАННЯ ФАЙЛІВ")

    source_input = input("Введіть шлях до вихідної директорії: ").strip()
    source = Path(source_input).resolve()

    if not source.exists() or not source.is_dir():
        print("Помилка: такої директорії не існує.")
        return

    dest_input = input("Введіть шлях до директорії призначення або просто Enter: ").strip()
    dest = Path(dest_input).resolve() if dest_input else Path("dist").resolve()
    dest.mkdir(exist_ok=True, parents=True)

    print("\n Дерево вихідної директорії:\n")
    display_tree(source)

    print("\n Починаємо копіювання...\n")
    process_directory(source, dest)

    print(f"\n Усі файли скопійовані до: {dest}\n")

    print("Дерево призначення:\n")
    display_tree(dest)


if __name__ == "__main__":
    main()