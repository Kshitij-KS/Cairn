---
paths: src/emails/**
---
After a crash the mail queue starts from its last saved point, so a mail can go out twice.

Every mail has a key. Check it before sending.
