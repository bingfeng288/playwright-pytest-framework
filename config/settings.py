"""
Global configuration for the test framework.
Supports environment-based config switching and browser options.
"""
import os
from dataclasses import dataclass, field
from typing import List


@dataclass
class BrowserConfig:
    """Browser launch configuration."""
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = os.getenv("HEADLESS", "true").lower() == "true"
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    viewport_width: int = 1280
    viewport_height: int = 720


@dataclass
class TimeoutConfig:
    """Timeout settings (milliseconds)."""
    navigation: int = 30000
    action: int = 10000
    expect: int = 5000


@dataclass
class AppConfig:
    """Application under test configuration."""
    base_url: str = os.getenv("BASE_URL", "https://www.saucedemo.com")
    api_base_url: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    valid_username: str = "standard_user"
    valid_password: str = "secret_sauce"
    locked_username: str = "locked_out_user"
    problem_username: str = "problem_user"


@dataclass
class Settings:
    """Aggregated framework settings."""
    browser: BrowserConfig = field(default_factory=BrowserConfig)
    timeout: TimeoutConfig = field(default_factory=TimeoutConfig)
    app: AppConfig = field(default_factory=AppConfig)
    screenshot_on_failure: bool = True
    video_on_failure: bool = False
    trace_on_failure: bool = True


# Singleton instance
settings = Settings()
