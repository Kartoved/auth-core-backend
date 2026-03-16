import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from accounts.models import Resource, Action, CustomUser, UserAccessRule

def populate():
    # Create actions
    read_action, _ = Action.objects.get_or_create(name='read')
    write_action, _ = Action.objects.get_or_create(name='write')
    delete_action, _ = Action.objects.get_or_create(name='delete')

    # Create resources
    docs_resource, _ = Resource.objects.get_or_create(name='documents')
    reports_resource, _ = Resource.objects.get_or_create(name='reports')

    # Create admin user
    if not CustomUser.objects.filter(email='admin@example.com').exists():
        admin = CustomUser.objects.create_superuser(
            email='admin@example.com',
            password='admin',
            first_name='Admin',
            last_name='Adminov'
        )
        print("Created admin user (admin@example.com / admin)")

    # Create regular user
    if not CustomUser.objects.filter(email='user@example.com').exists():
        user = CustomUser.objects.create_user(
            email='user@example.com',
            password='user',
            first_name='Ivan',
            last_name='Ivanov'
        )
        print("Created regular user (user@example.com / user)")

        # Give regular user some permissions
        UserAccessRule.objects.get_or_create(
            user=user, resource=docs_resource, action=read_action
        )
        print("Assigned read rule for 'documents' to regular user.")

if __name__ == '__main__':
    populate()
    print("Database populated successfully.")
