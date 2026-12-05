from pages.contact_page import ContactPage


def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    note = tmp_path / "note.txt"
    note.write_text("not empty")
    contact = ContactPage(page).open().fill_form(
        "QA",
        "Bot",
        "qa@example.com",
        "webmaster",
        "Automated test message from our group, long enough to pass the validation rule.",
    )
    contact.attach(note).submit()
    assert contact.errors.first.is_visible()
