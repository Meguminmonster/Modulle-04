import sys


def manage_streams() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")

    # Recepción stdin
    print("\nInput Stream active.")
    archivist_id: str = input("Enter archivist ID: ")

    print("\nInput Stream active.")
    status_report: str = input("Enter status report: ")

    # Emisión vía stdout
    sys.stdout.write(
        f"\n[STANDARD] Archive status from {archivist_id}: "
        f"{status_report}\n")

    # Emisión vía stderr (canal de alerta)
    sys.stderr.write(
        "[ALERT] System diagnostic: Communication channels verified\n")

    sys.stdout.write("[STANDARD] Data transmission complete\n")
    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    manage_streams()
