# clusterforge/core/ssh_client.py
import asyncssh

async def check_ssh(host: str, port: int = 22, username: str = "root", timeout: float = 8.0) -> bool:
    """
    Prüft, ob ein Node per SSH erreichbar ist.
    Gibt True zurück, wenn Verbindung klappt.
    """
    try:
        async with asyncssh.connect(
            host=host,
            port=port,
            username=username,
            known_hosts=None,
            timeout=timeout,
            client_keys=[],
            password=""  # falls du Passwort nutzt, hier eintragen
        ):
            return True
    except Exception as e:
        print(f"SSH-Check fehlgeschlagen für {host}: {e}")
        return False