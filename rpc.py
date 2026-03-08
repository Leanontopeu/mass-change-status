"""
Simple Discord Rich Presence (RPC) client.

This is meant to run on your own PC (NOT on Render or a VPS).
It connects to the local Discord client via IPC and updates
your personal Rich Presence.

Usage (PowerShell example):
    # 1. Install deps:
    #    pip install pypresence
    # 2. Set your application (client) ID:
    #    $env:DISCORD_RPC_CLIENT_ID = "123456789012345678"
    # 3. Run:
    #    python rpc.py
"""

import os
import time
from datetime import datetime

from pypresence import Presence  # type: ignore[import]


def get_client_id() -> str:
    """Read the Discord RPC application (client) ID from env."""
    client_id = os.getenv("DISCORD_RPC_CLIENT_ID")
    if not client_id:
        raise RuntimeError(
            "Environment variable DISCORD_RPC_CLIENT_ID is not set.\n"
            "Create an application at https://discord.com/developers/applications,\n"
            "copy its CLIENT ID, and set DISCORD_RPC_CLIENT_ID before running rpc.py."
        )
    return client_id


def main() -> None:
    client_id = get_client_id()
    rpc = Presence(client_id)

    print("Connecting to local Discord client for Rich Presence...")
    rpc.connect()
    print("Connected. Updating presence. Press Ctrl+C to stop.")

    start_time = int(time.time())

    try:
        while True:
            # Use your local system time (e.g. EU time if your PC is set to it)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Update the presence. You can customize these fields.
            rpc.update(
                details="kelly owns me",
                state=f"{timestamp} (local time)",
                start=start_time,
                large_image="large",  # configure in Developer Portal → Rich Presence
                large_text="i am kelly's bitch",
                small_image=None,
                small_text=None,
                buttons=[
                    {
                        "label": "",
                        "url": "",  # replace with your invite
                    }
                ],
            )

            time.sleep(15)  # update every 15 seconds
    except KeyboardInterrupt:
        print("Stopping Rich Presence and disconnecting...")
    finally:
        try:
            rpc.clear()
        except Exception:
            pass
        rpc.close()


if __name__ == "__main__":
    main()
