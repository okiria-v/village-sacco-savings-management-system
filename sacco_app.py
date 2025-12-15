from core.controller import AppController
from pages.about import AboutPage
from pages.login import LoginPage
from pages.registration import RegistrationPage
from pages.savings import SavingsPage
from pages.transaction import TransactionPage
from db import init_db
init_db()

def main():
    # Initialize database
    init_db()

    # Start app
    app = AppController()
    app.register_pages([
        AboutPage,
        LoginPage,
        RegistrationPage,
        SavingsPage,
        TransactionPage
    ])
    app.show_frame("AboutPage")
    app.mainloop()

if __name__ == "__main__":
    main()
