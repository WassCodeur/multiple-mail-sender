# Multiple Mail Sender

A lightweight command-line utility to send emails to multiple recipients with flexible templating and provider support. Designed for bulk notifications, transactional messages, and simple campaigns from local scripts or CI pipelines.

## Features
- Send email to many recipients in one run
- Template support (variables, subject/body)
- Multiple transport options (SMTP, SendGrid, Mailgun — provider plugins)
- CSV/JSON recipient lists
- Rate limiting and retries
- Dry-run mode and logging for safe testing

## Quick Start

1. Install (example)
```bash
git clone https://github.com/your-org/multiple-mail-sender.git
cd multiple-mail-sender
# follow language-specific install instructions (pip)

pip install -r requirements
```

2. Create a config (example)
```yaml
smtp:
    host: smtp.example.com
    port: 587
    user: user@example.com
    pass: $SMTP_PASS

template:
    subject: "Hello {{name}}"
    body: "Hi {{name}},\nThis is a test message."
```

3. Prepare recipients (CSV/JSON)
```csv
email,name
alice@example.com,Alice
bob@example.com,Bob
```

4. Run (example)
```bash
multiple-mail-sender --config config.yml --recipients list.csv --dry-run
```

## Configuration
- Transport: choose provider and credentials
- Template: subject/body with simple mustache-like placeholders
- Rate limits: messages per second/minute
- Retry policy: attempts, backoff

## Usage Tips
- Always test with --dry-run and a small recipient list
- Use environment variables for secrets
- Enable logging when running in CI

## Contributing
Contributions welcome. Please open issues for bugs/feature requests and submit PRs with tests and documentation updates.

## License
Specify a permissive license (e.g., MIT) in LICENSE file.