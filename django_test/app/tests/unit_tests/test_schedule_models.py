from django.test import TestCase
from django.db import IntegrityError
from django.contrib.auth.models import User
from app.models import Court, Schedule
from django.core.exceptions import ValidationError
from app.utils import generate_characters
from datetime import time


class ScheduleModelCreationTest(TestCase):
    def setUp(self):
        self.court = Court.objects.create(
            name="Test Court",
            location="Test location",
            description="Test Description"
        )
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123"
        )

    def test_schedule_creation(self):
        title = "Morning Session"
        start_time = time(9, 0)
        end_time = time(11, 0)
        notes = "Bring your own equipment"

        schedule = Schedule.objects.create(
            title=title,
            court=self.court,
            start_time=start_time,
            end_time=end_time,
            user=self.user,
            notes=notes
        )

        self.assertEqual(schedule.title, title)
        self.assertEqual(schedule.court, self.court)
        self.assertEqual(schedule.start_time, start_time)
        self.assertEqual(schedule.end_time, end_time)
        self.assertEqual(schedule.user, self.user)
        self.assertEqual(schedule.notes, notes)

    def test_schedule_empty_title(self):
        title = ""
        start_time = time(9, 0)
        end_time = time(11, 0)
        notes = "Test notes"

        schedule = Schedule.objects.create(
            title=title,
            court=self.court,
            start_time=start_time,
            end_time=end_time,
            user=self.user,
            notes=notes
        )

        self.assertEqual(schedule.title, title)

    def test_schedule_empty_notes(self):
        title = "Test Schedule"
        start_time = time(9, 0)
        end_time = time(11, 0)
        notes = ""

        schedule = Schedule.objects.create(
            title=title,
            court=self.court,
            start_time=start_time,
            end_time=end_time,
            user=self.user,
            notes=notes
        )

        self.assertEqual(schedule.notes, notes)

    def test_schedule_missing_title(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                court=self.court,
                start_time=time(9, 0),
                end_time=time(11, 0),
                user=self.user,
                notes="Test notes"
            )

    def test_schedule_missing_court(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                title="Test Schedule",
                start_time=time(9, 0),
                end_time=time(11, 0),
                user=self.user,
                notes="Test notes"
            )

    def test_schedule_missing_start_time(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                title="Test Schedule",
                court=self.court,
                end_time=time(11, 0),
                user=self.user,
                notes="Test notes"
            )

    def test_schedule_missing_end_time(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                title="Test Schedule",
                court=self.court,
                start_time=time(9, 0),
                user=self.user,
                notes="Test notes"
            )

    def test_schedule_missing_user(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                title="Test Schedule",
                court=self.court,
                start_time=time(9, 0),
                end_time=time(11, 0),
                notes="Test notes"
            )

    def test_schedule_missing_notes(self):
        with self.assertRaises(IntegrityError):
            Schedule.objects.create(
                title="Test Schedule",
                court=self.court,
                start_time=time(9, 0),
                end_time=time(11, 0),
                user=self.user
            )

    def test_schedule_str_method(self):
        schedule = Schedule.objects.create(
            title="Afternoon Game",
            court=self.court,
            start_time=time(14, 0),
            end_time=time(16, 0),
            user=self.user,
            notes="Tournament"
        )
        self.assertEqual(str(schedule), "Afternoon Game")


class ScheduleModelEditTest(TestCase):
    def setUp(self):
        self.court = Court.objects.create(
            name="Test Court",
            location="Test location",
            description="Test Description"
        )
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpass123"
        )
        self.schedule = Schedule.objects.create(
            title="Test Schedule",
            court=self.court,
            start_time=time(9, 0),
            end_time=time(11, 0),
            user=self.user,
            notes="Original notes"
        )

    def test_edit_title(self):
        new_title = "Updated Schedule"
        self.schedule.title = new_title
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.title, new_title)

    def test_edit_court(self):
        new_court = Court.objects.create(
            name="New Court",
            location="New Location",
            description="New Description"
        )
        self.schedule.court = new_court
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.court, new_court)

    def test_edit_start_time(self):
        new_start_time = time(10, 0)
        self.schedule.start_time = new_start_time
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.start_time, new_start_time)

    def test_edit_end_time(self):
        new_end_time = time(12, 0)
        self.schedule.end_time = new_end_time
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.end_time, new_end_time)

    def test_edit_user(self):
        new_user = User.objects.create_user(
            username="newuser",
            email="newuser@example.com",
            password="newpass123"
        )
        self.schedule.user = new_user
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.user, new_user)

    def test_edit_notes(self):
        new_notes = "Updated notes"
        self.schedule.notes = new_notes
        self.schedule.save()

        updated_schedule = Schedule.objects.get(pk=self.schedule.pk)
        self.assertEqual(updated_schedule.notes, new_notes)

    def test_edit_invalid_title(self):
        new_title = generate_characters(201)
        self.schedule.title = new_title

        with self.assertRaises(ValidationError):
            self.schedule.full_clean()

    def test_edit_invalid_notes(self):
        new_notes = generate_characters(2001)
        self.schedule.notes = new_notes

        with self.assertRaises(ValidationError):
            self.schedule.full_clean()

    def test_delete_existing_schedule(self):
        schedule_id = self.schedule.pk
        self.schedule.delete()

        with self.assertRaises(Schedule.DoesNotExist):
            Schedule.objects.get(pk=schedule_id)

    def test_cascade_delete_court(self):
        schedule_id = self.schedule.pk
        self.court.delete()

        with self.assertRaises(Schedule.DoesNotExist):
            Schedule.objects.get(pk=schedule_id)

    def test_cascade_delete_user(self):
        schedule_id = self.schedule.pk
        self.user.delete()

        with self.assertRaises(Schedule.DoesNotExist):
            Schedule.objects.get(pk=schedule_id)
