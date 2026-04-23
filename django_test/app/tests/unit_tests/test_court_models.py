from django.test import TestCase
from django.db import IntegrityError
from app.models import Court, Schedule
from django.core.exceptions import ValidationError
from app.utils import generate_characters

class CourtModelCreationTest(TestCase):
    def test_court_creation(self):
        name = "Test Court"
        location = "Taguig, Philippines"
        description = "No Description"

        court = Court.objects.create(name=name, location=location, description=description)

        self.assertEqual(court.name, name)
        self.assertEqual(court.location, location)
        self.assertEqual(court.description, description)

    def test_court_empty_name(self):
        name = ""
        location = "Taguig, Philippines"
        description = "No Description"

        court = Court.objects.create(name=name, location=location, description=description)

        self.assertEqual(court.name, name)
        self.assertEqual(court.location, location)
        self.assertEqual(court.description, description)

    def test_court_empty_location(self):
        name = "Test Court"
        location = ""
        description = "No Description"

        court = Court.objects.create(name=name, location=location, description=description)

        self.assertEqual(court.name, name)
        self.assertEqual(court.location, location)
        self.assertEqual(court.description, description)

    def test_court_empty_description(self):
        name = "Test Court"
        location = "Taguig, Philippines"
        description = ""

        court = Court.objects.create(name=name, location=location, description=description)

        self.assertEqual(court.name, name)
        self.assertEqual(court.location, location)
        self.assertEqual(court.description, description)

    def test_court_missing_name(self):
        location = "Taguig, Philippines"
        description = "No Description"

        with self.assertRaises(IntegrityError):
            Court.objects.create(location=location, description=description)

    def test_court_missing_location(self):
        name = "Test Court"
        description = "No Description"

        with self.assertRaises(IntegrityError):
            Court.objects.create(name=name, description=description)

    def test_court_missing_description(self):
        name = "Test Court"
        location = "Taguig, Philippines"

        with self.assertRaises(IntegrityError):
            Court.objects.create(name=name, location=location)

    def test_court_str_method(self):
        name = "Main Court"
        location = "Taguig, Philippines"
        description = "Premier pickleball court"

        court = Court.objects.create(name=name, location=location, description=description)
        self.assertEqual(str(court), name)


class CourtModelEditTest(TestCase):
    def setup(self):
        self.court = Court.objects.create(name="Test Court", location="Test location", description="Test description")

    def test_edit_name(self):
        new_name = "Test Court 1"
        self.court.name = new_name
        self.court.save()

        updated_court = Court.objects.get(pk=self.court.pk)
        self.assertEqual(updated_court.name, new_name)

    def test_edit_location(self):
        new_location = "Test location 1"
        self.court.location = new_location
        self.court.save()

        updated_court = Court.objects.get(pk=self.court.pk)
        self.assertEqual(updated_court.location, new_location)

    def test_edit_description(self):
        new_description = "Test description 1"
        self.court.description = new_description
        self.court.save()

        updated_court = Court.objects.get(pk=self.court.pk)
        self.assertEqual(updated_court.description, new_description)

    def test_edit_invalid_name(self):
        new_name = generate_characters(201)
        self.court.name = new_name

        with self.assertRaises(ValidationError):
            self.court.save()

    def test_edit_invalid_location(self):
        new_location = generate_characters(501)
        self.court.location = new_location

        with self.assertRaises(ValidationError):
            self.court.save()

    def test_edit_invalid_description(self):
        new_description = generate_characters(501)
        self.court.location = new_description

        with self.assertRaises(ValidationError):
            self.court.save()

    def test_delete_existing_court(self):
        self.court.delete()

        with self.assertRaises(self.court.DoesNotExist):
            Court.objects.get(pk=self.court.pk)    
