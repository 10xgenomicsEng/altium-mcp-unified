import psutil
import time

class AltiumRouter:
    """Detects if Altium Designer is currently running to route commands appropriately."""
    def __init__(self):
        self._is_running = False
        self._last_check = 0
        self._cache_ttl = 2.0  # seconds to cache the process check

    def is_altium_running(self) -> bool:
        """Check if Altium Designer process is currently running."""
        now = time.time()
        if now - self._last_check < self._cache_ttl:
            return self._is_running

        self._is_running = self._check_process()
        self._last_check = now
        return self._is_running

    def _check_process(self) -> bool:
        """Iterate over processes to find X2.EXE or other Altium binaries."""
        try:
            for proc in psutil.process_iter(['name']):
                try:
                    name = proc.info.get('name')
                    if name and name.lower() in ('x2.exe', 'altium.exe'):
                        return True
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
        except Exception:
            # Fallback if psutil fails for environment reasons
            pass
            
        return False

# Global router instance
router = AltiumRouter()

if __name__ == "__main__":
    status = "RUNNING" if router.is_altium_running() else "CLOSED"
    print(f"Altium Designer status: {status}")
