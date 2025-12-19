from algosdk import account, mnemonic

def generate_algorand_keypair():
    # Generate a new private key and address
    private_key, address = account.generate_account()
    print(f"My Address: {address}")
    print(f"Private Key (Mnemonic): {mnemonic.from_private_key(private_key)}")

if __name__ == "__main__":
    print("Generating Algorand Keypair...")
    generate_algorand_keypair()
