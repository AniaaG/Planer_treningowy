from django.db import models
from django.conf import settings
# Create your models here.

class Category(models.Model):
    nazwa = models.CharField(max_length=100)
    class Meta:
        verbose_name = "Kategoria"
        verbose_name_plural = "Kategorie"
    def __str__(self):
        return self.nazwa

class Workout(models.Model):
    SKALA_OCEN = [
        (1, "1 - Bardzo słabo / Bardzo łatwo"),
        (2, "2 - Słabo / Łatwo"),
        (3, "3 - Średnio"),
        (4, "4 - Dobrze / Trudno"),
        (5, "5 - Świetnie / Bardzo trudno"),
    ]

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="workouts",
    )
    kategoria = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="workouts",
    )
    nazwa = models.CharField(max_length=100)
    data = models.DateField()
    czas_trwania = models.PositiveIntegerField(help_text="Czas w minutach")
    wykonany = models.BooleanField(default=False)


    samopoczucie = models.PositiveSmallIntegerField(
        choices=SKALA_OCEN,
        null=True,
        blank=True,
    )
    poziom_trudnosci = models.PositiveSmallIntegerField(
        choices=SKALA_OCEN,
        null=True,
        blank=True,
    )
    dystans = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Dystans w km",
    )
    kalorie = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.nazwa} ({self.data})"


class Exercise(models.Model):
    workout = models.ForeignKey(
        Workout,
        on_delete=models.CASCADE,
        related_name="exercises",
    )
    nazwa = models.CharField(max_length=100)
    serie = models.PositiveIntegerField(null=True, blank=True)
    powtorzenia = models.PositiveIntegerField(null=True, blank=True)
    ciezar = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Ciężar w kg",
    )

    def __str__(self):
        return self.nazwa
