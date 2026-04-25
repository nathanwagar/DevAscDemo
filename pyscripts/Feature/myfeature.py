"""Short feature helper for a demo script."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Feature:
    """A simple feature model with a status message."""

    name: str
    enabled: bool = True

    def status_message(self) -> str:
        """Return a human-readable status message."""
        state = "enabled" if self.enabled else "disabled"
        return f"Feature '{self.name}' is {state}."


def create_demo_feature() -> Feature:
    """Create a short feature instance for demonstration."""
    return Feature(name="MyFeature", enabled=True)


def main() -> int:
    """Run the feature demo and print the status."""
    feature = create_demo_feature()
    print(feature.status_message())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

print("Welcome to DevAsc")
