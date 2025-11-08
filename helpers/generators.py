from faker import Faker


fake = Faker('ru_RU')


def generate_email():
    """Generate realistic email address."""
    return fake.email()


def generate_password():
    """Generate secure password."""
    return fake.password()

