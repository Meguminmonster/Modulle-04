def recover_ancient_text(filename: str = "ancient_fragment.txt") -> None:
    """Recupera datos de un fragmento antiguo sin usar librerías externas."""
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {filename}")

    try:
        with open(filename, "r") as file:
            print("Connection established...\n")
            print("RECOVERED DATA:")
            content: str = file.read()
            print(content.strip())
        print("\nData recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print("\nERROR: Storage vault not found. Run data generator first.")


if __name__ == "__main__":
    recover_ancient_text()
