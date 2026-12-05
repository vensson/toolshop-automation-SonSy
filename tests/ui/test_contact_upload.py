"""UI regression tests for contact form file attachment rules."""

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]

MESSAGE = "Automated test message from our group, long enough to pass the validation rule."


def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: verify the contact form rejects non-empty attachments.
    Precondition: a .txt file containing text and valid contact fields.
    Expected: exactly one validation error 'File should be empty.' appears."""
    note = tmp_path / "note.txt"
    note.write_text("not empty")

    contact = ContactPage(page).open().fill_form(
        "QA",
        "Bot",
        "qa@example.com",
        "webmaster",
        MESSAGE,
    )
    contact.attach(note).submit()

    expect(contact.errors).to_have_text(["File should be empty."])
