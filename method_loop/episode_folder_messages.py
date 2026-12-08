"""Checks of a message to an Episode and of the report it comes back with.

Each check returns plain sentences naming the piece and what is wrong, so
the sentence can be handed back to whoever wrote the message or the report. An
empty list means the message or report is well formed.
"""

from typing import Any


class MessageRefused(ValueError):
    """A message was not delivered; ``problems`` says why in plain sentences."""

    def __init__(self, receiver: str, problems: list[str]) -> None:
        self.receiver = receiver
        self.problems = list(problems)
        super().__init__(f"The message to {receiver} was refused: " + " ".join(self.problems))


class ReportRefused(ValueError):
    """A report was not delivered; ``problems`` says why in plain sentences."""

    def __init__(self, sender: str, problems: list[str]) -> None:
        self.sender = sender
        self.problems = list(problems)
        super().__init__(f"The report from {sender} was refused: " + " ".join(self.problems))


def _names(pieces) -> str:
    return ", ".join(sorted(str(name) for name in pieces)) or "none"


# The parts every message carries as its own, beside the pieces under "given".
MESSAGE_PARTS = ("settle", "for", "asked", "given")


def _own_part(piece: str) -> str:
    """When a piece under "given" has the name of one of the message's own parts: that the part is another thing."""
    if piece not in MESSAGE_PARTS:
        return ""
    return (
        f" The message's own part '{piece}' is another thing: it stands beside 'given', and a piece of that name is "
        "looked for only inside 'given'."
    )


def message_problems(folder, message: Any) -> list[str]:
    """What is wrong with ``message`` as a message to the Episode ``folder``."""
    if not isinstance(message, dict):
        return ["The message must be a dict with settle, for, asked and given."]
    problems: list[str] = []
    missing = [key for key in MESSAGE_PARTS if key not in message]
    extra = [key for key in message if key not in MESSAGE_PARTS]
    if missing:
        problems.append(f"The message lacks: {_names(missing)}.")
    if extra:
        problems.append(f"The message has parts that are not part of a message: {_names(extra)}.")
    for key in ("settle", "for"):
        if key in message and not (isinstance(message[key], str) and message[key].strip()):
            problems.append(f"The message part '{key}' must be non-empty text.")

    reader = folder.parts["read_from_parent"]
    accepts = reader.ACCEPTS
    required = tuple(reader.REQUIRED)
    given = message.get("given")
    if "given" in message:
        if not isinstance(given, dict):
            problems.append("The message part 'given' must be a dict of piece to value.")
        else:
            for piece in given:
                if piece not in accepts:
                    problems.append(
                        f"'{piece}' stands under 'given', and {folder.name} does not accept it there; it accepts: "
                        f"{_names(accepts)}.{_own_part(piece)}"
                    )
            for piece in required:
                if piece not in given:
                    problems.append(
                        f"'{piece}' is required by {folder.name} as a piece under 'given', and 'given' holds "
                        f"{_names(given)}.{_own_part(piece)}"
                    )

    offers = folder.parts["final_to_parent"].OFFERS
    asked = message.get("asked")
    if "asked" in message:
        if not isinstance(asked, list) or not all(isinstance(piece, str) for piece in asked):
            problems.append("The message part 'asked' must be a list of piece names.")
        else:
            for piece in asked:
                if piece not in offers:
                    problems.append(
                        f"'{piece}' is asked of {folder.name} but it does not offer it; it offers: {_names(offers)}."
                    )
    return problems


def report_problems(folder, asked, report: Any) -> list[str]:
    """What is wrong with ``report`` as what the Episode ``folder`` came back with."""
    if not isinstance(report, dict):
        return ["The report must be a dict with found, not_settled and needs."]
    problems: list[str] = []
    expected = ("found", "not_settled", "needs")
    missing = [key for key in expected if key not in report]
    extra = [key for key in report if key not in expected]
    if missing:
        problems.append(f"The report lacks: {_names(missing)}.")
    if extra:
        problems.append(f"The report has parts that are not part of a report: {_names(extra)}.")

    found = report.get("found", {})
    not_settled = report.get("not_settled", {})
    if "found" in report and not isinstance(found, dict):
        problems.append("The report part 'found' must be a dict of piece to value.")
        found = {}
    if "not_settled" in report:
        if not isinstance(not_settled, dict):
            problems.append("The report part 'not_settled' must be a dict of piece to why.")
            not_settled = {}
        else:
            for piece, why in not_settled.items():
                if not (isinstance(why, str) and why.strip()):
                    problems.append(f"'{piece}' is not settled but no reason is given.")
    if "needs" in report:
        needs = report["needs"]
        if not isinstance(needs, list):
            problems.append("The report part 'needs' must be a list of what and why.")
        else:
            for index, need in enumerate(needs):
                if not (
                    isinstance(need, dict)
                    and set(need) == {"what", "why"}
                    and all(isinstance(text, str) and text.strip() for text in need.values())
                ):
                    problems.append(f"Need number {index + 1} must be a dict of non-empty text 'what' and 'why'.")

    offers = folder.parts["final_to_parent"].OFFERS
    for piece in list(found) + [piece for piece in not_settled if piece not in found]:
        if piece not in offers:
            problems.append(f"'{piece}' is reported but {folder.name} does not offer it; it offers: {_names(offers)}.")
    for piece in found:
        if piece in not_settled:
            problems.append(f"'{piece}' is reported both as found and as not settled.")
    for piece in asked:
        if piece not in found and piece not in not_settled:
            problems.append(f"'{piece}' was asked and is in neither found nor not_settled.")
    return problems
