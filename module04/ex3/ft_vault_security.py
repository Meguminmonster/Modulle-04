def secure_vault_access() -> None:
    """Uso estricto del protocolo 'with' para seguridad de bóvedas."""
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
    print("\nInitiating secure vault access...")

    try:
        with open("security_log.txt", "w") as vault:
            print("Vault connection established with failsafe protocols")
            print("\nSECURE EXTRACTION:")
            print("[CLASSIFIED] Quantum encryption keys recovered")
            print("[CLASSIFIED] Archive integrity: 100%")

            print("\nSECURE PRESERVATION:")
            vault.write("[CLASSIFIED] New security protocols archived")
            print("[CLASSIFIED] New security protocols archived")

        print("Vault automatically sealed upon completion")
        print("\nAll vault operations completed with maximum security.")
    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    secure_vault_access()
