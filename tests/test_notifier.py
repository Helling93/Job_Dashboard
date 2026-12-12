import notifier


def test_messages_escape_html(monkeypatch):
    sent = []
    monkeypatch.setattr(notifier, "_send", lambda token, chat, text: sent.append(text) or True)
    notifier.notify_new_jobs("t", "c", [{"company": "Rohde & Schwarz", "title": "R&D <Lead>",
                                         "link": "https://x/?a=1&b=2", "location": None}])
    notifier.notify_errors("t", "c", {"A & B": "Selektor 'li > a' fand <nichts>"})
    assert "Rohde &amp; Schwarz" in sent[0] and "R&amp;D &lt;Lead&gt;" in sent[0] and "a=1&amp;b=2" in sent[0]
    assert "&lt;nichts&gt;" in sent[1]
