from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse


class SessionTests(TestCase):
    def test_user_can_sign_in_and_sign_out(self):
        username = "usuario"
        password = "Example-password-123"
        get_user_model().objects.create_user(username=username, password=password)

        client = Client(enforce_csrf_checks=True)
        login_url = reverse("login_user")
        logout_url = reverse("logout")
        home_url = reverse("home")
        login_required_url = f"{login_url}?next={home_url}"

        self.assertRedirects(client.get(home_url), login_required_url)
        login_page = client.get(login_url)
        self.assertEqual(login_page.status_code, 200)
        response = client.post(
            login_url,
            {
                "username": username,
                "password": password,
                "csrfmiddlewaretoken": client.cookies["csrftoken"].value,
            },
        )
        self.assertRedirects(response, home_url)

        home_page = client.get(home_url)
        self.assertContains(home_page, f'<form method="post" action="{logout_url}">')
        response = client.post(
            logout_url,
            {"csrfmiddlewaretoken": client.cookies["csrftoken"].value},
        )
        self.assertRedirects(response, login_url)
        self.assertRedirects(client.get(home_url), login_required_url)
