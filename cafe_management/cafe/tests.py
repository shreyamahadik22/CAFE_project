from django.test import TestCase
from django.urls import reverse

from .models import Cafe


class CafeDetailsTests(TestCase):
    def test_details_page_is_available(self):
        response = self.client.get(reverse('cafe-details'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cafe Details')

    def test_cafe_details_can_be_saved(self):
        response = self.client.post(reverse('cafe-details'), {
            'name': 'Sunrise Cafe',
            'opening_time': '08:00',
            'closing_time': '22:00',
            'location': 'Main Street',
        })

        self.assertRedirects(response, reverse('cafe-details'))


class CafeManagementTests(TestCase):
    def test_list_page_shows_cafes_and_add_link(self):
        cafe = Cafe.objects.create(
            name='Sunrise Cafe',
            opening_time='08:00',
            closing_time='22:00',
            location='Main Street',
        )

        response = self.client.get(reverse('cafe-list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Sunrise Cafe')
        self.assertContains(response, reverse('cafe-add'))
        self.assertContains(response, reverse('cafe-page', args=[cafe.pk]))

    def test_each_cafe_has_its_own_detail_page(self):
        first_cafe = Cafe.objects.create(
            name='Sunrise Cafe',
            opening_time='08:00',
            closing_time='22:00',
            location='Main Street',
        )
        second_cafe = Cafe.objects.create(
            name='Corner Cafe',
            opening_time='07:30',
            closing_time='20:00',
            location='Market Road',
        )

        first_page = self.client.get(reverse('cafe-page', args=[first_cafe.pk]))
        second_page = self.client.get(reverse('cafe-page', args=[second_cafe.pk]))

        self.assertContains(first_page, 'Sunrise Cafe')
        self.assertContains(first_page, 'Main Street')
        self.assertNotContains(first_page, 'Corner Cafe')
        self.assertContains(second_page, 'Corner Cafe')
        self.assertContains(second_page, 'Market Road')
        self.assertNotContains(second_page, 'Sunrise Cafe')

    def test_missing_cafe_detail_page_returns_404(self):
        response = self.client.get(reverse('cafe-page', args=[9999]))

        self.assertEqual(response.status_code, 404)

    def test_add_page_creates_cafe(self):
        response = self.client.post(reverse('cafe-add'), {
            'name': 'Corner Cafe',
            'opening_time': '07:30',
            'closing_time': '20:00',
            'location': 'Market Road',
        })

        self.assertRedirects(response, reverse('cafe-list'))
        self.assertTrue(Cafe.objects.filter(name='Corner Cafe').exists())

    def test_update_page_changes_selected_cafe(self):
        cafe = Cafe.objects.create(
            name='Old Name',
            opening_time='08:00',
            closing_time='18:00',
            location='Old Street',
        )

        response = self.client.post(reverse('cafe-update', args=[cafe.pk]), {
            'name': 'New Name',
            'opening_time': '09:00',
            'closing_time': '21:00',
            'location': 'New Street',
        })

        self.assertRedirects(response, reverse('cafe-list'))
        cafe.refresh_from_db()
        self.assertEqual(cafe.name, 'New Name')
        self.assertEqual(cafe.opening_time.strftime('%H:%M'), '09:00')
        self.assertEqual(cafe.closing_time.strftime('%H:%M'), '21:00')
        self.assertEqual(cafe.location, 'New Street')

    def test_delete_requires_confirmation_then_removes_cafe(self):
        cafe = Cafe.objects.create(
            name='Old Cafe',
            opening_time='08:00',
            closing_time='18:00',
            location='Old Street',
        )

        response = self.client.get(reverse('cafe-delete', args=[cafe.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Cafe.objects.filter(pk=cafe.pk).exists())

        response = self.client.post(reverse('cafe-delete', args=[cafe.pk]))

        self.assertRedirects(response, reverse('cafe-list'))
        self.assertFalse(Cafe.objects.filter(pk=cafe.pk).exists())
