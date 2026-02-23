def handle_crisis(filename: str, access_type: str) -> None:
    """Gestiona fallos de acceso mediante protocolos de crisis."""
    if access_type == "ROUTINE ACCESS":
        print(f"\nROUTINE ACCESS: Attempting access to '{filename}'...")
    else:
        print(f"\nCRISIS ALERT: Attempting access to '{filename}'...")

    try:
        with open(filename, "r") as file:
            file.read()
            print(
                "SUCCESS: Archive recovered - "
                "\"Knowledge preserved for humanity\""
            )
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    except Exception:
        print("RESPONSE: Unexpected system anomaly")
    finally:
        if access_type == "ROUTINE ACCESS":
            status = "Normal operations resumed"
        else:
            status = "Crisis handled, system stable"
        print(f"STATUS: {status}")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    handle_crisis("lost_archive.txt", "CRISIS")
    handle_crisis("classified_vault.txt", "CRISIS")
    handle_crisis("standard_archive.txt", "ROUTINE ACCESS")
    print("\nAll crisis scenarios handled successfully.\nArchives secure.")


if __name__ == "__main__":
    main()
