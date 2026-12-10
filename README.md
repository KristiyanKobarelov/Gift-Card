# Gift Card Management System

A Python desktop application developed for **Camping Rocks** to simplify gift card administration. It provides a Bulgarian-language graphical interface for issuing, searching and redeeming gift cards, with a Google Sheets connection module prepared for future integration.

## Features

- Generate gift card codes and register cards with customer details and an initial balance.
- Search for cards and inspect their balance, expiry date and usage status.
- Redeem part of a card's balance or mark a card as used.
- Remove gift card records and export data to CSV.
- Display card statuses and operation feedback in a desktop interface.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3 | Application and business logic |
| Tkinter / ttk | Desktop graphical interface |
| gspread | Google Sheets connection module |
| oauth2client | Service account authentication in the existing connection module |
| CSV | Data export |

## Project Structure

```text
Gift-Card/
├── Functions/           # Gift card business logic
│   ├── add.py
│   ├── code_generator.py
│   ├── print_info.py
│   ├── remove.py
│   └── use_portion.py
├── main.py              # Application entry point
├── ui.py                # Desktop UI and in-memory sheet adapter
├── setup.py             # Google Sheets connection configuration
└── README.md
```

## Getting Started

Requirements: Python 3.10+ and Tkinter (on some Linux distributions, install `python3-tk` separately).

```bash
git clone https://github.com/KristiyanKobarelov/Gift-Card.git
cd Gift-Card
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the Google Sheets dependencies and start the application:

```bash
python -m pip install gspread oauth2client
python main.py
```

## Data Storage and Google Sheets

The current GUI uses an in-memory `SheetStub` that mimics a subset of the gspread worksheet interface. This allows local testing without Google credentials. Changes are not persisted between sessions unless exported separately.

The repository also contains `setup.py`, a connection module for a Google Sheets service account. To prepare the connection:

1. Enable the Google Sheets and Google Drive APIs in a Google Cloud project.
2. Create a service account and obtain its JSON credentials.
3. Store the key locally as `credentials.json` and share your own spreadsheet with the service account email.
4. Configure the spreadsheet and worksheet names in `setup.py` (currently `Gift-Card-Test` and `Gift-Cards`).

The GUI does not yet use this connection by default. A persistent worksheet adapter and UI integration are future work. Never commit credentials or expose real customer data in a public repository.

## Development Roadmap

- Connect the desktop interface to persistent Google Sheets storage.
- Add automated tests for issuance, expiry and redemption logic.
- Strengthen input validation and duplicate-code handling.
- Replace legacy authentication dependencies with `google-auth`.
- Add dependency declarations and screenshots to the repository.

## Author

Developed by [Kristiyan Kobarelov](https://github.com/KristiyanKobarelov) for Camping Rocks.
