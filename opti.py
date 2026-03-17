import logging
import functools
from typing import Any, Callable, Dict

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [GREETING_LOG] - %(levelname)s - %(message)s"
)

class GreetingDeliveryException(Exception):
    """Raised when the greeting fails to reach its destination."""
    pass

def trace_execution(func: Callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Executing: {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"Successfully completed: {func.__name__}")
            return result
        except Exception as e:
            logging.error(f"Failure in {func.__name__}: {e}")
            raise GreetingDeliveryException(f"Pipeline crashed: {e}")
    return wrapper


class ConfigurationRegistry:
    _CONFIG: Dict[str, Any] = {
        "MESSAGE_TEXT": "Hello, World!",
        "ENABLE_VERBOSE_LOGGING": True,
        "VERSION": "2.0.1-PROD"
    }

    @classmethod
    def get_setting(cls, key: str) -> Any:
        return cls._CONFIG.get(key)

class ManagedGreetingProvider:
    @trace_execution
    def fetch_payload(self) -> str:
        return ConfigurationRegistry.get_setting("MESSAGE_TEXT")

class EnterpriseOutputStream:
    @trace_execution
    def dispatch(self, data: str) -> None:
        if not data:
            raise ValueError("Empty payload detected.")
        print(f"[{ConfigurationRegistry.get_setting('VERSION')}] {data}")

class GreetingApplication:
    def __init__(self):
        self.provider = ManagedGreetingProvider()
        self.stream = EnterpriseOutputStream()

    @trace_execution
    def execute(self):
        payload = self.provider.fetch_payload()
        self.stream.dispatch(payload)

if __name__ == "__main__":
    try:
        app = GreetingApplication()
        app.execute()
    except GreetingDeliveryException as gde:
        print(f"Critical System Failure: {gde}")